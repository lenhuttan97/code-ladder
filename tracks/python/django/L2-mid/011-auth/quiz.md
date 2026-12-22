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
