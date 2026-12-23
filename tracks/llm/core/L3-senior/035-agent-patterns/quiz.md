# Quiz: Mẫu thiết kế agent

Trả lời mà không mở lại bài.

1. Workflow và agent khác nhau ở chỗ nào?
2. Khi nào routing đáng dùng hơn một prompt dài?
3. Cổng trong chaining để làm gì?
4. Hai biến thể của chạy song song?
5. Orchestrator khác chia phần song song ở đâu?
6. Vì sao số phiếu nên lẻ?
7. Một việc đúng 95% bằng một lượt gọi. Có nên thêm evaluator-optimizer?
8. Nêu một giới hạn mà code, không phải mô hình, phải giữ.

<details><summary>Đáp án gợi ý</summary>

1. Workflow: code định đường đi. Agent: mô hình chọn bước.
2. Khi các loại đầu vào cần chỉ dẫn khác nhau, và tối ưu loại này không làm hỏng loại kia.
3. Chặn kết quả hỏng trước khi tốn bước sau.
4. Chia phần và bỏ phiếu.
5. Các việc con do mô hình quyết lúc chạy, không cố định trong code.
6. Để không hòa.
7. Chỉ khi 5% còn lại đáng tiền và đo được là vòng sửa làm tốt hơn.
8. Số worker, số vòng, số bước, chi phí.

</details>
