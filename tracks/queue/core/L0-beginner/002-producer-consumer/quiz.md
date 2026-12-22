# Quiz: Producer và consumer

1. Producer và consumer cần thống nhất với nhau những gì? Không cần biết gì về nhau?
2. Vì sao producer gửi được khi consumer đang tắt?
3. `receive` làm hai việc trong một câu lệnh. Tách ra thành hai câu thì chuyện gì có thể xảy ra?
4. `ORDER BY id` trong `receive` để làm gì?
5. **Đoán kết quả.** Hàng có `a`, `b`, `c`. Consumer X lấy hai lần, rồi consumer Y lấy hai lần. Y nhận được gì?
6. **Tìm lỗi.** Consumer của bạn chạy, không báo lỗi, nhưng không bao giờ nhận được tin nào, dù producer nói đã gửi. Kiểm tra điều gì trước?
7. **Tìm lỗi.**
   ```python
   order = receive(db, "kitchen")
   print("pha " + order)
   ```
   Khi nào đoạn này hỏng? Sửa thế nào?
8. Khách phàn nàn nhận cùng một lá thư mỗi phút. Theo bài học, consumer có thể sai ở đâu?
9. Một consumer làm không kịp. Bạn làm gì, và có phải sửa producer không?
10. Consumer lấy tin rồi bị tắt đột ngột trước khi làm xong. Với `simple_queue.py`, tin đó đi đâu?

<details>
<summary>Đáp án gợi ý</summary>

1. Cần thống nhất tên hàng đợi và cách ghi nội dung tin. Không cần biết bên kia là ai, viết bằng gì, có đang chạy không.
2. Tin được lưu trong hàng đợi (ở đây là file `queue.db`), không gửi thẳng tới consumer.
3. Hai consumer có thể cùng đọc một tin trước khi nó bị xóa, và việc bị làm hai lần.
4. Lấy tin vào trước ra trước.
5. `c` rồi `None`.
6. Tên hàng đợi ở hai bên có giống hệt nhau không; rồi hai bên có mở cùng một file `queue.db` không.
7. Khi hàng trống: `order` là `None`, cộng chuỗi với `None` gây `TypeError`. Kiểm tra `if order is None` trước.
8. Đọc tin mà không xóa.
9. Bật thêm consumer trên cùng hàng đợi. Producer không phải sửa. Sai thường gặp: tưởng phải tạo hàng riêng cho từng consumer.
10. Mất hẳn, vì nó đã bị xóa lúc lấy ra.

</details>
