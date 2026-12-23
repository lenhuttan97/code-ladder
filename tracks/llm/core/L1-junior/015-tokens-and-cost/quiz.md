# Quiz: Token và chi phí

Trả lời mà không mở lại bài.

1. Vì sao không dùng tokenizer của mô hình khác để đếm token cho Claude?
2. `count_tokens` và `response.usage` khác nhau thế nào về độ tin cậy?
3. 3.000 token vào, 1.000 token ra, giá 2 và 10 USD mỗi triệu. Một lượt bao nhiêu tiền?
4. Vì sao lượt trò chuyện thứ 20 đắt hơn lượt đầu dù câu hỏi ngắn?
5. Cắt lịch sử bằng `history[-3:]` có thể mất gì?
6. Vì sao `trim` bỏ từng cặp thay vì từng tin?
7. Ngoài câu hỏi, còn gì phải nằm trong cửa sổ ngữ cảnh?
8. Trên mẫu trong bài, tiếng Việt tốn hơn tiếng Anh khoảng mấy lần? Con số này đúng cho Claude không?

<details><summary>Đáp án gợi ý</summary>

1. Mỗi mô hình cắt khác nhau, con số sẽ sai.
2. `count_tokens` là ước lượng trước khi gửi; `usage` là số thực dùng để tính tiền.
3. (3000 × 2 + 1000 × 10) / 1.000.000 = 0,016 USD. Hay quên phần đầu ra.
4. Cả lịch sử được gửi lại mỗi lượt.
5. Thông tin ở đầu hội thoại, ví dụ dị ứng hay yêu cầu định dạng.
6. Để danh sách vẫn mở đầu bằng `user` và giữ đúng cặp hỏi đáp.
7. `system`, lịch sử, định nghĩa công cụ, và phần mô hình sắp viết.
8. Khoảng 1,5 lần với hai tokenizer đã đo; chưa đo cho Claude.

</details>
