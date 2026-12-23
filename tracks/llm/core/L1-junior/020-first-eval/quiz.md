# Quiz: Bộ đánh giá đầu tiên

Trả lời mà không mở lại bài.

1. Ba thành phần của một eval là gì?
2. Vì sao chấm bằng code được ưu tiên khi đáp án là một nhãn?
3. Prompt B trả `<label>return</label>` khi đáp án là `return`. Chấm đúng hay sai? Vì sao?
4. Tổng điểm bằng nhau giữa hai prompt có nghĩa là chúng giống nhau không?
5. Vì sao phải xem ca bị làm hỏng, không chỉ tổng?
6. Bạn sửa prompt cho tới khi đạt 20/20 trên bộ ca. Điểm đó đáng tin tới đâu?
7. Đặt `temperature` 0 và `seed` để làm gì?
8. Nêu hai loại ca "biên" nên có trong bộ kiểm tra.

<details><summary>Đáp án gợi ý</summary>

1. Ca kiểm tra, bộ chấm, cách so sánh.
2. Nhanh, rẻ, chấm lại ra cùng kết quả.
3. Sai: code phía sau cần đúng chuỗi `return`.
4. Không. Chúng có thể sai ở các ca khác nhau.
5. Tổng có thể tăng trong khi một việc đang chạy tốt bị hỏng.
6. Ít hơn: prompt đã được chỉnh theo chính các ca đó; cần ca chưa từng xem.
7. Để giảm khác biệt giữa các lần chạy, cho dễ so.
8. Câu có hai ý, câu cố lừa, câu ngoài phạm vi, câu rỗng hoặc rất dài.

</details>
