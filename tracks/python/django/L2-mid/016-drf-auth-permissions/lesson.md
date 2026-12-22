---
title: "DRF: token, quyền và quyền trên từng đối tượng"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/011-auth
  - tracks/python/django/L2-mid/015-drf-viewsets-routers
status: verified
scene3d: null
sources:
  - https://www.django-rest-framework.org/api-guide/permissions/
  - https://www.django-rest-framework.org/api-guide/authentication/
  - https://www.django-rest-framework.org/api-guide/throttling/
  - https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Cho ứng dụng khác đăng nhập bằng token, và thu hồi token.
2. Viết permission class cho quyền trên đối tượng.
3. Bảo vệ cả ba đường vào: danh sách, chi tiết, và **id nằm trong dữ liệu gửi lên**.
4. Kiểm tra quyền bằng một bảng vai trò × thao tác.

# Giải thích

Bài 011 dùng cookie phiên cho trình duyệt. Ứng dụng di động và script thường dùng **token**: đăng nhập một lần nhận một chuỗi bí mật, rồi gửi kèm mỗi request trong header `Authorization: Token ...`.

DRF tách hai việc:

- **Authentication**: đọc cookie hoặc token, cho ra `request.user`.
- **Permission**: người đó có được làm việc này không? Gồm hai bước:
  - `has_permission`: trước khi chạm tới đối tượng (đã đăng nhập chưa?);
  - `has_object_permission`: sau khi `get_object()` lấy được đối tượng (có phải chủ không?).

`has_object_permission` **không** chạy cho danh sách và cho thao tác tạo. Vì vậy chỉ có permission là chưa đủ.

## Ba đường vào

| Đường | Chặn bằng |
|---|---|
| `GET /tasks/` | `get_queryset()` lọc theo người dùng |
| `GET /tasks/7/` | cùng `get_queryset()`, nên thành 404 |
| `POST /tasks/ {"project": 9}` | kiểm tra trong serializer |

Đường thứ ba hay bị quên nhất: người dùng không **đọc** được dự án 9 nhưng vẫn nhét công việc vào nó được.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): dự án và công việc

Quy tắc: chủ dự án làm được mọi thứ; thành viên xem và sửa công việc; người ngoài không biết dự án tồn tại.

`tasks/permissions.py`:

```python
from rest_framework.permissions import SAFE_METHODS, BasePermission
from rest_framework.request import Request
from rest_framework.views import APIView

from tasks.models import Project, Task


class IsOwnerOrReadOnly(BasePermission):
    message = "Chỉ chủ dự án được thay đổi."

    def has_object_permission(self, request: Request, view: APIView, project: Project) -> bool:
        return request.method in SAFE_METHODS or project.owner_id == request.user.pk


class OnlyOwnerDeletes(BasePermission):
    def has_object_permission(self, request: Request, view: APIView, task: Task) -> bool:
        return request.method != "DELETE" or task.project.owner_id == request.user.pk
```

`tasks/api.py`:

```python
from django.db.models import Q, QuerySet
from rest_framework import serializers, viewsets
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import ScopedRateThrottle

from tasks.models import Project, Task
from tasks.permissions import IsOwnerOrReadOnly, OnlyOwnerDeletes


def projects_of(user) -> QuerySet[Project]:
    return Project.objects.filter(Q(owner=user) | Q(members=user)).distinct()


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "name"]


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "project", "title", "is_done"]

    def validate_project(self, project: Project) -> Project:
        if not projects_of(self.context["request"].user).filter(pk=project.pk).exists():
            raise serializers.ValidationError("Không có dự án này.", code="does_not_exist")
        return project


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self) -> QuerySet[Project]:
        return projects_of(self.request.user).order_by("name", "pk")

    def perform_create(self, serializer: ProjectSerializer) -> None:
        serializer.save(owner=self.request.user)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, OnlyOwnerDeletes]

    def get_queryset(self) -> QuerySet[Task]:
        return Task.objects.filter(project__in=projects_of(self.request.user)).select_related("project").order_by("pk")


class LoginView(ObtainAuthToken):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"
```

- `projects_of(user)` là **một** định nghĩa cho "dự án mà người này thấy được", dùng ở cả ba đường.
- `validate_project` trả lời "Không có dự án này" cho cả hai trường hợp: không tồn tại và không có quyền.
- `perform_create` gắn chủ dự án từ token, không từ dữ liệu gửi lên.
- `LoginView` giới hạn 5 lần mỗi phút để việc dò mật khẩu chậm lại.

Cấu hình trong `settings.py`: `DEFAULT_PERMISSION_CLASSES` là `IsAuthenticated`. View mới quên khai báo quyền thì vẫn đòi đăng nhập. Mặc định gốc của DRF là `AllowAny`, tức mở cho mọi người.

`demo.py`:

```python
import setup_demo  # noqa: F401
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from tasks.models import Project

lan, minh, hoa = (User.objects.create_user(name, password="con-meo-an-ca") for name in ("lan", "minh", "hoa"))
project = Project.objects.create(owner=lan, name="Mở quán")
project.members.add(minh)


def client_for(name):
    client = APIClient()
    token = client.post("/api/login/", {"username": name, "password": "con-meo-an-ca"}).json()["token"]
    client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
    return client


stranger = APIClient().get("/api/projects/")
print("no token:", stranger.status_code, stranger.headers["WWW-Authenticate"])
for name in ("lan", "minh", "hoa"):
    client = client_for(name)
    read = client.get("/api/projects/1/").status_code
    change = client.patch("/api/projects/1/", {"name": "Quán trà"})
    print(f"{name:5} read {read}, change {change.status_code}", change.json().get("detail", ""))
```

```
no token: 401 Token
lan   read 200, change 200 
minh  read 200, change 403 Chỉ chủ dự án được thay đổi.
hoa   read 404, change 404 No Project matches the given query.
```

Minh là thành viên: đọc được, sửa thì 403. Hoa là người ngoài: 404.

## Cùng làm (We Do): chỉ sửa trong giờ làm việc

```python
class OfficeHours(BasePermission):
    message = "Chỉ sửa được từ 8h tới 18h."

    def ____(self, request, view):
        if request.method in ____:
            return True
        return 8 <= timezone.localtime().hour < ____
```

Gợi ý: quy tắc này có cần biết đối tượng nào không? Đọc dữ liệu có bị giới hạn không?

Đáp án: `has_permission`, `SAFE_METHODS`, `18`. Dùng cùng các quyền khác: `[IsAuthenticated, OfficeHours]`; mọi quyền trong danh sách đều phải đồng ý.

## Tự làm (You Do)

1. Lập bảng bốn vai (người lạ, người ngoài, thành viên, chủ) và bốn thao tác. Điền mã trạng thái mong đợi, rồi biến bảng thành test.
2. Viết test cho đường vào thứ ba, cả khi `POST` lẫn `PATCH`.
3. Thêm `POST /api/logout/` xóa token.
4. Token của `TokenAuthentication` không hết hạn. Tìm hiểu một cách có hạn dùng, và nêu đánh đổi.

Lời giải bài 1 và 2 (`tasks/tests.py`):

```python
from django.contrib.auth.models import User
from django.core.cache import cache
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from tasks.models import Project, Task


class PermissionTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh, cls.hoa = (User.objects.create_user(n, password="con-meo-an-ca") for n in ("lan", "minh", "hoa"))
        cls.project = Project.objects.create(owner=cls.lan, name="Quán")
        cls.project.members.add(cls.minh)
        cls.task = Task.objects.create(project=cls.project, title="Mua ly")
        cls.task_url, cls.project_url = f"/api/tasks/{cls.task.pk}/", f"/api/projects/{cls.project.pk}/"

    def setUp(self):
        cache.clear()

    def statuses(self, method, url, data=None):
        result = []
        for user in (None, self.hoa, self.minh, self.lan):
            self.client.force_authenticate(user)
            result.append(getattr(self.client, method)(url, data).status_code)
        return result

    def test_matrix_stranger_outsider_member_owner(self):
        self.assertEqual(self.statuses("get", self.project_url), [401, 404, 200, 200])
        self.assertEqual(self.statuses("patch", self.project_url, {"name": "x"}), [401, 404, 403, 200])
        self.assertEqual(self.statuses("patch", self.task_url, {"is_done": True}), [401, 404, 200, 200])
        self.assertEqual(self.statuses("delete", self.task_url), [401, 404, 403, 204])

    def test_lists_never_show_other_projects(self):
        self.client.force_authenticate(self.hoa)
        self.assertEqual(self.client.get("/api/projects/").json(), [])
        self.assertEqual(self.client.get("/api/tasks/").json(), [])

    def test_cannot_put_a_task_into_a_foreign_project(self):
        secret = Project.objects.create(owner=self.hoa, name="Bí mật")
        self.client.force_authenticate(self.minh)
        for response in (
            self.client.post("/api/tasks/", {"project": secret.pk, "title": "x"}),
            self.client.patch(self.task_url, {"project": secret.pk}),
        ):
            self.assertEqual(response.status_code, 400)
            self.assertEqual(response.json(), {"project": ["Không có dự án này."]})

    def test_owner_comes_from_the_token(self):
        self.client.force_authenticate(self.minh)
        self.client.post("/api/projects/", {"name": "Mới", "owner": self.lan.pk})
        self.assertEqual(Project.objects.get(name="Mới").owner, self.minh)

    def test_token_login_and_revocation(self):
        token = self.client.post("/api/login/", {"username": "lan", "password": "con-meo-an-ca"}).json()["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.assertEqual(self.client.get("/api/projects/").status_code, 200)
        Token.objects.filter(user=self.lan).delete()
        self.assertEqual(self.client.get("/api/projects/").status_code, 401)

    def test_password_guessing_is_slowed_down(self):
        codes = [self.client.post("/api/login/", {"username": "lan", "password": "sai"}).status_code for _ in range(6)]
        self.assertEqual(codes, [400] * 5 + [429])
```

Test đầu tiên là cả bảng quyền trong bốn dòng. Đọc nó là biết hệ thống cho phép gì.

# Lỗi hay gặp

1. **Chỉ viết `has_object_permission`.** Danh sách vẫn hiện mọi thứ. Lọc trong `get_queryset`.
2. **`Task.objects.get(pk=pk)` trong một `@action`.** Bỏ qua cả bộ lọc lẫn quyền trên đối tượng. Dùng `self.get_object()`.
3. **Tin vào id trong dữ liệu gửi lên.** Kiểm tra mọi khóa ngoại mà người dùng được chọn.
4. **Lưu token trong `localStorage` của trang web.** Mã độc chạy trong trang đọc được nó. Trang web cùng máy chủ thì dùng cookie phiên `HttpOnly`.
5. **Chỉ dựa vào giới hạn tần suất của DRF.** Nó đếm theo địa chỉ IP qua bộ nhớ đệm, và nhiều tiến trình dùng bộ nhớ riêng thì đếm riêng. Trên máy chủ thật cần bộ nhớ đệm chung như Redis.

# Tóm tắt

- Token cho ứng dụng, cookie phiên cho trình duyệt.
- Mặc định đòi đăng nhập; mở ra khi có lý do.
- Một hàm duy nhất định nghĩa "ai thấy gì", dùng cho danh sách, chi tiết và khóa ngoại.
- Bảng vai trò × thao tác là bộ test quyền tốt nhất.

Bài tiếp theo: `017-project-drf-api`, mở API cho blog.
