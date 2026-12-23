# Quiz: Vòng lặp agent

Trả lời mà không mở lại bài.

1. Workflow khác agent ở điểm nào?
2. Viết giả mã vòng lặp agent, gồm điều kiện dừng.
3. Vì sao `max_steps` là bắt buộc dù đã có phát hiện lặp?
4. Mô hình trả `stop_reason = "max_tokens"`. Agent nên làm gì?
5. Vì sao token đầu vào tăng sau mỗi bước?
6. Công cụ báo "Không có đơn Z9". Gửi cho mô hình thế nào?
7. Việc: dịch một đoạn rồi kiểm tra chính tả. Agent hay workflow? Vì sao?
8. Agent trả `status = "max_steps"`. Bạn hiển thị gì cho người dùng?

<details><summary>Đáp án gợi ý</summary>

1. Ai chọn bước kế tiếp: code hay mô hình.
2. Lặp tối đa N lần: gọi; nếu không xin công cụ thì dừng; chạy công cụ, thêm kết quả.
3. Mô hình có thể lan man với tham số khác nhau mỗi lần.
4. Coi là chưa xong: báo lỗi, tăng `max_tokens` hoặc thử lại; không hiển thị như đáp án.
5. Toàn bộ lịch sử và kết quả công cụ được gửi lại.
6. `tool_result` với `is_error: true`.
7. Workflow: hai bước cố định, biết trước.
8. Nói là chưa hoàn thành và đã làm được gì; không bịa kết quả.

</details>
