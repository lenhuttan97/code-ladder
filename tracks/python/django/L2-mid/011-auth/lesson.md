---
title: "Đăng nhập và phân quyền trong Django"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/010-forms
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/auth/
  - https://docs.djangoproject.com/en/6.1/topics/auth/default/
  - https://docs.djangoproject.com/en/6.1/topics/auth/passwords/
  - https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng hệ thống có sẵn cho đăng ký, đăng nhập, đăng xuất.
2. Phân biệt *xác thực* (bạn là ai) với *phân quyền* (bạn được làm gì).
3. Chặn người dùng chạm vào dữ liệu của người khác.
4. Cấp quyền theo nhóm và kiểm tra bằng `permission_required`.

# Giải thích

Bài 010 nhận dữ liệu từ bất kỳ ai. Bây giờ cần biết ai đang gửi. Tự viết phần đăng nhập rất dễ sai ở những chỗ khó thấy, và Django có sẵn `django.contrib.auth` đã được kiểm chứng nhiều năm. Hãy dùng nó.

## Chuyện gì xảy ra khi đăng nhập

1. Người dùng gửi tên và mật khẩu.
2. Django băm mật khẩu rồi so với bản băm đã lưu. **Mật khẩu gốc không bao giờ được lưu.**
3. Đúng thì tạo một phiên (session) và gửi cookie chứa mã phiên.
4. Các request sau kèm cookie, nên `request.user` là người đó. Chưa đăng nhập thì là `AnonymousUser`.

## Ba tầng kiểm tra

| Câu hỏi | Công cụ |
|---|---|
| Đã đăng nhập chưa? | `@login_required` |
| Có quyền làm **loại** việc này không? | `@permission_required` |
| Có quyền trên **đúng đối tượng này** không? | lọc theo chủ sở hữu trong truy vấn |

Tầng thứ ba hay bị quên nhất. Minh đã đăng nhập, sửa `/notes/7/` thành `/notes/8/`, và đọc được ghi chú của Lan. Lỗ hổng này tên là **IDOR**.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): ghi chú cá nhân

`notes/views.py`:

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from notes.models import Note


@login_required
def note_list(request: HttpRequest) -> HttpResponse:
    return render(request, "notes/list.html", {"notes": request.user.notes.order_by("-pk")})


@login_required
@require_POST
def delete_note(request: HttpRequest, note_id: int) -> HttpResponse:
    get_object_or_404(Note, pk=note_id, owner=request.user).delete()
    return redirect("note-list")


@login_required
@permission_required("notes.publish_note", raise_exception=True)
@require_POST
def publish_note(request: HttpRequest, note_id: int) -> HttpResponse:
    note = get_object_or_404(Note, pk=note_id)
    note.is_public = True
    note.save(update_fields=["is_public"])
    return redirect("note-list")


def sign_up(request: HttpRequest) -> HttpResponse:
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "registration/sign_up.html", {"form": form})
```

- `request.user.notes`: danh sách bắt đầu từ người đang đăng nhập, nên không thể lẫn của người khác.
- `get_object_or_404(Note, pk=note_id, owner=request.user)`: ghi chú của người khác trả về **404**, như thể nó không tồn tại. Trả 403 là xác nhận rằng nó có thật.
- `raise_exception=True`: thiếu quyền thì 403. Không có tham số này, người đã đăng nhập bị đưa về trang đăng nhập mãi. `login_required` đứng ngoài để người lạ vẫn được mời đăng nhập.
- Xóa chỉ nhận `POST`.

`config/urls.py` dùng view có sẵn cho đăng nhập và đăng xuất:

```python
from django.contrib.auth import views as auth_views
from django.urls import path

from notes import views

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("sign-up/", views.sign_up, name="sign-up"),
    path("", views.note_list, name="note-list"),
    path("notes/<int:note_id>/delete/", views.delete_note, name="note-delete"),
    path("notes/<int:note_id>/publish/", views.publish_note, name="note-publish"),
]
```

`demo.py` xem bên trong:

```python
import setup_demo  # noqa: F401
from django.contrib.auth import authenticate
from django.contrib.auth.models import Group, Permission, User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

lan = User.objects.create_user("lan", password="con-meo-an-ca-kho")
algorithm, iterations, *_ = lan.password.split("$")
print("stored as:", algorithm, "| contains the password:", "con-meo" in lan.password)
print("right:", authenticate(username="lan", password="con-meo-an-ca-kho"), "| wrong:", authenticate(username="lan", password="x"))

for password in ("123", "password1234"):
    try:
        validate_password(password)
        print(password, "accepted")
    except ValidationError as error:
        print(password, "refused:", len(error.messages), "reason(s)")

editors = Group.objects.create(name="editors")
editors.permissions.add(Permission.objects.get(codename="publish_note"))
print("before:", lan.has_perm("notes.publish_note"))
lan.groups.add(editors)
print("same object:", lan.has_perm("notes.publish_note"), "| fetched again:", User.objects.get(pk=lan.pk).has_perm("notes.publish_note"))
```

```
stored as: pbkdf2_sha256 | contains the password: False
right: lan | wrong: None
123 refused: 2 reason(s)
password1234 refused: 1 reason(s)
before: False
same object: False | fetched again: True
```

Mật khẩu `password1234` đủ dài nhưng vẫn bị từ chối vì quá phổ biến. Dòng cuối cho thấy quyền được **nhớ tạm** trên đối tượng: sau khi thêm vào nhóm phải lấy lại người dùng.

## Cùng làm (We Do): sửa ghi chú

```python
@____
def edit_note(request, note_id):
    note = get_object_or_404(Note, pk=note_id, ____)
    form = NoteForm(request.POST or None, instance=note)
    ...
```

`NoteForm.Meta.fields` có nên chứa `owner` không?

Gợi ý: nếu người dùng gửi `owner=3` thì chuyện gì xảy ra?

Đáp án: `login_required`, `owner=request.user`. Không: chủ sở hữu do máy chủ quyết định.

## Tự làm (You Do)

1. Viết test: Minh xóa ghi chú của Lan thì nhận 404, và ghi chú còn nguyên.
2. Viết test: `/login/?next=https://evil.example` không đưa người dùng sang trang lạ.
3. Viết test cho cả ba trạng thái của việc đăng bài: chưa đăng nhập, thiếu quyền, đủ quyền.
4. Thêm đăng nhập bằng email thay cho tên. Đọc phần *Customizing authentication*. Vì sao nên quyết định điều này **trước** migration đầu tiên?

Lời giải bài 1 tới 3 (`notes/tests.py`):

```python
from django.contrib.auth.models import Permission, User
from django.test import TestCase
from django.urls import reverse

from notes.models import Note

PASSWORD = "con-meo-an-ca-kho"


class AuthTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh = (User.objects.create_user(name, password=PASSWORD) for name in ("lan", "minh"))
        cls.note = Note.objects.create(owner=cls.lan, text="bí mật của Lan")

    def test_strangers_are_sent_to_login_and_back(self):
        response = self.client.get(reverse("note-list"))
        self.assertRedirects(response, "/login/?next=/")
        response = self.client.post("/login/?next=/", {"username": "lan", "password": PASSWORD})
        self.assertRedirects(response, "/")

    def test_login_never_redirects_to_another_site(self):
        response = self.client.post("/login/?next=https://evil.example", {"username": "lan", "password": PASSWORD})
        self.assertRedirects(response, "/")

    def test_people_see_only_their_notes(self):
        self.client.force_login(self.minh)
        self.assertNotContains(self.client.get("/"), "bí mật của Lan")

    def test_other_peoples_notes_look_missing(self):
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(reverse("note-delete", args=[self.note.pk])).status_code, 404)
        self.assertTrue(Note.objects.filter(pk=self.note.pk).exists())

    def test_owner_deletes_with_post_only(self):
        self.client.force_login(self.lan)
        url = reverse("note-delete", args=[self.note.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertRedirects(self.client.post(url), "/")
        self.assertFalse(Note.objects.exists())

    def test_publishing_needs_the_permission(self):
        url = reverse("note-publish", args=[self.note.pk])
        self.assertRedirects(self.client.post(url), f"/login/?next={url}")
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(url).status_code, 403)
        self.minh.user_permissions.add(Permission.objects.get(codename="publish_note"))
        self.assertRedirects(self.client.post(url), "/")
        self.note.refresh_from_db()
        self.assertTrue(self.note.is_public)

    def test_sign_up_refuses_short_passwords(self):
        for password, count in (("ngan", 0), (PASSWORD, 1)):
            self.client.post("/sign-up/", {"username": "hoa", "password1": password, "password2": password})
            self.assertEqual(User.objects.filter(username="hoa").count(), count)
```

`force_login` bỏ qua bước nhập mật khẩu, nên test nhanh hơn; chỉ dùng form đăng nhập thật trong test nói về chính việc đăng nhập. Bài 4: đổi `AUTH_USER_MODEL` khi đã có dữ liệu là một cuộc di chuyển rất khó.

# Lỗi hay gặp

1. **Chỉ có `login_required`.** Mọi người đã đăng nhập đọc được dữ liệu của nhau. Lọc theo chủ sở hữu trong mọi truy vấn.
2. **Ẩn nút trong template rồi coi như xong.** Người dùng vẫn gửi được request. Template chỉ để giao diện gọn; view mới là nơi chặn.
3. **`User.objects.create(password="...")`.** Lưu mật khẩu dạng chữ. Dùng `create_user` hoặc `set_password`.
4. **Kiểm tra tên người dùng: `if user.username == "admin"`.** Dùng quyền và nhóm; người thay đổi, quyền thì không.
5. **Liên kết `<a href="/logout/">`.** Django chỉ nhận đăng xuất bằng `POST` từ bản 5.0. Dùng một form nhỏ.
6. **Quên `LOGIN_URL`.** Người lạ bị đưa tới `/accounts/login/`, địa chỉ mặc định, và nhận 404. Đặt `LOGIN_URL = "login"` trong cấu hình.
7. **`SECRET_KEY` để trong mã nguồn trên máy chủ thật.** Ai có khóa này giả được dữ liệu mà Django ký, như liên kết đặt lại mật khẩu hoặc phiên lưu trong cookie. Đọc từ biến môi trường.

# Tóm tắt

- Dùng hệ thống có sẵn; mật khẩu chỉ lưu dạng băm.
- Ba tầng: đã đăng nhập, có quyền loại việc, có quyền trên đối tượng.
- Dữ liệu của người khác trả về 404.
- Quyền gắn với nhóm, kiểm tra trong view.

Bài tiếp theo: `012-class-based-views`, bớt lặp lại giữa các view giống nhau.
