# Quiz: RLHF và DPO

Trả lời mà không mở lại bài.

1. Một mẫu preference gồm những gì?
2. Kể hai giai đoạn của RLHF.
3. DPO bỏ được những gì so với RLHF?
4. Viết phần thưởng ngầm của DPO và loss của một cặp.
5. Vì sao loss bắt đầu ở 0.693?
6. Loss DPO giữ nguyên ở 0.693 suốt 100 bước. Bạn nghi lỗi gì?
7. Người chấm thường chọn câu dài hơn. Mô hình sau DPO sẽ thế nào? Bạn sửa ở đâu?
8. Sau DPO, tỷ lệ lễ phép đạt 100% nhưng tỷ lệ đúng giảm. Nêu một cách khắc phục.

<details><summary>Đáp án gợi ý</summary>

1. Câu hỏi, câu được chọn, câu bị loại.
2. Huấn luyện reward model từ các so sánh; tối ưu mô hình theo reward đó, có phạt KL.
3. Reward model riêng và việc sinh câu trong lúc huấn luyện.
4. `r = β(log π(y|x) - log π_ref(y|x))`; `-log σ(r_chọn - r_loại)`.
5. Mô hình bằng bản gốc nên hai `r` bằng 0; `-log 0.5 = ln 2`.
6. Reference không phải bản sao đóng băng mà là chính mô hình.
7. Trả lời dài hơn dù không tốt hơn. Sửa dữ liệu và hướng dẫn chấm, thêm cặp mà câu ngắn đúng thắng, đo riêng độ đúng. Sai thường gặp: chỉ chỉnh `β`.
8. Thêm cặp chất lượng, hoặc dừng sớm hơn.

</details>
