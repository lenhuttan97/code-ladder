---
title: "Mini-project: blog có đăng nhập, bình luận và phân trang"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/008-queries-orm
  - tracks/python/django/L2-mid/009-model-relationships
  - tracks/python/django/L2-mid/010-forms
  - tracks/python/django/L2-mid/011-auth
  - tracks/python/django/L2-mid/012-class-based-views
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/pagination/
  - https://docs.djangoproject.com/en/6.1/topics/db/managers/#calling-custom-queryset-methods-from-the-manager
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một ứng dụng hoàn chỉnh từ model, form, view, template.
2. Đặt quy tắc "ai thấy bài nào" vào **một** chỗ và dùng lại ở mọi view.
3. Giữ số câu truy vấn cố định dù có nhiều bài và bình luận.
4. Viết test cho bản nháp, bài hẹn giờ, quyền sửa và nội dung độc hại.

# Giải thích

Dự án ghép bài 008 tới 012. Yêu cầu:

1. Ai cũng đọc được bài **đã đăng**, mới nhất trước, 5 bài mỗi trang.
2. Bài có thể là bản nháp hoặc hẹn giờ. Chỉ tác giả thấy chúng.
3. Đăng nhập mới được viết bài và bình luận. Chỉ tác giả được sửa bài của mình.

## Một cột thay cho hai

Trạng thái được suy ra từ `published_at`: trống là nháp, tương lai là hẹn giờ, quá khứ là đã đăng. Nếu có thêm cột `is_published`, hai cột sẽ có lúc mâu thuẫn nhau.

## Quy tắc nằm trong QuerySet

"Đã đăng" xuất hiện ở trang danh sách, trang chi tiết, và khi gửi bình luận. Viết ba lần điều kiện thì sẽ có một chỗ quên bài hẹn giờ. Đặt nó thành phương thức của `QuerySet`, rồi gọi như `Post.objects.published()`.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`blog/models.py`:

```python
from django.conf import settings
from django.db import models
from django.db.models import Count, Q
from django.urls import reverse
from django.utils import timezone


class PostQuerySet(models.QuerySet):
    def published(self) -> "PostQuerySet":
        return self.filter(published_at__lte=timezone.now())

    def visible_to(self, user) -> "PostQuerySet":
        published = Q(published_at__lte=timezone.now())
        return self.filter(published | Q(author=user)) if user.is_authenticated else self.filter(published)

    def for_list(self) -> "PostQuerySet":
        return self.select_related("author").annotate(comment_count=Count("comments")).order_by("-published_at", "-pk")


class Post(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="posts")
    title = models.CharField("tiêu đề", max_length=120)
    body = models.TextField("nội dung")
    published_at = models.DateTimeField("đăng lúc", null=True, blank=True, db_index=True)

    objects = PostQuerySet.as_manager()

    @property
    def is_published(self) -> bool:
        return self.published_at is not None and self.published_at <= timezone.now()

    def get_absolute_url(self) -> str:
        return reverse("post-detail", args=[self.pk])


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments")
    text = models.TextField("bình luận", max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at", "pk"]
```

- Ba phương thức nối tiếp được: `Post.objects.published().for_list()`.
- `for_list` gom mọi thứ trang danh sách cần: tác giả, số bình luận, thứ tự.
- Tác giả `PROTECT`, bình luận `CASCADE` (bài 009).

`blog/views.py`:

```python
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from blog.forms import CommentForm, PostForm
from blog.models import Post


class PostList(ListView):
    paginate_by = 5

    def get_queryset(self):
        return Post.objects.published().for_list()


class PostDetail(DetailView):
    def get_queryset(self):
        return Post.objects.visible_to(self.request.user).select_related("author")

    def get_context_data(self, **kwargs):
        comments = self.object.comments.select_related("author")
        return super().get_context_data(comments=comments, form=CommentForm(), **kwargs)


class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdate(LoginRequiredMixin, UpdateView):
    form_class = PostForm

    def get_queryset(self):
        return self.request.user.posts.all()


@login_required
@require_POST
def add_comment(request: HttpRequest, pk: int) -> HttpResponse:
    post = get_object_or_404(Post.objects.published(), pk=pk)
    form = CommentForm(request.POST)
    if not form.is_valid():
        context = {"post": post, "form": form, "comments": post.comments.select_related("author")}
        return render(request, "blog/post_detail.html", context, status=422)
    form.instance.post = post
    form.instance.author = request.user
    form.save()
    return redirect(post)
```

- `PostUpdate` bắt đầu từ `request.user.posts`, nên không thể sửa bài của người khác.
- `add_comment` tìm trong `published()`: không ai bình luận được vào bản nháp, kể cả khi đoán đúng số.
- Bình luận sai thì hiện lại **cùng trang**, có lỗi và chữ đã gõ, mã 422.

Template chi tiết (`blog/post_detail.html`):

```text
{% extends "blog/base.html" %}
{% block title %}{{ post.title }}{% endblock %}
{% block content %}
  <h1>{{ post.title }}{% if not post.is_published %} (bản nháp){% endif %}</h1>
  {{ post.body|linebreaks }}
  {% if post.author == user %}<a href="{% url 'post-update' post.pk %}">Sửa</a>{% endif %}
  <h2>Bình luận</h2>
  {% for comment in comments %}<p>{{ comment.author.username }}: {{ comment.text }}</p>{% endfor %}
  {% if user.is_authenticated and post.is_published %}
    <form method="post" action="{% url 'comment-create' post.pk %}">{% csrf_token %}{{ form.as_div }}<button>Gửi</button></form>
  {% endif %}
{% endblock %}
```

`{{ comment.text }}` tự thoát ký tự HTML. Bình luận chứa `<script>` chỉ hiện thành chữ.

## Cùng làm (We Do): trang của một tác giả

`/authors/lan/` hiện bài đã đăng của Lan. Dùng lại những gì đã có:

```python
class AuthorPosts(ListView):
    template_name = "blog/post_list.html"
    paginate_by = 5

    def get_queryset(self):
        author = ____(User, username=self.kwargs["username"])
        return author.posts.____().____()
```

Gợi ý: `author.posts` cũng là một `PostQuerySet`. Tên không tồn tại thì nên trả về gì?

Đáp án: `get_object_or_404`, `published`, `for_list`. Không phải viết lại điều kiện nào.

## Tự làm (You Do)

1. Viết test trước cho từng yêu cầu ở trên. Đừng quên bài hẹn giờ.
2. Cho phép tác giả xóa bình luận dưới bài của mình, và người bình luận xóa bình luận của chính họ.
3. Thêm tìm kiếm `?q=`, và giữ nó khi sang trang (bài 012).
4. Thêm nút "Đăng ngay" cho bản nháp. Nó phải là `GET` hay `POST`?

Lời giải bài 1 (`blog/tests.py`):

```python
from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from blog.models import Comment, Post


class BlogTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        now = timezone.now()
        cls.lan, cls.minh = (User.objects.create_user(name) for name in ("lan", "minh"))
        cls.old, cls.new, cls.future, cls.draft = (
            Post.objects.create(author=cls.lan, title=title, body="...", published_at=when)
            for title, when in (
                ("Cũ", now - timedelta(days=2)), ("Mới", now - timedelta(days=1)),
                ("Hẹn giờ", now + timedelta(days=1)), ("Nháp", None),
            )
        )

    def test_list_shows_published_posts_newest_first(self):
        self.assertEqual([p.title for p in self.client.get("/").context["post_list"]], ["Mới", "Cũ"])

    def test_hidden_posts_are_missing_for_everyone_but_the_author(self):
        for post in (self.future, self.draft):
            self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)
            self.client.force_login(self.minh)
            self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)
            self.client.force_login(self.lan)
            self.assertContains(self.client.get(post.get_absolute_url()), "(bản nháp)")
            self.client.logout()

    def test_queries_do_not_grow_with_comments(self):
        for n in range(8):
            Comment.objects.create(post=self.old, author=User.objects.create_user(f"u{n}"), text="hay")
        with self.assertNumQueries(2):
            self.assertContains(self.client.get("/"), "8 bình luận")
        with self.assertNumQueries(2):
            self.client.get(self.old.get_absolute_url())

    def test_comment_needs_login_and_a_published_post(self):
        url = reverse("comment-create", args=[self.old.pk])
        self.assertRedirects(self.client.post(url, {"text": "hay"}), f"/login/?next={url}")
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(reverse("comment-create", args=[self.draft.pk]), {"text": "x"}).status_code, 404)
        self.assertEqual(self.client.post(url, {"text": " "}).status_code, 422)
        self.assertRedirects(self.client.post(url, {"text": "<script>alert(1)</script>"}), self.old.get_absolute_url())
        self.assertContains(self.client.get(self.old.get_absolute_url()), "minh: &lt;script&gt;")
        self.assertEqual(Comment.objects.count(), 1)

    def test_only_the_author_edits(self):
        url = reverse("post-update", args=[self.old.pk])
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(url, {"title": "x", "body": "x"}).status_code, 404)
        self.client.force_login(self.lan)
        self.client.post(url, {"title": "Đã sửa", "body": "...", "published_at": ""})
        self.old.refresh_from_db()
        self.assertEqual((self.old.title, self.old.published_at), ("Đã sửa", None))

    def test_pages(self):
        for n in range(5):
            Post.objects.create(author=self.lan, title=f"T{n}", body="x", published_at=self.new.published_at)
        pages = [self.client.get(f"/?page={page}") for page in (1, 2)]
        titles = [post.title for page in pages for post in page.context["post_list"]]
        self.assertEqual((len(titles), len(set(titles))), (7, 7))
        self.assertContains(pages[0], "Trang 1 / 2")
        self.assertEqual(self.client.get("/?page=99").status_code, 404)
```

`assertNumQueries` canh N+1: 2 câu, dù có 1 hay 1000 bình luận. Bài 2: truy vấn là `Comment.objects.filter(Q(author=user) | Q(post__author=user))`.

Chạy thật: `python manage.py migrate`, `python manage.py createsuperuser`, `python manage.py runserver`.

# Lỗi hay gặp

1. **Chỉ lọc bản nháp ở trang danh sách.** Đoán số trong địa chỉ là đọc được. Test với cả người lạ, người dùng khác và tác giả.
2. **Quên bài hẹn giờ.** Lọc `published_at__isnull=False` cho hiện luôn bài của ngày mai.
3. **`{{ comment.text|safe }}` để hiện xuống dòng.** Mở cửa cho mã độc. Dùng `|linebreaks`, nó vẫn thoát ký tự.
4. **Hai `Count` trên hai quan hệ trong một truy vấn.** Các `JOIN` nhân số hàng lên (bài 008). Thêm `distinct=True`.
5. **Dùng `datetime.now()`.** Django làm việc với giờ có múi giờ. Dùng `timezone.now()`.

# Tóm tắt

- Quy tắc hiển thị thành phương thức của `QuerySet`.
- Trạng thái suy ra từ một cột duy nhất.
- Truy vấn bắt đầu từ người dùng khi sửa hoặc xóa.
- Test đủ ba vai: người lạ, người khác, tác giả.

Bài tiếp theo: `014-drf-serializers`, đưa dữ liệu ra dạng JSON cho ứng dụng khác dùng.
