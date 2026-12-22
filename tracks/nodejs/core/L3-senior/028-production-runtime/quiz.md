# Quiz: Chạy production

Trả lời mà không mở lại bài.

1. Liveness và readiness: nền tảng làm gì khi mỗi cái trả lỗi?
2. Database chết. `/livez` và `/readyz` nên trả gì? Vì sao không để cả hai trả lỗi?
3. Sắp đúng thứ tự: đóng database, báo chưa sẵn sàng, thoát, ngừng nhận kết nối, chờ request xong.
4. Vì sao cần hạn chót khi tắt êm?
5. Tiến trình thoát với mã 143. Chuyện gì đã xảy ra?
6. Container 2 GB. Đặt `--max-old-space-size` khoảng bao nhiêu? Vì sao không phải 2048?
7. Bạn không đặt `NODE_ENV`. Giá trị là gì, và Node.js chạy khác đi thế nào?
8. `/readyz` trả nguyên văn lỗi của database cho dễ tìm nguyên nhân. Nhận xét?

<details><summary>Đáp án gợi ý</summary>

1. Liveness lỗi: khởi động lại. Readiness lỗi: ngừng gửi request.
2. `/livez` 200, `/readyz` 503. Khởi động lại ứng dụng không chữa được database, còn làm sự cố nặng thêm.
3. Báo chưa sẵn sàng, ngừng nhận kết nối, chờ request xong, đóng database, thoát.
4. Một request treo sẽ giữ tiến trình tới khi bị giết hẳn.
5. Nhận `SIGTERM` mà không xử lý.
6. Khoảng 1500. Còn `Buffer`, vùng ngoài heap và chính Node.js.
7. `undefined`. Node.js không đổi gì; chỉ vài thư viện đọc biến này.
8. Lộ địa chỉ, tên người dùng, có thể cả mật khẩu. Trả tên phụ thuộc, ghi chi tiết vào log.

</details>
