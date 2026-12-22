# Quiz: Dead letter queue

1. Tin độc là gì? Nó gây hại thế nào ở hàng giữ thứ tự và hàng thường?
2. Nên lưu những gì kèm theo tin trong DLQ?
3. Gửi sang DLQ và ack: bước nào trước? Vì sao?
4. Redrive là gì? Điều kiện trước khi làm?
5. Phân loại, thử lại hay DLQ: (a) JSON hỏng; (b) mất kết nối cơ sở dữ liệu; (c) quá giờ lần thứ 5/5.
6. **Đoán kết quả.** 100 tin, 3 tin lỗi vĩnh viễn, 2 tin lỗi tạm thời và thành công ở lần thử 2. DLQ có mấy tin?
7. **Tìm lỗi.** DLQ chỉ chứa thông báo lỗi, không có nội dung. Hậu quả?
8. **Tìm lỗi.** Một buổi sáng DLQ có 50 nghìn tin, đều là "connection refused". Consumer sai ở đâu?
9. Vì sao consumer phải idempotent khi redrive?
10. Chỉ số nào nên đặt cảnh báo? Ngưỡng bao nhiêu?

<details>
<summary>Đáp án gợi ý</summary>

1. Tin làm consumer hỏng mỗi lần. Hàng giữ thứ tự: chặn mọi tin sau. Hàng thường: tốn công xử lý và làm nhiễu nhật ký.
2. Nội dung gốc, lý do, số lần thử, thời điểm, hàng gốc.
3. Gửi trước. Chết ở giữa thì trùng, còn hơn mất.
4. Đưa tin từ DLQ về hàng chính; phải sửa nguyên nhân trước.
5. (a) DLQ; (b) thử lại; (c) DLQ, đã hết lượt.
6. 3.
7. Không xử lý lại được, dữ liệu coi như mất.
8. Coi lỗi tạm thời là vĩnh viễn; phải thử lại với backoff.
9. Tin có thể đã làm được một phần trước khi hỏng.
10. Số tin trong DLQ, và tuổi của tin cũ nhất. Lớn hơn 0 là cần xem.

</details>
