# Quiz: Mini-project chatbot

Trả lời mà không mở lại bài.

1. Vì sao không thể chỉ cộng chi phí sau khi trả lời để giữ trần?
2. "Trường hợp xấu nhất" của một lượt gồm những gì?
3. Vì sao `history` chỉ được cập nhật sau khi stream xong?
4. `keep_turns=5` thì tối đa bao nhiêu tin nhắn trong `history`?
5. API trả 529 giữa phiên chat. CLI trong bài làm gì?
6. Ca kiểm tra "shop có bán xe máy không" đo điều gì?
7. Chấm bằng "có chứa chữ" sai theo hai kiểu nào?
8. Tổng điểm đạt 90% nhưng một ca bịa số điện thoại vẫn trượt. Có phát hành không?

<details><summary>Đáp án gợi ý</summary>

1. Lúc biết chi phí thì tiền đã tiêu.
2. Token vào đếm được, cộng `max_tokens` token ra.
3. Để lỗi giữa chừng không để lại câu hỏi mồ côi hay câu trả lời dở.
4. 10.
5. SDK thử lại; vẫn lỗi thì báo người dùng và cho hỏi tiếp, lịch sử không đổi.
6. Mô hình có bịa khi không có thông tin không.
7. Câu đúng diễn đạt khác bị trượt; câu sai có chứa chữ đó lại đạt.
8. Không, nếu đó là ca quan trọng: điểm trung bình không bù cho lỗi nặng.

</details>
