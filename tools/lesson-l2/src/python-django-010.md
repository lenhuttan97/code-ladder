title: Form: nhận dữ liệu người dùng an toàn
+ https://docs.djangoproject.com/en/6.1/topics/forms/modelforms/
+ https://docs.djangoproject.com/en/6.1/ref/csrf/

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

## Ví dụ mẫu (I Do): quản lý sự kiện

`events/forms.py`:

@@code events/forms.py

`demo.py` thử form mà không cần trình duyệt:

@@code demo.py

@@out demo.py

- `ModelForm` lấy kiểu, độ dài và nhãn từ model.
- Người dùng gửi thêm `is_featured=on`, nhưng trường đó không có trong `fields`, nên bị bỏ qua.
- Khi `clean()` chạy, trường đã sai sẽ **không có** trong `data`. Vì vậy dùng `data.get(...)`.
- Dữ liệu in ra HTML được tự động thoát ký tự, nên `<b>` không thành thẻ.

`events/views.py`:

@@code events/views.py

Một view lo cả tạo lẫn sửa. `request.POST or None`: khi là `GET` thì form không gắn dữ liệu, nên `is_valid()` là `False` và form trống được hiện ra.

Template `events/form.html`:

@@code events/templates/events/form.html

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

@@code events/tests.py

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
=====QUIZ
# Quiz: Form

Trả lời mà không mở lại bài.

1. Kể bốn việc `Form` làm thay bạn.
2. Vì sao phải chuyển hướng sau khi lưu thành công?
3. `clean_price` quên `return`. Hậu quả?
4. Trong `clean()`, vì sao dùng `data.get("starts_on")` thay vì `data["starts_on"]`?
5. Mô tả một cuộc tấn công CSRF bằng ví dụ của bạn. Mã CSRF chặn nó thế nào?
6. `fields = "__all__"` nguy hiểm ra sao khi model thay đổi?
7. Người dùng tắt JavaScript và sửa HTML để bỏ `required`. Dữ liệu trống có vào được cơ sở dữ liệu không?
8. Nút "Xóa" là một liên kết `<a href="/delete/5/">`. Vấn đề là gì?

<details><summary>Đáp án gợi ý</summary>

1. Đọc dữ liệu, đổi kiểu, kiểm tra, hiện lại kèm lỗi và giá trị đã nhập.
2. Để tải lại trang không gửi form lần nữa.
3. `cleaned_data["price"]` thành `None`.
4. Trường không hợp lệ bị bỏ khỏi `data`, truy cập trực tiếp sẽ ném `KeyError`.
5. Trang lạ khiến trình duyệt đang đăng nhập gửi yêu cầu. Trang đó không biết mã bí mật nên yêu cầu bị từ chối.
6. Trường mới tự động được người dùng sửa.
7. Không: máy chủ kiểm tra lại trong `is_valid()`.
8. `GET` làm thay đổi dữ liệu: tải trước, bot, hay thẻ ảnh đều kích hoạt được, và không có CSRF.

</details>
