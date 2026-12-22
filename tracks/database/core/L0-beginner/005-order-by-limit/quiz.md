# Quiz: Sắp xếp và giới hạn

Các câu dùng bảng `sach` 8 cuốn của bài.

1. Viết truy vấn lấy `tieu_de` và `nam_xuat_ban`, sách mới nhất đứng đầu.
2. Vì sao `SELECT * FROM sach LIMIT 3;` không trả lời được câu "3 cuốn rẻ nhất"?
3. `ORDER BY loai, gia DESC` xếp như thế nào? `DESC` áp cho cột nào?
4. Mỗi trang 10 sản phẩm. Viết phần `LIMIT ... OFFSET ...` cho trang 4.
5. Sắp xếp các phần sau theo đúng thứ tự viết: `LIMIT`, `WHERE`, `FROM`, `ORDER BY`,
   `SELECT`.
6. **Đoán output.** Truy vấn này trả về mã nào, theo thứ tự nào?
   ```sql
   SELECT ma FROM sach WHERE loai = 'Khoa học' ORDER BY gia DESC;
   ```
7. **Tìm lỗi.** Bạn tìm cuốn cũ nhất bằng `ORDER BY nam_xuat_ban LIMIT 1` và nhận
   được cuốn chưa rõ năm. Vì sao? Sửa thế nào?
8. **Tìm lỗi.** `SELECT * FROM sach ORDER BY gia WHERE loai = 'Tin học';` báo lỗi cú
   pháp. Sửa thế nào?
9. **Trắc nghiệm.** Bảng có 8 hàng. `ORDER BY gia LIMIT 5 OFFSET 6` trả về mấy hàng?
   A. 5.
   B. 2.
   C. Báo lỗi vì không đủ hàng.
10. `LIMIT 3 OFFSET 2` lấy những hàng thứ mấy trong kết quả đã sắp xếp?

<details>
<summary>Đáp án gợi ý</summary>

1. `SELECT tieu_de, nam_xuat_ban FROM sach ORDER BY nam_xuat_ban DESC;`.
2. Không có `ORDER BY` nên đó chỉ là 3 hàng nào đó. Cần `ORDER BY gia LIMIT 3`.
3. Xếp theo loại tăng dần; trong cùng loại, giá giảm dần. `DESC` chỉ áp cho `gia`.
   Đáp án sai thường gặp: áp cho cả hai cột.
4. `LIMIT 10 OFFSET 30`. Đáp án sai thường gặp: `OFFSET 40`.
5. `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`.
6. 5 rồi 8 (110000, 50000).
7. SQLite xếp `NULL` đầu khi tăng dần. Thêm `WHERE nam_xuat_ban IS NOT NULL`, hoặc
   dùng `NULLS LAST`.
8. `WHERE` phải đứng trước `ORDER BY`:
   `SELECT * FROM sach WHERE loai = 'Tin học' ORDER BY gia;`.
9. B. Bỏ qua 6, còn 2. `LIMIT` là số hàng nhiều nhất, thiếu thì trả ít hơn.
10. Hàng thứ 3, 4, 5.

</details>
