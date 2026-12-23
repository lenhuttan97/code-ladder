title: DRF: token, quyền và quyền trên từng đối tượng
+ https://www.django-rest-framework.org/api-guide/authentication/
+ https://www.django-rest-framework.org/api-guide/throttling/
+ https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/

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

## Ví dụ mẫu (I Do): dự án và công việc

Quy tắc: chủ dự án làm được mọi thứ; thành viên xem và sửa công việc; người ngoài không biết dự án tồn tại.

`tasks/permissions.py`:

@@code tasks/permissions.py

`tasks/api.py`:

@@code tasks/api.py

- `projects_of(user)` là **một** định nghĩa cho "dự án mà người này thấy được", dùng ở cả ba đường.
- `validate_project` trả lời "Không có dự án này" cho cả hai trường hợp: không tồn tại và không có quyền.
- `perform_create` gắn chủ dự án từ token, không từ dữ liệu gửi lên.
- `LoginView` giới hạn 5 lần mỗi phút để việc dò mật khẩu chậm lại.

Cấu hình trong `settings.py`: `DEFAULT_PERMISSION_CLASSES` là `IsAuthenticated`. View mới quên khai báo quyền thì vẫn đòi đăng nhập. Mặc định gốc của DRF là `AllowAny`, tức mở cho mọi người.

`demo.py`:

@@code demo.py

@@out demo.py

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

@@code tasks/tests.py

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
=====QUIZ
# Quiz: Xác thực và quyền trong DRF

Trả lời mà không mở lại bài.

1. Authentication và permission trả lời hai câu hỏi nào?
2. `has_object_permission` không chạy trong những trường hợp nào?
3. Vì sao đặt `IsAuthenticated` làm mặc định cho cả dự án?
4. Người ngoài nhận 404, thành viên nhận 403. Vì sao khác nhau?
5. API lọc đúng danh sách và chi tiết. Nêu một cách khác để chạm vào dự án của người khác.
6. `permission_classes = [A, B]`: cần cả hai hay chỉ một?
7. Điện thoại của người dùng bị mất. Làm sao vô hiệu token trên đó?
8. Vì sao giới hạn tần suất ở đường dẫn đăng nhập?

<details><summary>Đáp án gợi ý</summary>

1. Bạn là ai? Bạn được làm việc này không?
2. Danh sách, thao tác tạo, và khi bạn tự lấy đối tượng mà không qua `get_object()`.
3. View mới quên khai báo thì vẫn an toàn.
4. Thành viên đã biết dự án tồn tại; với người ngoài, 403 sẽ tiết lộ điều đó.
5. Gửi id của dự án đó trong dữ liệu khi tạo hoặc sửa công việc.
6. Cả hai.
7. Xóa bản ghi `Token` của người đó; lần sau phải đăng nhập lại.
8. Để việc dò mật khẩu tự động chậm lại.

</details>
