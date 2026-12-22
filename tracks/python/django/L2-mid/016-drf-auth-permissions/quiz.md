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
