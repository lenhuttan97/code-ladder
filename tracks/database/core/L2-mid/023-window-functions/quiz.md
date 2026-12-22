# Quiz: Window function

Trả lời mà không mở lại bài.

1. Bảng có 100 hàng thuộc 4 nhóm. `GROUP BY` theo nhóm trả về mấy hàng? `SUM(x) OVER (PARTITION BY
   nhóm)` trả về mấy hàng?
2. Điểm của năm người là 90, 80, 80, 70, 60. Viết dãy số mà `ROW_NUMBER`, `RANK` và `DENSE_RANK`
   trả về, xếp từ cao xuống thấp.
3. `ORDER BY` trong `OVER` khác `ORDER BY` ở cuối câu thế nào?
4. Vì sao không viết được `WHERE RANK() OVER (...) <= 3`? Viết lại cho đúng ở dạng khung.
5. Điền chỗ trống để có tổng lũy kế riêng cho từng khách:

   ```sql
   SUM(total) OVER (____ customer_id ____ created_on, id)
   ```

6. Bảng lương có hai người cùng mức cao nhất. Báo cáo "người lương cao nhất mỗi phòng" dùng
   `ROW_NUMBER` chỉ hiện một người. Sửa thế nào?
7. Đoán kết quả của cột `s`:

   ```sql
   CREATE TABLE t (day INTEGER, x INTEGER);
   INSERT INTO t VALUES (1, 10), (1, 20), (2, 5);
   SELECT day, x, SUM(x) OVER (ORDER BY day) AS s FROM t;
   ```

8. Muốn tính chênh lệch doanh thu so với hôm trước, dùng hàm nào? Giá trị ở hàng đầu tiên là gì, vì
   sao?

<details><summary>Đáp án gợi ý</summary>

1. 4 hàng; 100 hàng.
2. `ROW_NUMBER`: 1, 2, 3, 4, 5. `RANK`: 1, 2, 2, 4, 5. `DENSE_RANK`: 1, 2, 2, 3, 4.
3. Trong `OVER` là thứ tự để tính (ai trước, cộng tới đâu). Ở cuối câu là thứ tự in kết quả.
4. `WHERE` chạy trước window function. `WITH ranked AS (SELECT ..., RANK() OVER (...) AS r FROM ...)
   SELECT ... FROM ranked WHERE r <= 3;`
5. `PARTITION BY`; `ORDER BY`.
6. Dùng `RANK` (hoặc `DENSE_RANK`) rồi lọc hạng 1.
7. `30, 30, 35`. Hai hàng cùng `day = 1` được cộng cùng lúc. Sai hay gặp: `10, 30, 35`.
8. `LAG`. Hàng đầu là `NULL` vì không có hàng trước.

</details>
