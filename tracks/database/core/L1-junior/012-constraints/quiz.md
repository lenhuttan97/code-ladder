# Quiz: Ràng buộc

1. Ứng dụng đã kiểm tra dữ liệu rồi, vì sao vẫn cần ràng buộc trong bảng?
2. Chọn ràng buộc: (a) mã giảm giá không trùng; (b) tuổi từ 0 trở lên; (c) đơn phải thuộc một
   khách có thật; (d) tên không được trống.
3. `UNIQUE` và `PRIMARY KEY` khác nhau ở những điểm nào?
4. `PRIMARY KEY (student_id, course_id)` cho phép cùng một học viên xuất hiện hai lần không?
5. Khóa ngoại chặn hai thao tác nào?
6. Bạn khai báo `REFERENCES` trong SQLite mà vẫn thêm được đơn cho khách không tồn tại. Vì
   sao?
7. Chọn hành vi `ON DELETE` và nêu lý do: (a) bình luận khi xóa bài viết; (b) hóa đơn khi xóa
   khách; (c) công việc khi xóa người được giao.
8. **Đoán kết quả.** Câu nào bị từ chối?
   ```sql
   CREATE TABLE t (code TEXT UNIQUE, n INTEGER CHECK (n > 0));
   INSERT INTO t VALUES ('a', 1);
   INSERT INTO t VALUES (NULL, NULL);
   INSERT INTO t VALUES (NULL, 5);
   INSERT INTO t VALUES ('a', 2);
   ```
9. Vì sao `SELECT` xem email có chưa rồi mới `INSERT` vẫn không đủ để chống trùng?

<details>
<summary>Đáp án gợi ý</summary>

1. Còn những đường ghi khác: SQL gõ tay, chương trình khác, lỗi trong chính ứng dụng.
2. (a) `UNIQUE`; (b) `CHECK (age >= 0)`; (c) khóa ngoại kèm `NOT NULL`; (d) `NOT NULL`.
3. Mỗi bảng một khóa chính, nhưng nhiều `UNIQUE` được. Khóa chính là thứ bảng khác trỏ tới;
   `UNIQUE` cho phép nhiều `NULL`.
4. Có, miễn là khác khóa học. Chỉ cặp hai cột không được lặp.
5. Thêm (hay sửa) dòng con trỏ tới cha không có; xóa cha đang có con.
6. Chưa chạy `PRAGMA foreign_keys = ON` trên kết nối đó.
7. (a) `CASCADE`: bình luận vô nghĩa khi thiếu bài. (b) Từ chối xóa: hóa đơn phải giữ. (c)
   `SET NULL`: việc vẫn còn, chờ giao người khác.
8. Chỉ câu cuối, vì `'a'` đã có. Hai dòng `NULL` đều qua. Đáp án sai thường gặp: câu thứ hai
   bị `CHECK` chặn.
9. Hai người có thể cùng kiểm tra trước khi ai kịp ghi. Chỉ `UNIQUE` chặn chắc chắn.

</details>
