# Quiz: Gọi công cụ

Trả lời mà không mở lại bài.

1. Ai thực sự chạy hàm, mô hình hay chương trình của bạn?
2. Ba trường cần có của một công cụ là gì?
3. `tool_result` nối với lời xin bằng trường nào?
4. Mô hình xin hai công cụ. Gửi kết quả thế nào?
5. Công cụ ném lỗi mạng. Bạn gửi gì cho mô hình?
6. `get_invoice(customer_id, invoice_id)`: tham số nào không nên để mô hình điền? Vì sao?
7. `strict: true` bảo đảm điều gì, không bảo đảm điều gì?
8. Câu trả lời ghi "đã gửi email" mà không có khối `tool_use`. Kết luận gì?

<details><summary>Đáp án gợi ý</summary>

1. Chương trình của bạn. Sai hay gặp: nghĩ mô hình tự chạy.
2. `name`, `description`, `input_schema`.
3. `tool_use_id` bằng `id` của khối `tool_use`.
4. Cả hai trong một message `user`, đứng trước mọi khối chữ.
5. `tool_result` với `is_error: true` và thông báo ngắn, không lộ chi tiết nội bộ; giới hạn số lần thử lại.
6. `customer_id`: lấy từ phiên đăng nhập, nếu không người dùng đọc được hóa đơn người khác.
7. Tham số đúng kiểu theo schema; không bảo đảm quyền, giá trị hợp lý hay đúng ý.
8. Không có gì được gửi.

</details>
