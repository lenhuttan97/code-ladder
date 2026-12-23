# Quiz: vòng lặp huấn luyện

Trả lời mà không mở lại bài.

1. Mô hình chưa huấn luyện, từ vựng 100 ký tự. Loss khoảng bao nhiêu?
2. Kể các việc trong một bước huấn luyện, đúng thứ tự.
3. `w = 2`, gradient 4, learning rate 0.1, dùng SGD. `w` mới?
4. Tìm lỗi: `loss = F.cross_entropy(logits.softmax(-1), target)`.
5. Vòng lặp chạy không báo lỗi nhưng loss nhảy loạn, và bạn không thấy dòng `zero_grad`. Vì sao đó là nguyên nhân?
6. `eval()` và `no_grad()` làm hai việc khác nhau nào?
7. Train loss 0.1, validation loss 4.5. Chuyện gì xảy ra, bạn làm gì?
8. Nạp checkpoint chỉ có trọng số rồi huấn luyện tiếp. Vì sao kết quả khác với chạy liền?

<details><summary>Đáp án gợi ý</summary>

1. `ln(100) ≈ 4.6`.
2. `zero_grad`, forward, tính loss, `backward`, `step`.
3. `2 - 0.1 × 4 = 1.6`. Sai thường gặp: cộng thành 2.4.
4. `cross_entropy` đã tự làm `softmax`; phải đưa logit.
5. Gradient cộng dồn qua các bước, nên bước đi ngày càng lệch.
6. `eval()` đổi cách chạy của lớp như Dropout; `no_grad()` không ghi đồ thị để tính gradient.
7. Overfitting. Thêm dữ liệu, giảm mô hình, dừng sớm ở điểm validation thấp nhất.
8. AdamW mất trạng thái tích lũy, và các batch được chọn khác đi.

</details>
