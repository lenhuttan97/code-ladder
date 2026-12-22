# Quiz: Truy vấn con

1. Kể bốn chỗ hoặc cách dùng truy vấn con, mỗi loại trả về gì.
2. Vì sao `WHERE price > AVG(price)` không chạy? Viết lại.
3. Khách mua 5 lần. `JOIN` với `orders` và `WHERE id IN (SELECT customer_id FROM orders)` cho
   khách đó mấy dòng?
4. Viết truy vấn tìm giáo viên chưa dạy lớp nào: `teachers(id, name)`,
   `classes(id, teacher_id)`.
5. **Đoán kết quả.** `a(x)` có 1, 2, 3; `b(y)` có 2, `NULL`.
   ```sql
   SELECT x FROM a WHERE x IN (SELECT y FROM b);
   SELECT x FROM a WHERE x NOT IN (SELECT y FROM b);
   ```
6. Vì sao `EXISTS` thường viết `SELECT 1` bên trong?
7. **Tìm lỗi.** PostgreSQL báo `more than one row returned by a subquery used as an
   expression`. Dấu so sánh nào gây ra, thay bằng gì?
8. "Trung bình số tiền **mỗi khách** đã chi" cần gộp mấy lần? Lần thứ nhất đặt ở đâu?
9. Truy vấn lồng ba tầng cho kết quả lạ. Bạn kiểm tra từ đâu?

<details>
<summary>Đáp án gợi ý</summary>

1. Sau `=`/`>`: một giá trị; sau `IN`: một danh sách; trong `EXISTS`: có hay không; trong
   `FROM`: một bảng tạm.
2. `WHERE` chạy trước khi gộp. `WHERE price > (SELECT AVG(price) FROM products)`.
3. `JOIN`: 5 dòng; `IN`: 1 dòng.
4. ```sql
   SELECT t.name
   FROM teachers AS t
   WHERE NOT EXISTS (SELECT 1 FROM classes AS c WHERE c.teacher_id = t.id);
   ```
5. Câu đầu: `2`. Câu sau: không dòng nào, vì danh sách có `NULL`. Đáp án sai thường gặp: 1, 3.
6. Chỉ cần biết có dòng nào không, giá trị cột không được dùng tới.
7. Dấu `=` (hay `>`, `<`) với truy vấn nhiều dòng. Dùng `IN`, hoặc sửa để chỉ trả về một dòng.
8. Hai lần: tổng theo khách đặt trong `FROM`, rồi `AVG` ở ngoài.
9. Từ trong cùng: chạy riêng từng tầng, xem kết quả đúng chưa rồi mới ra ngoài.

</details>
