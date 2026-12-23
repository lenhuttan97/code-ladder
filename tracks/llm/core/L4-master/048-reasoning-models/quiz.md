# Quiz: mô hình suy luận

Trả lời mà không mở lại bài.

1. Vì sao viết bước trung gian giúp mô hình giải bài nhiều bước?
2. Trong học tăng cường kiểu này, cái gì được chấm?
3. Nhóm điểm `[0, 0, 0, 0]`. Mô hình học được gì từ nhóm này?
4. Phạt mỗi token 0.2, nghĩ tốn 7 token và luôn đúng, viết `.` tốn 1 token và luôn sai. Cái nào có phần thưởng cao hơn?
5. Bộ chấm toán chỉ kiểm "đáp án đúng có xuất hiện trong câu trả lời". Rủi ro gì?
6. Ở ví dụ, mô hình nền đúng 0.1 nhưng ép viết các bước thì đúng 1.0. Điều đó nói gì?
7. Đoạn suy nghĩ ảnh hưởng gì tới hóa đơn và thời gian chờ?
8. Khi nào không nên tăng mức suy luận?

<details><summary>Đáp án gợi ý</summary>

1. Mỗi token mới được đọc kết quả trung gian đã viết, nên mỗi lượt chỉ phải làm một bước nhỏ.
2. Đáp án cuối (và định dạng), không phải từng bước.
3. Không gì: mọi advantage bằng 0.
4. Viết `.`: `-0.2` so với `1 - 1.4 = -0.4`. Sai thường gặp: nghĩ câu đúng luôn thắng.
5. Mô hình học liệt kê nhiều số để qua bộ chấm.
6. Khả năng đã có trong mô hình nền, chỉ là nó không chọn cách đó.
7. Token nghĩ là token đầu ra: tốn tiền và tốn thời gian sinh.
8. Việc tra cứu, phân loại đơn giản, hoặc cần phản hồi nhanh.

</details>
