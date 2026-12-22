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
