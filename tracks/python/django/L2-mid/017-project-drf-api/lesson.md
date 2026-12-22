---
title: "Mini-project: API cho blog"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/014-drf-serializers
  - tracks/python/django/L2-mid/015-drf-viewsets-routers
  - tracks/python/django/L2-mid/016-drf-auth-permissions
status: verified
scene3d: null
sources:
  - https://www.django-rest-framework.org/tutorial/quickstart/
  - https://www.django-rest-framework.org/api-guide/pagination/
  - https://www.django-rest-framework.org/api-guide/throttling/#scopedratethrottle
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mở API cho một ứng dụng có sẵn, dùng lại quy tắc đã có trong model.
2. Thiết kế đường dẫn lồng nhau cho bình luận của một bài.
3. Đặt quyền khác nhau cho từng thao tác trên cùng tài nguyên.
4. Giới hạn kích thước trang và tần suất gửi bình luận.

# Giải thích

Blog ở bài 013 cần thêm ứng dụng di động. Yêu cầu:

| Thao tác | Ai được |
|---|---|
| đọc bài đã đăng và bình luận | mọi người |
| viết bài, bình luận | đã đăng nhập |
| sửa, đăng, xóa bài | tác giả |
| xóa bình luận | người viết nó, hoặc tác giả bài |

Quy tắc "ai thấy bài nào" đã nằm trong `PostQuerySet.visible_to` từ bài 013. API gọi lại nó. Nếu viết lại trong view, sớm muộn trang web và API sẽ cư xử khác nhau.

## Hai quyết định về đường dẫn

- Bình luận nằm dưới bài: `/api/posts/7/comments/`. Đường dẫn cho biết ngữ cảnh, nên client không phải gửi `post` trong dữ liệu.
- **Đăng bài** là một hành động riêng, `POST /api/posts/7/publish/`, thay vì cho sửa `published_at`. Người dùng không tự lùi ngày đăng được, và gọi hai lần vẫn an toàn.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): `blog/api.py`

```python
from django.db.models import Q, QuerySet
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import mixins, serializers, viewsets
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import action
from rest_framework.permissions import SAFE_METHODS, BasePermission, IsAuthenticatedOrReadOnly
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle

from blog.models import Comment, Post


class IsAuthorOrReadOnly(BasePermission):
    message = "Chỉ tác giả được thay đổi bài viết."

    def has_object_permission(self, request: Request, view, post: Post) -> bool:
        return request.method in SAFE_METHODS or post.author_id == request.user.pk


class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)
    comment_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Post
        fields = ["id", "title", "body", "author", "published_at", "comment_count"]
        read_only_fields = ["published_at"]


class PostSummarySerializer(PostSerializer):
    class Meta(PostSerializer.Meta):
        fields = ["id", "title", "author", "published_at", "comment_count"]


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "author", "text", "created_at"]


class PostViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def get_queryset(self) -> QuerySet[Post]:
        return Post.objects.visible_to(self.request.user).for_api()

    def get_serializer_class(self):
        return PostSummarySerializer if self.action == "list" else PostSerializer

    def perform_create(self, serializer: PostSerializer) -> None:
        serializer.save(author=self.request.user)

    @action(detail=True, methods=["post"])
    def publish(self, request: Request, pk: str) -> Response:
        post = self.get_object()
        if post.published_at is None:
            post.published_at = timezone.now()
            post.save(update_fields=["published_at"])
        return Response(self.get_serializer(post).data)


class CommentViewSet(
    mixins.ListModelMixin, mixins.CreateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet
):
    serializer_class = CommentSerializer
    throttle_scope = "comment"

    def get_throttles(self):
        return [ScopedRateThrottle()] if self.action == "create" else []

    def get_queryset(self) -> QuerySet[Comment]:
        comments = Comment.objects.filter(post=self._post()).select_related("author").order_by("created_at", "pk")
        if self.action == "destroy":
            user = self.request.user
            return comments.filter(Q(author=user) | Q(post__author=user))
        return comments

    def perform_create(self, serializer: CommentSerializer) -> None:
        serializer.save(post=self._post(), author=self.request.user)

    def _post(self) -> Post:
        return get_object_or_404(Post.objects.visible_to(self.request.user), pk=self.kwargs["post_pk"])


class LoginView(ObtainAuthToken):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"
```

- `published_at` chỉ đọc trong serializer; chỉ `publish` đặt được nó.
- `_post()` dùng `visible_to`, nên bản nháp của người khác là 404 ở **mọi** đường dẫn con.
- `get_queryset` của bình luận thu hẹp lại khi xóa: bình luận mà bạn không có quyền xóa thì không tìm thấy.
- `max_page_size = 50` trong `blog/pagination.py` chặn `?page_size=1000000`.
- Giới hạn tần suất chỉ áp dụng cho việc **gửi** bình luận, không áp dụng khi đọc.

`config/urls.py`:

```python
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from blog import api

router = DefaultRouter()
router.register("posts", api.PostViewSet, basename="post")
router.register(r"posts/(?P<post_pk>\d+)/comments", api.CommentViewSet, basename="comment")

urlpatterns = [path("api/login/", api.LoginView.as_view()), path("api/", include(router.urls))]
```

Phần `(?P<post_pk>\d+)` trong tiền tố của router cho ra đường dẫn lồng nhau mà không cần thư viện thêm.

## Cùng làm (We Do): thu hồi bài

Tác giả đưa bài đã đăng về bản nháp:

```python
@action(detail=True, methods=["post"])
def unpublish(self, request, pk):
    post = self.____()
    post.published_at = ____
    post.save(update_fields=[____])
    return Response(self.get_serializer(post).data)
```

Minh (không phải tác giả) gọi nó thì nhận mã gì, và nhờ dòng nào?

Gợi ý: `get_object` chạy những kiểm tra nào?

Đáp án: `get_object`, `None`, `"published_at"`. 403, vì `get_object` gọi `has_object_permission` của `IsAuthorOrReadOnly`.

## Tự làm (You Do)

1. Viết bảng vai trò × thao tác thành test, gồm cả bản nháp.
2. Viết test: `PATCH published_at` không có tác dụng, và gọi `publish` hai lần giữ nguyên ngày đăng.
3. Viết test: xóa bình luận của bài 8 qua đường dẫn của bài 7 thì 404.
4. Thêm lọc `?author=lan`. Đặt trong `get_queryset` hay trong permission?

Lời giải bài 1 tới 3 (`blog/tests.py`):

```python
from datetime import timedelta

from django.contrib.auth.models import User
from django.core.cache import cache
from django.utils import timezone
from rest_framework.test import APITestCase

from blog.models import Comment, Post


class BlogApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh, cls.hoa = (User.objects.create_user(name) for name in ("lan", "minh", "hoa"))
        yesterday = timezone.now() - timedelta(days=1)
        cls.post = Post.objects.create(author=cls.lan, title="Đã đăng", body="...", published_at=yesterday)
        cls.draft = Post.objects.create(author=cls.lan, title="Nháp", body="...")
        cls.comments = f"/api/posts/{cls.post.pk}/comments/"

    def setUp(self):
        cache.clear()

    def each_role(self, method, url, data=None):
        for user in (None, self.minh, self.lan):
            self.client.force_authenticate(user)
            yield getattr(self.client, method)(url, data).status_code

    def test_roles_on_posts(self):
        published, draft = (f"/api/posts/{post.pk}/" for post in (self.post, self.draft))
        self.assertEqual(list(self.each_role("get", published)), [200, 200, 200])
        self.assertEqual(list(self.each_role("get", draft)), [404, 404, 200])
        self.assertEqual(list(self.each_role("patch", published, {"title": "x"})), [401, 403, 200])
        self.assertEqual(list(self.each_role("post", "/api/posts/", {"title": "a", "body": "b"})), [401, 201, 201])
        self.assertEqual(list(self.each_role("post", f"{draft}comments/", {"text": "a"})), [401, 404, 201])

    def test_publish_is_repeatable_and_only_way_to_set_the_date(self):
        self.client.force_authenticate(self.lan)
        url = f"/api/posts/{self.draft.pk}/"
        self.assertIsNone(self.client.patch(url, {"published_at": "2020-01-01T00:00:00Z"}).json()["published_at"])
        first = self.client.post(f"{url}publish/").json()["published_at"]
        self.assertIsNotNone(first)
        self.assertEqual(self.client.post(f"{url}publish/").json()["published_at"], first)

    def test_list_is_light_paged_and_has_fixed_queries(self):
        for n in range(12):
            post = Post.objects.create(author=self.lan, title=f"T{n}", body="dài", published_at=self.post.published_at)
            Comment.objects.create(post=post, author=self.minh, text="hay")
        with self.assertNumQueries(2):
            data = self.client.get("/api/posts/").json()
        self.assertEqual((data["count"], len(data["results"])), (13, 10))
        self.assertNotIn("body", data["results"][0])
        self.assertEqual(data["results"][0]["comment_count"], 1)
        self.assertEqual(len(self.client.get("/api/posts/?page_size=1000").json()["results"]), 13)

    def test_who_deletes_a_comment(self):
        for user, status in ((self.hoa, 404), (self.minh, 204), (self.lan, 204)):
            comment = Comment.objects.create(post=self.post, author=self.minh, text="hay")
            self.client.force_authenticate(user)
            self.assertEqual(self.client.delete(f"{self.comments}{comment.pk}/").status_code, status)

    def test_comment_belongs_to_the_post_in_the_url(self):
        other = Post.objects.create(author=self.minh, title="Khác", body="", published_at=self.post.published_at)
        comment = Comment.objects.create(post=other, author=self.minh, text="hay")
        self.client.force_authenticate(self.minh)
        self.assertEqual(self.client.delete(f"{self.comments}{comment.pk}/").status_code, 404)

    def test_comment_flood_is_limited(self):
        self.client.force_authenticate(self.minh)
        codes = [self.client.post(self.comments, {"text": "spam"}).status_code for _ in range(11)]
        self.assertEqual(codes, [201] * 10 + [429])
        self.assertEqual(self.client.get(self.comments).status_code, 200)
```

Bài 4: trong `get_queryset`. Lọc theo mong muốn của người dùng không phải là quyền.

# Lỗi hay gặp

1. **Viết lại quy tắc hiển thị trong API.** Trang web sửa rồi, API thì quên. Dùng chung phương thức của `QuerySet`.
2. **Tìm bình luận mà không kiểm tra bài trong đường dẫn.** `Comment.objects.get(pk=pk)` cho phép chạm vào bình luận của bài bất kỳ, gồm cả bài nháp.
3. **Trả `body` trong danh sách.** 50 bài dài làm phản hồi nặng vài MB. Dùng serializer tóm tắt.
4. **Cho client gửi `author`.** Ai cũng viết bài dưới tên người khác được.
5. **Đặt lớp phân trang chung file với viewset.** Cấu hình trỏ tới `blog.api.SmallPages`, mà `blog.api` lại đang nạp DRF, và DRF cần lớp đó ngay: `Could not import 'blog.api.SmallPages'`. Để nó ở file riêng.
6. **Quên xóa bộ đệm giữa các test.** Giới hạn tần suất đếm trong cache, nên test này ảnh hưởng test kia. `cache.clear()` trong `setUp`.

# Tóm tắt

- API và trang web dùng chung quy tắc trong model.
- Đường dẫn lồng nhau, và mọi truy vấn con đi qua bài cha.
- Hành động có ý nghĩa riêng thì có đường dẫn riêng, gọi lại được mà không sao.
- Phân trang có trần, bình luận có giới hạn tần suất.

Bài tiếp theo: `018-testing`, nhìn lại cách test một ứng dụng Django.
