# Quiz: Tra cứu thư viện sách

1. Bảng `sach` có các cột gì? Liệt kê từng cột và kiểu dữ liệu.
2. Câu 1: Liệt kê tất cả sách loại 'Tin học'. Viết truy vấn.
3. Câu 2: Liệt kê 3 cuốn sách đắt nhất. Viết truy vấn.
4. Câu 3: Liệt kê sách chưa có năm xuất bản. Viết truy vấn.
5. Câu 4: Liệt kê sách của tác giả 'Nguyễn Văn A' hoặc loại 'Khoa học'. Viết truy vấn.
6. Câu 5: Liệt kê sách có giá từ 70000 đến 100000, sắp xếp tăng dần theo giá. Viết truy vấn.
7. Tìm lỗi:
   ```sql
   SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban = NULL;
   ```
   (bảng `sach` đã được tạo ở trên). SQLite in ra gì? Sửa thế nào?
8. **Trắc nghiệm.** Câu 2 (`ORDER BY gia DESC LIMIT 3`) nếu đổi thành `ORDER BY gia LIMIT 3` (bỏ `DESC`) thì kết quả đổi ra gì?
   A. 3 cuốn đắt nhất.
   B. 3 cuốn rẻ nhất.
   C. Báo lỗi.
9. **Trắc nghiệm.** `LIMIT` phải được đặt sau `ORDER BY` không?
   A. Phải, nếu không kết quả không được sắp xếp trước khi giới hạn.
   B. Không, vị trí của `LIMIT` không quan trọng.

<details>
<summary>Đáp án gợi ý</summary>

1. `ma` (INTEGER PRIMARY KEY), `tieu_de` (TEXT), `tac_gia` (TEXT), `gia` (REAL), `loai` (TEXT), `nam_xuat_ban` (INTEGER).
2. `SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Tin học';`
3. `SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3;`
4. `SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL;`
5. `SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học';`
6. `SELECT ma, tieu_de, gia FROM sach WHERE gia >= 70000 AND gia <= 100000 ORDER BY gia;`
7. In kết quả rỗng (không hàng). `NULL` không bằng chính nó. Sửa: `WHERE nam_xuat_ban IS NULL`.
8. B. Bỏ `DESC` thành sắp xếp tăng dần, nên lấy 3 cuốn rẻ nhất thay vì 3 cuốn đắt nhất.
   Sai lầm thường gặp: cho là 3 cuốn đắt nhất (A).
9. A. Nếu không `ORDER BY` trước, thứ tự hàng không được bảo đảm, `LIMIT` có thể lấy hàng bất kỳ.
   Sai lầm thường gặp: cho vị trí của `LIMIT` không quan trọng (B).

</details>
