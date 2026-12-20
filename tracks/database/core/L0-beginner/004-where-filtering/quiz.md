# Quiz: Lọc với WHERE

1. `WHERE` đặt ở đâu trong một lệnh `SELECT` và nó làm gì?
2. `AND` và `OR` khác nhau thế nào? Viết ví dụ ngắn.
3. `LIKE '%python%'` khớp với tiêu đề nào trong bảng `sach` trên?
4. `IN ('Tin học', 'Khoa học')` chọn những hàng nào?
5. `WHERE nam_xuat_ban = NULL` và `WHERE nam_xuat_ban IS NULL` khác nhau thế nào?
6. Đoán output: chạy `demo.sql`. Màn hình in ra gì cho lệnh
   `SELECT ma, tieu_de FROM sach WHERE loai IN ('Tin học', 'Khoa học');`?
7. Tìm lỗi:
   ```sql
   SELECT * FROM sach WHERE nam_xuat_ban = NULL;
   ```
   (bảng `sach` có 1 hàng với `nam_xuat_ban` là `NULL`). SQLite in ra gì? Sửa thế nào?
8. **Trắc nghiệm.** `WHERE gia = 100000` chọn sách có giá đúng 100000. Nếu không có
   sách nào giá 100000 thì in ra gì?
   A. Báo lỗi.
   B. In kết quả rỗng (không hàng).
   C. In toàn bộ bảng.
9. **Trắc nghiệm.** `LIKE` trong SQLite với chữ cái ASCII:
   A. Phân biệt hoa thường (`'Python'` khác `'python'`).
   B. Không phân biệt hoa thường (`'Python'` khớp `'python'`).
   C. Chỉ khớp chữ hoa.

<details>
<summary>Đáp án gợi ý</summary>

1. `WHERE` đặt sau `FROM bảng`; nó chỉ giữ những hàng làm đúng điều kiện.
2. `AND` yêu cầu tất cả điều kiện đúng; `OR` yêu cầu ít nhất một điều kiện đúng.
   Ví dụ: `WHERE loai = 'Văn học' AND gia < 80000`.
3. `'Lập trình Python'` và `'Python nâng cao'` (chứa "python", không phân biệt
   hoa thường với ASCII).
4. Những hàng có `loai` là `'Tin học'` hoặc `'Khoa học'`.
5. `= NULL` không trả hàng nào (NULL không bằng bất kỳ giá trị nào); `IS NULL`
   trả những hàng có giá trị thiếu.
6.
   ```
   -- SELECT ma, tieu_de FROM sach WHERE loai IN ('Tin học', 'Khoa học')
   1 | Lập trình Python
   2 | Cơ sở dữ liệu
   5 | Hóa học cơ bản
   7 | Python nâng cao
   8 | NULL
   ```
7. In kết quả rỗng (không hàng). `NULL` không bằng chính nó. Sửa:
   `WHERE nam_xuat_ban IS NULL`.
8. B. In kết quả rỗng (không hàng).
   Sai lầm thường gặp: nghĩ báo lỗi (A).
9. B. Không phân biệt hoa thường với chữ cái ASCII (`'Python'` khớp `'python'`).

</details>
