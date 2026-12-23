# Quiz: huấn luyện mô hình nhỏ

Trả lời mà không mở lại bài.

1. Từ vựng 50 từ. Loss của mô hình chưa huấn luyện quanh bao nhiêu?
2. Vì sao mô hình hoàn hảo vẫn có loss lớn hơn 0 ở bài này?
3. Train 0.6, validation 2.6, đáy của ngôn ngữ 1.0. Bạn kết luận gì từ riêng con số train?
4. Loss đi từ 4.1 lên hơn 100. Nguyên nhân thường gặp nhất trong bài là gì?
5. Temperature 0.2 và 3.0 khác nhau thế nào ở câu viết ra?
6. Một mô hình viết 100% câu đúng. Bạn cần hỏi thêm gì?
7. Mô hình có 21 vị trí, bạn đưa 30 token. Chuyện gì xảy ra và sửa thế nào?
8. Vì sao phải chia train và validation theo câu?

<details><summary>Đáp án gợi ý</summary>

1. `ln(50) ≈ 3.9`.
2. Câu tiếp theo được chọn ngẫu nhiên, không ai đoán trước được.
3. Thấp hơn đáy nghĩa là nó thuộc lòng một tập nhỏ hơn cả ngôn ngữ. Sai thường gặp: coi train thấp là tốt.
4. Learning rate quá lớn.
5. 0.2 đúng nhưng lặp; 3.0 đa dạng nhưng sai nhiều.
6. Có bao nhiêu câu khác nhau, và bao nhiêu câu không có trong dữ liệu train.
7. `IndexError`; chỉ giữ 21 token cuối.
8. Để không câu nào xuất hiện ở cả hai bên.

</details>
