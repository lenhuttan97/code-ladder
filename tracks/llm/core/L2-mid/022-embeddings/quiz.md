# Quiz: Embedding

Trả lời mà không mở lại bài.

1. Embedding là gì? Vì sao một số riêng lẻ trong vector không đọc được?
2. Viết công thức cosine similarity. Chia cho độ dài để làm gì?
3. Hai vector `[1, 2]` và `[3, 6]` có cosine bằng bao nhiêu?
4. Bạn đổi sang mô hình embedding mới cùng số chiều, chỉ embedding lại câu hỏi. Chuyện gì xảy ra?
5. Đồng nghiệp đề xuất "điểm trên 0.8 thì coi là tìm thấy". Bạn kiểm tra đề xuất đó thế nào?
6. Vị trí của tài liệu đúng qua bốn câu hỏi là 1, 2, 4, 1. Tính top-1 và MRR.
7. Kết quả tìm kiếm kém hẳn sau khi chuyển sang model có tiền tố, mà code không báo lỗi. Bạn xem lại chỗ nào?
8. Một mô hình đứng đầu trên bộ câu tiếng Anh. Đã đủ để chọn cho ứng dụng tiếng Việt chưa? Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Vector số do mô hình tạo ra, gần nghĩa thì gần nhau. Ý nghĩa nằm ở vị trí tương đối, không ở từng chiều.
2. `a·b / (|a||b|)`. Để độ dài không ảnh hưởng, chỉ so hướng.
3. 1, vì cùng hướng. Sai hay gặp: trả lời 3.
4. Không có lỗi, điểm vô nghĩa. Phải embedding lại toàn bộ tài liệu.
5. Đo khoảng điểm của cặp đúng và cặp sai trên dữ liệu có nhãn. Nếu chồng nhau thì ngưỡng không tách được.
6. Top-1 = 2/4. MRR = (1 + 0.5 + 0.25 + 1) / 4 = 0.6875.
7. Tiền tố câu hỏi và tài liệu theo thẻ mô hình; kiểm tra cả hai phía.
8. Chưa. Đo trên câu tiếng Việt của chính mình.

</details>
