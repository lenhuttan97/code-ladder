# Quiz: Đầu ra có cấu trúc

Trả lời mà không mở lại bài.

1. `output_format=Ticket` trong `parse` làm những việc gì?
2. Vì sao phải xem `stop_reason` trước `parsed_output`?
3. `Field(le=5)` được API ép không? Ai kiểm tra?
4. Vì sao khai `order_id: str | None` thay vì `str`?
5. JSON hợp lệ nhưng mã đơn không có trong tin nhắn. Bạn làm gì?
6. Vòng sửa lỗi cần gì để không chạy mãi?
7. Kể một tính năng JSON Schema không được hỗ trợ.
8. Câu trả lời bị cắt giữa chừng: nguyên nhân hay gặp và cách sửa?

<details><summary>Đáp án gợi ý</summary>

1. Đổi lớp thành schema, gửi trong `output_config.format`, kiểm tra và trả đối tượng.
2. Bị cắt hoặc từ chối thì nội dung có thể không đúng schema.
3. Không. SDK và Pydantic kiểm tra ở phía client.
4. Để mô hình không phải bịa khi tin nhắn không có mã.
5. Coi là không đáng tin: bỏ, hỏi lại khách, hoặc chuyển người.
6. Số lần tối đa và một lối ra khi thất bại.
7. `oneOf`, `not`, schema đệ quy, `minimum`, `maximum`.
8. `max_tokens` thấp; tăng trần.

</details>
