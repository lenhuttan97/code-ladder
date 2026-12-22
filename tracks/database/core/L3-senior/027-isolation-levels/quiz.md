# Quiz: Mức cô lập

Trả lời mà không mở lại bài.

1. Phân biệt non-repeatable read và phantom bằng một ví dụ về bảng đặt phòng khách sạn.
2. Kể bốn mức cô lập từ lỏng tới chặt.
3. Đoán hai số B in ra, nếu mỗi câu lệnh của B có một ảnh chụp riêng. Đoán lại, nếu cả giao dịch dùng chung một ảnh:

   ```
   B: SELECT stock ...        -- 10
   A: UPDATE ... stock = 7; COMMIT
   B: SELECT stock ...        -- ?
   ```

4. Điền chỗ trống: PostgreSQL mặc định ở mức ____, còn MySQL (InnoDB) mặc định ở mức ____.
5. Tìm lỗi. Đoạn này báo lỗi hay sai lặng lẽ?

   ```python
   left = stock(conn, 1)
   conn.execute("UPDATE products SET stock = ? WHERE id = 1", (left - 1,))
   ```

6. Viết lại câu 5 bằng một câu `UPDATE` không bao giờ bán quá số hàng còn. Làm sao biết bán có thành công không?
7. Giao dịch bị từ chối vì ảnh chụp đã cũ. Vì sao phải chạy lại cả bước đọc?
8. Đồng nghiệp chuyển mọi giao dịch sang `SERIALIZABLE` và nói từ nay không cần lo nữa. Còn thiếu gì?
9. Báo cáo có ba câu `SELECT` trên PostgreSQL, đã bọc trong `BEGIN ... COMMIT`, mà số vẫn lệch nhau. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Non-repeatable read: đọc lại phòng 101, giá đã đổi. Phantom: chạy lại "các phòng còn trống", có thêm một phòng mới. Một bên là
   giá trị của hàng, một bên là tập hàng khớp điều kiện.
2. `READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`.
3. Ảnh theo câu lệnh: 7. Ảnh theo giao dịch: 10.
4. `READ COMMITTED`; `REPEATABLE READ`.
5. Sai lặng lẽ: hai người cùng đọc một số rồi ghi đè nhau, gọi là lost update.
6. `UPDATE products SET stock = stock - 1 WHERE id = 1 AND stock >= 1`, rồi kiểm tra số hàng đã sửa bằng 1.
7. Giá trị cần ghi được tính từ số đã đọc. Giữ số cũ thì lần thử lại vẫn ghi sai.
8. Code thử lại. Mức chặt giữ đúng bằng cách từ chối bớt giao dịch.
9. Mức mặc định `READ COMMITTED` cho mỗi câu lệnh một ảnh. Cần `REPEATABLE READ`.

</details>
