# Quiz: Bảng, hàng, cột

1. Chọn kiểu cho các cột sau và nêu lý do: `ho_ten`, `nam_sinh`, `chieu_cao_m`,
   `so_dien_thoai`.
2. Vì sao giá tiền tính bằng đồng nên dùng `INTEGER` thay vì `REAL`?
3. Cột `diem` của hai sinh viên là `0` và `NULL`. Hai giá trị này nói lên điều gì?
4. Khóa chính dùng để làm gì? Vì sao không nên chọn `ten` làm khóa chính?
5. Bảng `ghi_chu` có `ma INTEGER PRIMARY KEY` và đang có hàng với `ma` 1, 2. Thêm
   một hàng với `ma` là `NULL` thì `ma` thành bao nhiêu?
6. **Đoán output.**
   ```sql
   CREATE TABLE cay (ma INTEGER PRIMARY KEY, ten TEXT NOT NULL, cao_m REAL);
   INSERT INTO cay VALUES (1, 'Bàng', 6.5);
   INSERT INTO cay VALUES (2, 'Phượng', NULL);
   SELECT * FROM cay;
   ```
7. **Tìm lỗi.** SQLite báo `NOT NULL constraint failed: khach.email`. Lỗi ở bảng
   nào, cột nào, và bạn sửa thế nào?
8. **Tìm lỗi.**
   ```sql
   CREATE TABLE xe (bien_so TEXT PRIMARY KEY, mau TEXT);
   INSERT INTO xe VALUES ('59A-123', 'đỏ');
   INSERT INTO xe VALUES ('59A-123', 'xanh');
   ```
   SQLite báo gì? Vì sao?
9. **Trắc nghiệm.** Thêm `'abc'` vào cột `tuoi INTEGER` của một bảng SQLite thường:
   A. Báo lỗi sai kiểu.
   B. Không báo lỗi, lưu chữ `abc`.
   C. Tự đổi thành `0`.
10. Viết lệnh tạo bảng `phim` có mã, tên bắt buộc và thời lượng tính bằng phút.

<details>
<summary>Đáp án gợi ý</summary>

1. `ho_ten` `TEXT`; `nam_sinh` `INTEGER`; `chieu_cao_m` `REAL` (có phần lẻ như 1.65);
   `so_dien_thoai` `TEXT` (giữ số 0 đầu).
2. Tiền đồng không có phần lẻ, và `REAL` chỉ lưu gần đúng nên cộng nhiều có thể lệch.
3. `0` là đã có điểm và điểm bằng 0; `NULL` là chưa có điểm.
4. Để chỉ đúng một hàng. Tên có thể trùng nhau.
5. `3`. Đáp án sai thường gặp: vẫn là `NULL`, hoặc báo lỗi.
6. `1 | Bàng | 6.5` rồi `2 | Phượng | NULL`.
7. Bảng `khach`, cột `email`. Đưa giá trị cho `email`; nếu email thật sự không bắt
   buộc thì bỏ `NOT NULL` khi thiết kế bảng.
8. `UNIQUE constraint failed: xe.bien_so`, vì biển số là khóa chính và đã có.
9. B. Đáp án sai thường gặp: A. Muốn bị chặn thì tạo bảng với `STRICT`.
10. `CREATE TABLE phim (ma INTEGER PRIMARY KEY, ten TEXT NOT NULL, phut INTEGER);`

</details>
