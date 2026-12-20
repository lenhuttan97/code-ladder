# Quiz: Bảng, hàng, cột

1. Mỗi cột trong bảng có gì? Viết một ví dụ cột tên và kiểu.
2. Kiểu dữ liệu dùng cho số nguyên? Cho chuỗi? Cho số thập phân? `NULL` là kiểu
   dữ liệu hay là giá trị thiếu?
3. `CREATE TABLE` dùng làm gì?
4. `PRIMARY KEY` có nghĩa gì? Với `INTEGER PRIMARY KEY`, chèn `NULL` thì ra gì?
5. `NOT NULL` có nghĩa gì?
6. Đoán output: chạy `demo.sql` (tạo bảng `sinh_vien`, chèn 2 học sinh,
   `SELECT * FROM sinh_vien`). Màn hình in ra gì?
7. Tìm lỗi:
   ```sql
   CREATE TABLE sinh_vien (
       ma INTEGER,
       ten TEXT,
       ma INTEGER
   );
   ```
   SQLite báo gì? Vì sao? Sửa thế nào?
8. Tìm lỗi: chèn `NULL` vào cột `ten TEXT NOT NULL`. SQLite báo gì? Sửa thế nào?
9. **Trắc nghiệm.** Chuỗi `'abc'` chèn vào cột `ma INTEGER` trong SQLite. Kết quả là?
   A. Báo lỗi kiểu dữ liệu.
   B. Không báo lỗi; SQLite lưu `'abc'` với kiểu `text`.
   C. Tự chuyển `'abc'` thành `0`.
10. **Trắc nghiệm.** Chèn cùng giá trị `ma = 1` hai lần vào cột `ma INTEGER PRIMARY KEY`.
    SQLite làm gì?
    A. Chèn thành công hai hàng cùng `ma`.
    B. Báo lỗi `UNIQUE constraint failed`.
    C. Tự đổi `ma` của hàng thứ hai thành `2`.

<details>
<summary>Đáp án gợi ý</summary>

1. Mỗi cột có tên và kiểu dữ liệu. Ví dụ cột `ten` kiểu `TEXT`, cột `diem` kiểu `REAL`.
2. Số nguyên: `INTEGER`; chuỗi: `TEXT`; số thập phân: `REAL`. `NULL` là giá trị thiếu
   / chưa có, không phải kiểu dữ liệu của cột.
3. Tạo một bảng mới trong CSDL, khai báo tên bảng và danh sách cột.
4. Cột là khóa chính: giá trị cột dùng để nhận ra một hàng, phải duy nhất, không trùng.
   Với `INTEGER PRIMARY KEY`, chèn `NULL` thì SQLite tự đánh số (ví dụ thành `1`).
5. Bắt buộc cột phải có giá trị, không được bỏ trống (NULL) khi chèn dữ liệu.
6.
   ```
   1 | Nguyễn Văn A | 8.5
   2 | Trần Thị B | 9.0
   ```
7. `sqlite3.OperationalError: duplicate column name: ma`, vì cột `ma` xuất hai lần.
   Sửa: đổi tên cột lần thứ hai hoặc xóa cột bị trùng.
8. `sqlite3.IntegrityError: NOT NULL constraint failed: sinh_vien.ten`, vì `ten` có
   `NOT NULL`. Sửa: cung cấp giá trị chuỗi, ví dụ `'Nguyễn Văn A'`.
9. B. SQLite kiểu gõ động, cho lưu chuỗi vào cột `INTEGER` không lỗi, lưu kiểu `text`.
   Sai lầm thông quen: nghĩ báo lỗi kiểu dữ liệu (A).
10. B. `ma` là khóa chính phải duy nhất, chèn trùng `1` báo lỗi
    `UNIQUE constraint failed: sinh_vien.ma`.

</details>
