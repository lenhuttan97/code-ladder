# Quiz: LEFT, RIGHT, FULL JOIN

1. `INNER JOIN` và `LEFT JOIN` khác nhau ở những dòng nào?
2. Cột khai báo `NOT NULL` mà kết quả `LEFT JOIN` vẫn có `NULL`. Giải thích.
3. Viết truy vấn tìm sản phẩm chưa ai đánh giá, với `products(id, name)` và
   `reviews(id, product_id)`.
4. Vì sao nên kiểm tra `IS NULL` trên khóa chính của bảng bên phải?
5. **Đoán kết quả.** `a(id)`: 1, 2. `b(a_id)`: 2, 2, 3.
   ```sql
   SELECT a.id, b.a_id FROM a LEFT JOIN b ON b.a_id = a.id ORDER BY a.id;
   ```
6. Câu 5 đổi thành `FULL JOIN` thì thêm dòng nào?
7. **Tìm lỗi.** Muốn mọi nhân viên kèm công việc đang làm, nhưng người rảnh bị mất:
   ```sql
   SELECT e.name, t.title
   FROM employees AS e
   LEFT JOIN tasks AS t ON t.employee_id = e.id
   WHERE t.status = 'doing';
   ```
8. `a RIGHT JOIN b` viết lại bằng `LEFT JOIN` thế nào?
9. Sau `LEFT JOIN`, dùng `COUNT(*)` để đếm số đơn mỗi khách sai ở trường hợp nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Dòng bên trái không có cặp: `INNER` bỏ, `LEFT` giữ.
2. `NULL` đó không nằm trong bảng; nó cho biết không có dòng nào khớp.
3. ```sql
   SELECT p.name
   FROM products AS p
   LEFT JOIN reviews AS r ON r.product_id = p.id
   WHERE r.id IS NULL;
   ```
4. Khóa chính không bao giờ tự là `NULL`, nên `NULL` chắc chắn là do không có cặp. Cột khác
   có thể vốn đã trống.
5. `1 | NULL`, `2 | 2`, `2 | 2`.
6. `NULL | 3`.
7. Điều kiện ở `WHERE` loại các dòng `NULL`. Chuyển vào
   `ON t.employee_id = e.id AND t.status = 'doing'`.
8. `b LEFT JOIN a` với cùng điều kiện `ON`.
9. Khách chưa có đơn: `COUNT(*)` cho 1 thay vì 0. Dùng `COUNT(o.id)`.

</details>
