title: Đăng nhập và phân quyền trong Django
+ https://docs.djangoproject.com/en/6.1/topics/auth/default/
+ https://docs.djangoproject.com/en/6.1/topics/auth/passwords/
+ https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html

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

## Ví dụ mẫu (I Do): ghi chú cá nhân

`notes/views.py`:

@@code notes/views.py

- `request.user.notes`: danh sách bắt đầu từ người đang đăng nhập, nên không thể lẫn của người khác.
- `get_object_or_404(Note, pk=note_id, owner=request.user)`: ghi chú của người khác trả về **404**, như thể nó không tồn tại. Trả 403 là xác nhận rằng nó có thật.
- `raise_exception=True`: thiếu quyền thì 403. Không có tham số này, người đã đăng nhập bị đưa về trang đăng nhập mãi. `login_required` đứng ngoài để người lạ vẫn được mời đăng nhập.
- Xóa chỉ nhận `POST`.

`config/urls.py` dùng view có sẵn cho đăng nhập và đăng xuất:

@@code config/urls.py

`demo.py` xem bên trong:

@@code demo.py

@@out demo.py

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

@@code notes/tests.py

`force_login` bỏ qua bước nhập mật khẩu, nên test nhanh hơn; chỉ dùng form đăng nhập thật trong test nói về chính việc đăng nhập. Bài 4: đổi `AUTH_USER_MODEL` khi đã có dữ liệu là một cuộc di chuyển rất khó.

# Lỗi hay gặp

1. **Chỉ có `login_required`.** Mọi người đã đăng nhập đọc được dữ liệu của nhau. Lọc theo chủ sở hữu trong mọi truy vấn.
2. **Ẩn nút trong template rồi coi như xong.** Người dùng vẫn gửi được request. Template chỉ để giao diện gọn; view mới là nơi chặn.
3. **`User.objects.create(password="...")`.** Lưu mật khẩu dạng chữ. Dùng `create_user` hoặc `set_password`.
4. **Kiểm tra tên người dùng: `if user.username == "admin"`.** Dùng quyền và nhóm; người thay đổi, quyền thì không.
5. **Liên kết `<a href="/logout/">`.** Django chỉ nhận đăng xuất bằng `POST` từ bản 5.0. Dùng một form nhỏ.
6. **Quên `LOGIN_URL`.** Người lạ bị đưa tới `/accounts/login/`, địa chỉ mặc định, và nhận 404. Đặt `LOGIN_URL = "login"` trong cấu hình.
7. **`SECRET_KEY` để trong mã nguồn trên máy chủ thật.** Ai có khóa này giả được phiên đăng nhập. Đọc từ biến môi trường.

# Tóm tắt

- Dùng hệ thống có sẵn; mật khẩu chỉ lưu dạng băm.
- Ba tầng: đã đăng nhập, có quyền loại việc, có quyền trên đối tượng.
- Dữ liệu của người khác trả về 404.
- Quyền gắn với nhóm, kiểm tra trong view.

Bài tiếp theo: `012-class-based-views`, bớt lặp lại giữa các view giống nhau.
=====QUIZ
# Quiz: Đăng nhập và phân quyền

Trả lời mà không mở lại bài.

1. Xác thực khác phân quyền thế nào? Mã 401/403 ứng với cái nào?
2. Django lưu gì trong cột `password`?
3. View có `@login_required` và `Note.objects.get(pk=note_id)`. Mô tả cách khai thác.
4. Vì sao trả 404 thay vì 403 cho ghi chú của người khác?
5. Nút "Xóa" được ẩn với người không có quyền. Đã đủ an toàn chưa?
6. `User.objects.create(username="lan", password="abc")` sai ở đâu?
7. Thêm người dùng vào nhóm xong, `has_perm` vẫn là `False`. Vì sao?
8. Tham số `next` sau khi đăng nhập có thể bị lợi dụng thế nào? Django chặn ra sao?

<details><summary>Đáp án gợi ý</summary>

1. Xác thực: bạn là ai (401). Phân quyền: bạn được làm gì (403).
2. Thuật toán, số vòng lặp, muối và bản băm; không có mật khẩu gốc.
3. Đăng nhập bằng tài khoản của mình rồi đổi số trong địa chỉ để đọc ghi chú người khác.
4. 403 xác nhận rằng ghi chú có tồn tại.
5. Chưa: request gửi thẳng vẫn chạy. View phải kiểm tra.
6. Mật khẩu lưu dạng chữ và không đăng nhập được. Dùng `create_user`.
7. Quyền được nhớ tạm trên đối tượng; lấy lại từ cơ sở dữ liệu.
8. Đưa người dùng sang trang giả mạo. `LoginView` chỉ chấp nhận địa chỉ cùng máy chủ.

</details>
