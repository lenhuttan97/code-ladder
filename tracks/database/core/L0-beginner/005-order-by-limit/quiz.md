# Quiz: Sắp xếp và giới hạn

1. `ORDER BY cột` làm gì? Mặc định sắp xếp theo chiều nào?
2. `ORDER BY cột DESC` khác `ORDER BY cột` ở đâu?
3. `LIMIT n` làm gì? `OFFSET n` làm gì?
4. Vì sao phải dùng `ORDER BY` trước khi `LIMIT`/`OFFSET`?
5. Khi sắp xếp tăng dần, `NULL` xếp ở đâu (đầu hay cuối)?
6. Đoán output: chạy `demo.sql`. Màn hình in ra gì cho lệnh
   `SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 3;`?
7. Tìm lỗi:
   ```sql
   SELECT ma, tieu_de, nam_xuat_ban FROM sach ORDER BY nam_xuat_ban;
   ```
   với bảng có 1 hàng `nam_xuat_ban` là `NULL` và 1 hàng `nam_xuat_ban` là `2021`.
   `NULL` xếp ở đâu? Sửa thế nào để `NULL` xếp cuối?
8. **Trắc nghiệm.** `ORDER BY gia LIMIT 5` trên bảng có 8 sách. In bao nhiêu hàng
   tối đa?
   A. Luôn 5 hàng.
   B. Tối đa 5 hàng (ít hơn nếu bảng có ít hơn 5 hàng).
   C. 8 hàng.
9. **Trắc nghiệm.** `SELECT * FROM sach LIMIT 3 OFFSET 2` lấy những hàng nào?
   A. 3 hàng đầu tiên.
   B. Bỏ qua 2 hàng đầu, lấy 3 hàng tiếp theo.
   C. Lấy hàng thứ 3 đến hàng thứ 5.

<details>
<summary>Đáp án gợi ý</summary>

1. Sắp xếp kết quả theo cột đó. Mặc định tăng dần (`ASC`).
2. `DESC` sắp xếp giảm dần (giá trị lớn trước); không có `DESC` là tăng dần.
3. `LIMIT n` lấy tối đa `n` dòng đầu; `OFFSET n` bỏ qua `n` dòng đầu.
4. Nếu không `ORDER BY`, thứ tự hàng không đảm bảo, nên `LIMIT`/`OFFSET` có thể
   lấy hàng bất kỳ, kết quả không ổn định.
5. `NULL` xếp đầu (khi sắp xếp tăng dần trong SQLite).
6.
   ```
   -- SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 3
   8 | NULL | 50000.0
   4 | Dế Mười Phiêu Ký | 60000.0
   6 | Văn học thế giới | 70000.0
   ```
7. `NULL` xếp đầu. Để `NULL` xếp cuối: `ORDER BY nam_xuat_ban IS NULL,
   nam_xuat_ban` (cột `IS NULL` ra 0 cho có giá trị, 1 cho NULL, nên có giá trị
   xếp trước).
8. B. Tối đa 5 hàng (ít hơn nếu bảng có ít hơn 5 hàng).
   Sai lầm thường gặp: nghĩ luôn đúng 5 (A).
9. B. Bỏ qua 2 hàng đầu, lấy 3 hàng tiếp theo.

</details>
