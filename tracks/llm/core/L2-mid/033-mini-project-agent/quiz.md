# Quiz: Mini-project agent

Trả lời mà không mở lại bài.

1. Kể bốn rào chắn của agent và điều mỗi cái chặn.
2. Vì sao kiểm ngân sách phải dùng `max_tokens` của lượt sắp gọi?
3. Mô hình gửi `{"member": "member_b"}` cho `list_loans`. Chuyện gì xảy ra trong agent này?
4. Người dùng không duyệt `renew_loan`. Mô hình nhận được gì?
5. Vì sao eval dùng server MCP mới cho mỗi việc?
6. Agent trả lời đúng con số mà không gọi công cụ nào. Chấm thế nào, vì sao?
7. Client MCP báo "Connection closed" ngay khi khởi động. Bạn xem ở đâu trước?
8. Test với server giả đều xanh. Còn điều gì chưa biết?

<details><summary>Đáp án gợi ý</summary>

1. `max_steps` (chạy mãi), `budget` (quá tiền), `approve` (ghi ngoài ý), `member` do host điền (đọc dữ liệu người khác).
2. Để chặn trước trường hợp xấu nhất; chỉ nhìn số đã tiêu thì lượt cuối vẫn vượt.
3. Bị ghi đè bằng thành viên của phiên.
4. `tool_result` có `is_error` với lý do từ chối.
5. Để việc trước (đã gia hạn) không đổi kết quả việc sau.
6. `missing_tool`: con số có thể là đoán; đường đi sai.
7. stderr của tiến trình server.
8. Mô hình thật có chọn đúng công cụ và đọc đúng kết quả không.

</details>
