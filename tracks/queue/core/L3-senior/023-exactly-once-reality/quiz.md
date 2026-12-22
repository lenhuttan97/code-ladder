# Quiz: Exactly-once

Trả lời mà không mở lại bài.

1. Người gửi hết giờ chờ trả lời. Kể hai khả năng đã xảy ra. Người gửi có phân biệt được không?
2. Người nhận ack rồi chết trước khi xử lý. Hậu quả? Đảo lại thì sao?
3. Vì sao mã tin nhắn và kết quả phải ghi trong cùng một giao dịch?
4. Ack nên gửi trước hay sau `COMMIT`? Chết giữa hai việc đó thì sao?
5. Mã tin nhắn lưu ở Redis, số dư lưu ở PostgreSQL. Tìm khe hở.
6. Kafka bật exactly-once, consumer gửi email. Khách có thể nhận hai email không?
7. Khóa idempotency khi gọi cổng thanh toán: tạo lúc nào, dùng lại lúc nào?
8. Khi nào được xóa các mã cũ trong bảng `processed_messages`?

<details><summary>Đáp án gợi ý</summary>

1. Yêu cầu bị mất, hoặc đã xử lý mà câu trả lời bị mất. Không phân biệt được.
2. Mất tin nhắn. Đảo lại thì xử lý hai lần.
3. Nếu tách ra, chết ở giữa sẽ gây mất hoặc trùng.
4. Sau. Tin nhắn được giao lại và bị nhận ra là trùng.
5. Ghi được một nơi rồi chết trước khi ghi nơi kia.
6. Có. Email nằm ngoài phạm vi giao dịch của Kafka.
7. Tạo và lưu trước lần gọi đầu; dùng lại cho mọi lần thử lại của cùng yêu cầu.
8. Khi broker chắc chắn không còn giao lại tin nhắn đó.

</details>
