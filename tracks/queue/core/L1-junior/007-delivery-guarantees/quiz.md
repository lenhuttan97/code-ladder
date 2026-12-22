# Quiz: Bảo đảm giao nhận

1. Bên gửi không nhận được xác nhận. Hai chuyện nào có thể đã xảy ra? Vì sao không phân biệt được?
2. Phát biểu ba mức bảo đảm, mỗi mức một câu.
3. At-least-once có thể gây ra hậu quả gì với tin "trừ 100 nghìn"?
4. "Đúng một lần" được làm bằng hai phần nào?
5. Vì sao phải bỏ trùng theo id chứ không theo nội dung?
6. **Đoán kết quả.** Gửi `A, B` ít nhất một lần; xác nhận của lần truyền thứ 1 bị mất, tin của lần truyền thứ 3 bị mất. Bên nhận thấy gì?
7. Chọn mức: (a) đếm lượt thích hiển thị gần đúng; (b) lệnh giao hàng.
8. **Tìm lỗi.** Mỗi lần gửi lại, code tạo một id mới. Hỏng ở đâu?
9. **Tìm lỗi.** Bên nhận gửi xác nhận ngay khi nhận, rồi mới lưu xuống ổ đĩa. Mức bảo đảm thật là gì?
10. Kafka hỗ trợ exactly-once. Consumer của bạn gửi email. Khách có thể nhận hai email không?

<details>
<summary>Đáp án gợi ý</summary>

1. Tin chưa tới, hoặc đã tới mà xác nhận bị mất. Cả hai đều chỉ thể hiện bằng sự im lặng.
2. Không gửi lại, có thể mất; gửi lại tới khi chắc, có thể trùng; kết quả chỉ xảy ra một lần.
3. Trừ hai lần.
4. Giao ít nhất một lần và bên nhận bỏ bản trùng.
5. Hai tin khác nhau có thể có nội dung giống hệt.
6. `A` (mất xác nhận), `A` (lần 2), lần 3 mất, `B` (lần 4): `A, A, B`.
7. (a) at-most-once; (b) at-least-once.
8. Bên nhận thấy hai id khác nhau nên coi là hai tin, không bỏ trùng được.
9. At-most-once: mất điện giữa hai bước thì tin mất, mà bên gửi tưởng xong.
10. Có. Gửi email nằm ngoài phạm vi bảo đảm của Kafka.

</details>
