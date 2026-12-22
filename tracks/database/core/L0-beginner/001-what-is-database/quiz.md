# Quiz: Cơ sở dữ liệu là gì

1. Cơ sở dữ liệu là gì? Nêu một ứng dụng bạn hay dùng và một bảng mà nó có thể có.
2. Bảng `khach_hang` có các cột `id`, `ten`, `tuoi` và đang lưu 50 người. Bảng có
   mấy cột, mấy hàng?
3. Cột và hàng khác nhau thế nào? Muốn lưu thêm một cuốn sách thì thêm cột hay thêm
   hàng?
4. Một bạn nói: "Muốn học SQL phải cài server MySQL trước." Đúng hay sai? Vì sao?
5. Điền vào chỗ trống: lệnh `____` tạo bảng, lệnh `____` thêm hàng, lệnh `____` đọc
   dữ liệu.
6. **Đoán output.** Có mấy dòng dữ liệu được in ra?
   ```sql
   CREATE TABLE mau (id INTEGER, ten TEXT);
   INSERT INTO mau VALUES (1, 'đỏ');
   INSERT INTO mau VALUES (2, 'xanh');
   SELECT * FROM mau;
   ```
7. **Tìm lỗi.** File chỉ có một dòng `SELECT * FROM khong_ton_tai;`. SQLite báo gì?
   Vì sao?
8. **Trắc nghiệm.** Bảng `sach` có 3 cột. Chạy `INSERT INTO sach VALUES (1, 'X');`
   thì sao?
   A. Thêm được, cột còn thiếu để trống.
   B. Báo lỗi.
   C. SQLite bớt đi một cột.
9. **Tìm lỗi.** Bảng `sach` có cột `id`, `tieu_de`, `gia`. Lệnh này sai ở đâu?
   ```sql
   INSERT INTO sach VALUES (3, Toán cao cấp, 80000);
   ```
10. Vì sao nên lưu số điện thoại bằng kiểu `TEXT`?

<details>
<summary>Đáp án gợi ý</summary>

1. Là nơi cất dữ liệu của ứng dụng theo cấu trúc để tìm lại được. Ví dụ ứng dụng
   giao đồ ăn có bảng đơn hàng, mỗi hàng là một đơn.
2. 3 cột, 50 hàng. Đáp án sai thường gặp: 51 hàng, do tính cả dòng tên cột.
3. Cột là một tính chất, hàng là một đối tượng. Thêm sách là thêm hàng.
4. Sai. SQLite đọc ghi thẳng vào một file và có sẵn trong Python, không cần server.
5. `CREATE TABLE`, `INSERT INTO`, `SELECT`.
6. 2 dòng: `1 | đỏ` và `2 | xanh`.
7. `no such table: khong_ton_tai`, vì chưa tạo bảng đó hoặc gõ sai tên.
8. B. Lỗi `table sach has 3 columns but 2 values were supplied`. Đáp án sai thường
   gặp: A.
9. Chữ phải nằm trong nháy đơn: `'Toán cao cấp'`.
10. Vì số 0 ở đầu sẽ mất nếu cất như số, và không ai tính toán với số điện thoại.

</details>
