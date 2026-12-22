# Quiz: INSERT

1. Vì sao nên ghi tên cột trong `INSERT` dù có thể bỏ?
2. Cột `stock` khai báo `NOT NULL DEFAULT 0`. `INSERT` không nhắc tới nó thì sao? Nếu
   không có `DEFAULT` thì sao?
3. Ai quyết định giá trị `id` khi cột là `INTEGER PRIMARY KEY` và bạn không ghi?
4. Điền để thêm hai dòng trong một câu:
   `INSERT INTO products (name, price) VALUES ('A', 1) ____ ('B', 2);`
5. **Đoán kết quả.** Bảng trống, chạy:
   ```sql
   INSERT INTO products (name, price) VALUES ('A', 1), ('B', NULL), ('C', 3);
   SELECT COUNT(*) FROM products;
   ```
6. `RETURNING id` dùng để làm gì? Vì sao không dùng `SELECT MAX(id)` thay thế?
7. **Tìm lỗi.** `INSERT INTO products (name, price) VALUES (5000, 'Bút');` có gì sai?
8. **Tìm lỗi.** `INSERT INTO a (name) VALUES SELECT name FROM b;` sai ở đâu?
9. Chèn 1000 dòng: một câu nhiều `VALUES` và 1000 câu riêng khác nhau ở hai điểm nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Bảng thêm hay đổi thứ tự cột thì câu lệnh vẫn đúng, và người đọc biết giá trị nào là
   gì.
2. Nhận 0. Không có `DEFAULT` thì thành `NULL` và bị `NOT NULL` từ chối.
3. SQLite tự sinh, thường là số lớn nhất cộng 1.
4. Dấu phẩy.
5. `0`. Dòng `B` sai nên cả câu bị hủy. Đáp án sai thường gặp: 2.
6. Lấy khóa vừa sinh để dùng ở bước sau. Giữa hai câu lệnh, người khác có thể đã thêm
   dòng mới nên `MAX(id)` trả về dòng của họ.
7. Giá trị bị đảo so với cột. SQLite có thể vẫn nhận vì nó dễ dãi với kiểu, nên lỗi này
   không hiện ra; PostgreSQL thì báo lỗi.
8. Thừa `VALUES`. Đúng: `INSERT INTO a (name) SELECT name FROM b;`
9. Một câu nhanh hơn, và cùng thành công hoặc cùng thất bại.

</details>
