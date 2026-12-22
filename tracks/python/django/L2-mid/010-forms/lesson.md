---
title: "Form: nhận dữ liệu người dùng an toàn"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L1-junior/006-templates
  - tracks/python/django/L2-mid/009-model-relationships
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/forms/
  - https://docs.djangoproject.com/en/6.1/topics/forms/modelforms/
  - https://docs.djangoproject.com/en/6.1/ref/csrf/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo `Form` và `ModelForm`, kiểm tra từng trường và quan hệ giữa các trường.
2. Viết view xử lý cả hiển thị lẫn gửi form theo một khuôn chuẩn.
3. Giải thích CSRF là gì và `{% csrf_token %}` chặn nó ra sao.
4. Giới hạn những trường người dùng được phép sửa.

# Giải thích

Bài 006 dựng HTML bằng template. Khi người dùng gửi dữ liệu về, bạn phải làm bốn việc: đọc chuỗi từ `request.POST`, đổi kiểu, kiểm tra, và nếu sai thì hiện lại form **kèm những gì họ đã gõ**. `Form` làm cả bốn.

## Vòng đời

```text
GET  ──> form trống ──> hiện HTML
POST ──> form(request.POST) ──> is_valid()?
              ├─ sai:  hiện lại, có lỗi và dữ liệu cũ
              └─ đúng: cleaned_data ──> lưu ──> chuyển hướng
```

**Chuyển hướng** sau khi lưu là bắt buộc. Không có nó, người dùng bấm tải lại trang là gửi form lần nữa.

## Kiểm tra ở đâu?

1. Tham số của trường: `min_length`, `max_length`, kiểu `EmailField`.
2. `clean_<tên trường>()`: quy tắc riêng của một trường; phải **trả về** giá trị.
3. `clean()`: quy tắc giữa nhiều trường.

## CSRF

Bạn đang đăng nhập ở ngân hàng, rồi mở một trang lạ. Trang đó có form ẩn tự gửi lệnh chuyển tiền tới ngân hàng, và trình duyệt **tự kèm cookie** của bạn. Django chặn bằng một mã bí mật nằm trong form, được tạo cho riêng trình duyệt của bạn. Trang lạ không đọc được mã đó, nên yêu cầu bị từ chối với mã 403.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): quản lý sự kiện

`events/forms.py`:

```python
from django import forms

from events.models import Event


class ContactForm(forms.Form):
    email = forms.EmailField(label="Email")
    message = forms.CharField(label="Lời nhắn", min_length=10, widget=forms.Textarea)

    def clean_email(self) -> str:
        return self.cleaned_data["email"].lower()


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["name", "starts_on", "ends_on", "seats"]
        widgets = {name: forms.DateInput(attrs={"type": "date"}) for name in ("starts_on", "ends_on")}

    def clean(self) -> dict[str, object]:
        data = super().clean()
        starts_on, ends_on = data.get("starts_on"), data.get("ends_on")
        if starts_on and ends_on and ends_on < starts_on:
            self.add_error("ends_on", "Ngày kết thúc phải sau ngày bắt đầu.")
        return data
```

`demo.py` thử form mà không cần trình duyệt:

```python
import setup_demo  # noqa: F401

from events.forms import ContactForm, EventForm

good = ContactForm({"email": "Lan@Example.com", "message": "Cho tôi hỏi giá vé"})
print(good.is_valid(), good.cleaned_data["email"])

bad = ContactForm({"email": "lan", "message": "hi"})
print(bad.is_valid())
for field, errors in bad.errors.items():
    print(f"  {field}: {errors[0]}")

event = EventForm({"name": "Hội sách", "starts_on": "2026-03-10", "ends_on": "2026-03-01", "seats": "-1", "is_featured": "on"})
print(event.is_valid(), dict(event.errors.items()))

event = EventForm({"name": "Hội sách", "starts_on": "2026-03-10", "ends_on": "2026-03-12", "seats": "50", "is_featured": "on"})
saved = event.save()
print("saved:", saved.pk, saved.seats, "featured:", saved.is_featured)
print(EventForm(instance=saved)["seats"].value(), "<b>" in str(ContactForm({"email": "<b>"})))
```

```
True lan@example.com
False
  email: Nhập địa chỉ email.
  message: Giá trị này phải có ít nhất 10 kí tự (hiện có 2)
False {'seats': ['Đảm bảo giá trị này lớn hơn hoặc bằng với 0 .'], 'ends_on': ['Ngày kết thúc phải sau ngày bắt đầu.']}
saved: 1 50 featured: False
50 False
```

- `ModelForm` lấy kiểu, độ dài và nhãn từ model.
- Người dùng gửi thêm `is_featured=on`, nhưng trường đó không có trong `fields`, nên bị bỏ qua.
- Khi `clean()` chạy, trường đã sai sẽ **không có** trong `data`. Vì vậy dùng `data.get(...)`.
- Dữ liệu in ra HTML được tự động thoát ký tự, nên `<b>` không thành thẻ.

`events/views.py`:

```python
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from events.forms import EventForm
from events.models import Event


def event_list(request: HttpRequest) -> HttpResponse:
    return render(request, "events/list.html", {"events": Event.objects.order_by("starts_on")})


def edit_event(request: HttpRequest, event_id: int | None = None) -> HttpResponse:
    event = get_object_or_404(Event, pk=event_id) if event_id else None
    form = EventForm(request.POST or None, instance=event)
    if form.is_valid():
        form.save()
        messages.success(request, "Đã lưu sự kiện.")
        return redirect("event-list")
    return render(request, "events/form.html", {"form": form})
```

Một view lo cả tạo lẫn sửa. `request.POST or None`: khi là `GET` thì form không gắn dữ liệu, nên `is_valid()` là `False` và form trống được hiện ra.

Template `events/form.html`:

```text
<form method="post">
  {% csrf_token %}
  {{ form.as_div }}
  <button>Lưu</button>
</form>
```

## Cùng làm (We Do): không đặt sự kiện trong quá khứ

```python
class EventForm(forms.ModelForm):
    ...
    def ____(self):
        value = self.cleaned_data["starts_on"]
        if value < timezone.____():
            raise forms.____("Ngày này đã qua.")
        ____
```

Gợi ý: quy tắc này cần mấy trường? Quên dòng cuối thì `starts_on` thành gì?

Đáp án: `clean_starts_on`, `localdate`, `ValidationError`, `return value`. Quên trả về thì trường thành `None`.

## Tự làm (You Do)

1. Viết test: gửi form sai thì không lưu gì, và những gì người dùng đã gõ vẫn còn.
2. Viết test: gửi `is_featured=on` không làm sự kiện nổi bật.
3. Viết test: `POST` không có mã CSRF bị từ chối. Gợi ý: `Client(enforce_csrf_checks=True)`; client mặc định của test bỏ qua CSRF.
4. Thêm ô tìm kiếm dùng `Form` với `method="get"`. Form này có cần `csrf_token` không?

Lời giải bài 1 tới 3 (`events/tests.py`):

```python
from django.test import Client, TestCase
from django.urls import reverse

from events.models import Event

GOOD = {"name": "Hội sách", "starts_on": "2026-03-10", "ends_on": "2026-03-12", "seats": 50}


class EventFormTest(TestCase):
    def test_create_redirects_and_shows_a_message(self):
        response = self.client.post(reverse("event-create"), GOOD, follow=True)
        self.assertRedirects(response, reverse("event-list"))
        self.assertContains(response, "Đã lưu sự kiện.")
        self.assertContains(response, "Hội sách (10/03/2026)")

    def test_errors_keep_what_the_user_typed(self):
        response = self.client.post(reverse("event-create"), GOOD | {"ends_on": "2026-03-01"})
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context["form"], "ends_on", "Ngày kết thúc phải sau ngày bắt đầu.")
        self.assertContains(response, 'value="Hội sách"')
        self.assertFalse(Event.objects.exists())

    def test_one_day_event_is_allowed(self):
        self.client.post(reverse("event-create"), GOOD | {"ends_on": "2026-03-10"})
        self.assertTrue(Event.objects.exists())

    def test_users_cannot_feature_their_own_event(self):
        self.client.post(reverse("event-create"), GOOD | {"is_featured": "on"})
        self.assertFalse(Event.objects.get().is_featured)

    def test_edit_updates_the_same_row(self):
        event = Event.objects.create(**GOOD)
        self.client.post(reverse("event-edit", args=[event.pk]), GOOD | {"seats": 80})
        self.assertEqual(Event.objects.get().seats, 80)
        self.assertEqual(self.client.get(reverse("event-edit", args=[999])).status_code, 404)

    def test_post_without_a_csrf_token_is_refused(self):
        strict = Client(enforce_csrf_checks=True)
        self.assertEqual(strict.post(reverse("event-create"), GOOD).status_code, 403)
        self.assertFalse(Event.objects.exists())
```

Bài 4: không, vì `GET` không thay đổi dữ liệu.

# Lỗi hay gặp

1. **`fields = "__all__"`.** Ai đó thêm trường `is_paid` vào model, và từ đó người dùng tự sửa được nó. Luôn liệt kê từng trường.
2. **Đọc thẳng `request.POST["seats"]`.** Đó là chuỗi chưa kiểm tra. Dùng `form.cleaned_data`.
3. **Quên chuyển hướng sau khi lưu.** Tải lại trang tạo ra bản ghi thứ hai.
4. **Dùng `@csrf_exempt` cho hết lỗi 403.** Lỗi đó thường do thiếu `{% csrf_token %}`. Chỉ miễn cho webhook có cách xác thực khác, như chữ ký.
5. **Chỉ kiểm tra bằng JavaScript hoặc thuộc tính `required`.** Ai cũng gửi được request mà không qua trang của bạn.
6. **Thay đổi dữ liệu bằng `GET`.** Đường dẫn `/delete/5/` có thể bị trình duyệt tải trước hoặc bị nhúng vào thẻ ảnh.

# Tóm tắt

- `Form` đọc, đổi kiểu, kiểm tra và hiện lại lỗi.
- `ModelForm` với `fields` liệt kê rõ ràng.
- Lưu xong thì chuyển hướng.
- `{% csrf_token %}` trong mọi form `POST`.

Bài tiếp theo: `011-auth`, ai đang gửi form này, và họ được phép làm gì.
