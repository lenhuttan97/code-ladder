# Quiz: Truy vấn SELECT

1. `SELECT * FROM bảng` làm gì? Dấu `*` có nghĩa gì?
2. `SELECT tên, giá FROM bảng` làm gì? Khác `SELECT *` ở đâu?
3. `SELECT DISTINCT cột` làm gì? Kết quả bỏ gì đi?
4. `AS` dùng làm gì trong `SELECT`? Viết ví dụ.
5. `SELECT cột` có phải cột phải tồn tại trong bảng không? Viết một ví dụ sai.
6. Đoán output: chạy `demo.sql` (tạo bảng `san_pham`, chèn 3 sản phẩm, chạy 4 lệnh
   `SELECT`). Màn hình in ra gì?
7. Tìm lỗi:
   ```sql
   SELECT ten_khong_ton_tai FROM san_pham;
   ```
   (bảng `san_pham` đã được tạo ở trên). SQLite báo gì? Sửa thế nào?
8. Tìm lỗi:
   ```sql
   SELCET * FROM san_pham;
   ```
   SQLite báo gì? Sửa thế nào?
9. **Trắc nghiệm.** `SELECT DISTINCT cột` với cột có 3 giá trị giống nhau. Kết quả trả
   về?
   A. 3 hàng giống nhau.
   B. 1 hàng (giá trị duy nhất).
   C. Báo lỗi.
10. **Trắc nghiệm.** `SELECT ma + 1 FROM san_pham` với cột `ma` là số nguyên. Kết quả?
    A. Trả về `ma` tăng 1.
    B. Báo lỗi không phép tính.
    C. Trả về chuỗi.

<details>
<summary>Đáp án gợi ý</summary>

1. Lấy tất cả cột, tất cả hàng của bảng. `*` ngầm hiểu "tất cả cột".
2. Chỉ lấy 2 cột `tên` và `giá`; `SELECT *` lấy tất cả cột.
3. Lấy giá trị của cột, bỏ các giá trị trùng lặp.
4. Đặt tên mới cho cột kết quả. Ví dụ `SELECT giá + 10000 AS giá_mới`.
5. Phải. Ví dụ `SELECT ten_khong_ton_tai FROM san_pham;` bị lỗi vì cột không tồn tại.
6.
   ```
   1 | Máy tính | 15000000.5 | Điện tử
   2 | Chuột | 250000.0 | Điện tử
   3 | Bàn phím | 450000.0 | Thiết bị
   Máy tính | 15000000.5
   Chuột | 250000.0
   Bàn phím | 450000.0
   Điện tử
   Điện tử
   Thiết bị
   Điện tử
   Thiết bị
   15010000.5
   260000.0
   460000.0
   ```
7. `sqlite3.OperationalError: no such column: ten_khong_ton_tai`, vì cột không có
   trong bảng. Sửa: viết đúng tên cột đã khai báo.
8. `sqlite3.OperationalError: near "SELCET": syntax error`, vì `SELCET` không hợp
   lệ. Sửa: viết đúng `SELECT`.
9. B. `DISTINCT` bỏ trùng lặp, 3 giá trị giống nhau trả về 1 hàng.
10. A. Trả về `ma` tăng 1.

</details>
