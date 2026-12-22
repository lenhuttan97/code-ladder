# Quiz: Ack và giao lại

1. Ack nói với broker điều gì? Trước khi có ack, tin ở trạng thái nào?
2. So ack trước và ack sau khi consumer chết giữa chừng.
3. Kể hai sự kiện khiến tin được giao lại.
4. Vì sao giao lại có thể làm đổi thứ tự xử lý?
5. Hạn chờ ack quá ngắn và quá dài gây ra vấn đề gì?
6. **Đoán kết quả.** Hạn 30 giây. Nhận tin ở giây 0, chết ở giây 5, consumer mới hỏi ở giây 20 và giây 40. Mỗi lần nhận được gì?
7. Consumer làm xong, chết ngay trước khi ack. Chuyện gì xảy ra với việc đó?
8. **Tìm lỗi.** Consumer có nhánh `if order.cancelled: return` ở đầu, ack ở cuối. Hậu quả?
9. **Tìm lỗi.** Tin lỗi quay lại hàng đợi ngay lập tức và máy chủ chạy 100% CPU. Giải thích.
10. `autoAck = true` hợp với loại tin nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Đã làm xong, xóa được. Đang xử lý (in flight), broker vẫn giữ.
2. Trước: tin mất. Sau: tin được giao lại.
3. Consumer mất kết nối; quá hạn chờ ack.
4. Tin sau được làm trong lúc tin trước đang chờ hết hạn.
5. Ngắn: hai nơi cùng làm một việc. Dài: consumer chết mà tin nằm chờ lâu.
6. Giây 20: không có gì. Giây 40: nhận lại tin đó, lần giao 2.
7. Được giao lại và làm lần thứ hai.
8. Đơn đã hủy không được ack, bị giao lại mãi. Ack cả ở nhánh đó.
9. Tin luôn lỗi, trả lại ngay rồi nhận lại ngay, quay vòng không nghỉ. Cần giới hạn và chờ giữa các lần.
10. Loại mất được: số đo, thống kê gần đúng.

</details>
