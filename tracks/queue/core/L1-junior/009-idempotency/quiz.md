# Quiz: Idempotency

1. Định nghĩa idempotent. Cho một ví dụ đời thường.
2. Phân loại: `DELETE FROM t WHERE id = 5`, `UPDATE t SET n = n + 1`, `UPDATE t SET n = 7`, gửi SMS.
3. Vì sao ghi id và ghi kết quả phải trong cùng transaction? Xét cả hai thứ tự.
4. Bản trùng có cần ack không?
5. Vì sao để khóa chính chặn trùng tốt hơn `SELECT` rồi `INSERT`?
6. **Đoán kết quả.** Số dư 100. Nhận `(k1, 30)`, `(k2, 30)`, `(k1, 30)`, đều qua `handle` trong bài. Số dư cuối?
7. Khóa idempotency tốt có hai tính chất nào?
8. **Tìm lỗi.** Khóa là `f"{user_id}-{amount}"`. Khách mua hai ly trà cùng giá trong một ngày thì sao?
9. **Tìm lỗi.** Đơn hàng đang `shipped` bỗng về `paid`. Consumer chỉ "đặt trạng thái". Nguyên nhân và cách sửa?
10. Consumer gọi API thanh toán bên ngoài. Transaction trong cơ sở dữ liệu của bạn có bảo vệ được không? Làm gì thêm?

<details>
<summary>Đáp án gợi ý</summary>

1. Làm nhiều lần cho kết quả như làm một lần. Bấm nút gọi thang máy.
2. Có, không, có, không.
3. Id trước rồi chết: việc bị bỏ qua, mất. Kết quả trước rồi chết: làm lại, trùng.
4. Có, nếu không nó bị giao lại mãi.
5. Hai consumer có thể cùng thấy "chưa có" rồi cùng làm; khóa chính chỉ cho một bên thắng.
6. 160.
7. Giống nhau giữa các lần gửi lại; khác nhau giữa các yêu cầu thật.
8. Ly thứ hai bị coi là trùng và bỏ qua. Dùng id của đơn.
9. Tin `paid` cũ được giao lại muộn. So `version` và bỏ tin cũ.
10. Không. Gửi kèm idempotency key cho API nếu họ hỗ trợ, và lưu key đó trước khi gọi.

</details>
