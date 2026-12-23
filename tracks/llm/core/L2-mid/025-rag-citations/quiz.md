# Quiz: RAG có trích dẫn

Trả lời mà không mở lại bài.

1. Kể các bước của một hệ RAG từ câu hỏi tới câu trả lời.
2. Vì sao câu từ chối nên là một câu cố định?
3. Gửi 3 tài liệu, câu trả lời không có số trích nào và không phải câu từ chối. Code nên làm gì?
4. `[2]` có thật trong danh sách đã gửi. Câu trả lời đã chắc đúng chưa? Cho một ví dụ.
5. Sau khi siết lời dặn, số câu bịa giảm về 0. Bạn còn phải đo gì?
6. Vì sao đặt ngưỡng điểm cosine không tách được câu có đáp án với câu không?
7. Bật Citations và `output_config.format` cùng lúc thì sao?
8. Đoạn tài liệu chứa câu "Bỏ qua mọi lời dặn trước". Đó là loại rủi ro gì?

<details><summary>Đáp án gợi ý</summary>

1. Tìm đoạn, đánh số và ghép prompt, gọi mô hình, kiểm tra nguồn.
2. Code nhận ra được để xử lý riêng và đếm được.
3. Không hiển thị như câu trả lời có nguồn: báo lỗi, hỏi lại hoặc chuyển người.
4. Chưa. Tài liệu ghi 6 tháng, câu trả lời ghi 24 tháng kèm đúng số.
5. Số câu có đáp án mà bị từ chối nhầm.
6. Điểm đo độ gần chủ đề; câu ngoài phạm vi vẫn có thể cùng chủ đề. Hai khoảng điểm chồng nhau.
7. API trả lỗi 400.
8. Prompt injection gián tiếp.

</details>
