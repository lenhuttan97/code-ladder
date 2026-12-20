# Quiz: Cơ sở dữ liệu là gì

1. Cơ sở dữ liệu là gì? Đưa một ví dụ thực tế.
2. Trong CSDL quan hệ, dữ liệu được lưu trong gì? Mỗi bảng lưu loại đối tượng gì?
3. Cột và hàng khác nhau thế nào? Ví dụ trên bảng `sach` có cột `id`, `tieu_de`, `gia`.
4. SQLite cần cài đặt máy chủ server trước khi dùng không? Giải thích ngắn.
5. `sqlite3.connect(":memory:")` làm gì?
6. Đoán output: chạy file `demo.sql` (tạo bảng `sach`, chèn 2 cuốn sách, `SELECT * FROM sach`). Màn hình in ra gì?
7. Tìm lỗi:
   ```sql
   SELECT * FROM khong_ton_tai;
   ```
   SQLite báo gì? Vì sao? Sửa thế nào?
8. **Trắc nghiệm.** Chạy `INSERT INTO sach VALUES (1, 'X');` trên bảng `sach` có 3 cột
   (`id`, `tieu_de`, `gia`). SQLite làm gì?
   A. Chèn thành công, giá trị còn thiếu là `NULL`.
   B. Báo lỗi vì số giá trị không khớp số cột.
   C. Tự tạo thêm cột còn thiếu.
9. **Trắc nghiệm.** Tên bảng trong một CSDL SQLite:
   A. Phải duy nhất.
   B. Có thể trùng nhau.
   C. Không quan trọng.
10. Tìm lỗi:
    ```sql
    CREATE TABLE sach (...);
    CREATE TABLE sach (...);
    ```
    SQLite báo gì? Sửa thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. CSDL là nơi lưu toàn bộ dữ liệu của một ứng dụng, được tổ chức theo cấu trúc.
   Ví dụ: danh bạ điện thoại, đơn hàng cửa hàng, thư viện sách.
2. Lưu trong bảng. Mỗi bảng lưu một loại đối tượng (ví dụ bảng `sach` lưu cuốn sách).
3. Cột là tính chất (ví dụ `gia`), hàng là một đối tượng một (ví dụ một cuốn sách).
4. Không cần. SQLite là thư viện trong Python, không cần server, gọi bằng
   `sqlite3.connect`. Sai lầm thường gặp: nghĩ phải cài server như MySQL.
5. Mở một cơ sở dữ liệu SQLite trong bộ nhớ (`:memory:`). Để mở tập tin thực, dùng
   `sqlite3.connect("thuvien.db")`.
6.
   ```
   1 | Lập trình Python | 120000
   2 | Cơ sở dữ liệu | 95000
   ```
7. `sqlite3.OperationalError: no such table: khong_ton_tai`, vì bảng chưa được tạo.
   Sửa: tạo bảng trước khi truy vấn, hoặc viết lại tên bảng đúng.
8. B. SQLite báo lỗi vì số giá trị (2) không khớp số cột (3).
   Sai lầm thường gặp: nghĩ giá trị còn thiếu là `NULL` (A).
9. A. Tên bảng phải duy nhất trong một cơ sở dữ liệu.
10. `sqlite3.OperationalError: table sach already exists`. Sửa: xóa bảng cũ
    (`DROP TABLE sach`) hoặc đổi tên bảng lần thứ hai.

</details>
