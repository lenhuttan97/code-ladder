# Quiz: Kiến trúc hướng sự kiện

Trả lời mà không mở lại bài.

1. Tên nào là sự kiện, tên nào là lệnh: `OrderShipped`, `ChargeCard`, `UserRegistered`, `ResizeImage`?
2. Sự kiện chỉ có `id`. Service gửi bị chết thì người nghe xử lý được không?
3. Sự kiện mang đủ dữ liệu giải quyết vấn đề ở câu 2, và tạo ra vấn đề mới nào?
4. Tính số dư từ: nạp 50, rút 20, nạp 10. Số dư sau sự kiện thứ hai là bao nhiêu? Bảng chỉ có cột `balance` có trả lời được không?
5. Trong event sourcing, kiểm tra "đủ tiền không" ở lúc nào: trước hay sau khi ghi sự kiện?
6. Đơn hàng đổi trạng thái ba lần trong một giây. Người nghe kiểu báo tin có thể bỏ sót điều gì?
7. Sự kiện phiên bản 5 đến trước phiên bản 4. Người nghe nên làm gì với phiên bản 4?
8. Cho một ví dụ không nên dùng sự kiện, và nói vì sao.

<details><summary>Đáp án gợi ý</summary>

1. Sự kiện: `OrderShipped`, `UserRegistered`. Lệnh: hai tên còn lại.
2. Không, vì phải gọi lại để lấy chi tiết.
3. Bản sao có thể cũ, tin nhắn to hơn, và cấu trúc dữ liệu thành cam kết chung.
4. 30. Không.
5. Trước. Sự kiện đã ghi là việc đã xảy ra.
6. Các trạng thái ở giữa, vì mỗi lần hỏi lại đều thấy trạng thái mới nhất.
7. Bỏ qua.
8. Khi người dùng cần câu trả lời ngay, như kiểm tra mật khẩu. Gọi trực tiếp đơn giản hơn.

</details>
