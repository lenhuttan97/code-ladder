# Quiz: Bảo mật ứng dụng

Trả lời mà không mở lại bài.

1. Lan đăng nhập đúng và xem được đơn của Minh. Đây là lỗi xác thực hay phân quyền?
2. Muối dùng để làm gì? Muối có cần giữ bí mật không?
3. Vì sao SHA-256 không hợp để lưu mật khẩu, dù rất an toàn cho việc khác?
4. Vì sao nên lưu số vòng lặp cùng với giá trị băm?
5. API trả 403 cho đơn của người khác và 404 cho đơn không tồn tại. Thông tin nào bị lộ?
6. `root.resolve(name)` rồi kiểm tra `startsWith(root)` mà quên `normalize()`. Tên file nào lọt qua?
7. Sửa: `stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'")`.
8. Khóa API lỡ commit lên Git, bạn xóa ở commit tiếp theo. Còn phải làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Phân quyền.
2. Làm cho hai mật khẩu giống nhau có giá trị băm khác nhau, nên không tính sẵn được bảng tra. Không cần giữ bí mật.
3. Nó quá nhanh, kẻ tấn công thử được hàng tỷ mật khẩu mỗi giây.
4. Để tăng số vòng về sau mà vẫn kiểm tra được mật khẩu cũ.
5. Đơn nào có tồn tại. Trả cùng một câu cho cả hai.
6. `../../etc/passwd`: chuỗi vẫn bắt đầu bằng thư mục gốc cho tới khi được rút gọn.
7. `PreparedStatement` với `WHERE name = ?` và `setString(1, name)`.
8. Thu hồi khóa và tạo khóa mới ngay; khóa vẫn nằm trong lịch sử và các bản clone.

</details>
