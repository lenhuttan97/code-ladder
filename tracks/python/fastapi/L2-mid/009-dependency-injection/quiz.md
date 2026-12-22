# Quiz: Dependency injection

Trả lời mà không mở lại bài.

1. Dependency khác gì với việc gọi thẳng hàm trong thân endpoint?
2. Viết dependency mở file và luôn đóng nó sau request.
3. Hai dependency cùng cần `get_db` trong một request. Có mấy kết nối?
4. Phân biệt 401 và 403 trong ví dụ này.
5. Endpoint chỉ cần chặn người lạ, không dùng thông tin người dùng. Khai báo thế nào?
6. `Depends(get_user())` sai ở đâu?
7. Test thay `get_user` bằng bản giả nhưng các test sau cũng bị ảnh hưởng. Sửa ra sao?
8. Làm thế nào để cả nhóm route `/admin/...` đều cần quyền quản trị mà không ghi lại ở từng endpoint?

<details><summary>Đáp án gợi ý</summary>

1. FastAPI đọc được tham số của nó (query, header), dọn dẹp giúp, dùng lại trong request, và thay được khi test.
2. `def get_file(): f = open(...)`, rồi `try: yield f` và `finally: f.close()`.
3. Một: kết quả được dùng chung trong request.
4. 401: chưa xác định được người dùng. 403: đã biết nhưng không đủ quyền.
5. `dependencies=[Depends(get_user)]` trong decorator.
6. Gọi hàm ngay lúc khai báo. Bỏ ngoặc.
7. `app.dependency_overrides.clear()` trong phần dọn dẹp của fixture.
8. `APIRouter(prefix="/admin", dependencies=[Depends(require_admin)])`.

</details>
