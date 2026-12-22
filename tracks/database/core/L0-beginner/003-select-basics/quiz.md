# Quiz: Truy vấn SELECT

1. Viết truy vấn lấy mọi cột của bảng `phim`, rồi truy vấn chỉ lấy `ten` và `phut`.
2. Trong chương trình thật, vì sao nên ghi tên cột thay cho `*`?
3. Bảng `don_hang` có 100 đơn của 12 khách. `SELECT khach_hang FROM don_hang` trả về
   mấy hàng? Thêm `DISTINCT` thì mấy hàng?
4. Bảng `hinh` có `rong` và `dai`. Viết truy vấn tính diện tích, đặt tên cột là
   `dien_tich`.
5. Chạy `SELECT gia * 2 FROM san_pham;` xong, giá trong bảng có tăng gấp đôi không?
6. **Đoán output.**
   ```sql
   CREATE TABLE ve (ma INTEGER, loai TEXT, gia INTEGER);
   INSERT INTO ve VALUES (1, 'thường', 50000);
   INSERT INTO ve VALUES (2, 'VIP', 90000);
   INSERT INTO ve VALUES (3, 'thường', 50000);
   SELECT DISTINCT loai FROM ve;
   SELECT ma, gia + 5000 AS gia_moi FROM ve;
   ```
7. **Tìm lỗi.** Bạn muốn lấy họ tên và email nhưng kết quả chỉ có một cột:
   `SELECT ho_ten email FROM khach;`. Sai ở đâu? Vì sao không báo lỗi?
8. **Tìm lỗi.** `SELECT ten, gia FORM san_pham;` báo `near "san_pham": syntax error`.
   Chữ nào gõ sai?
9. SQLite báo `no such column: tuoii`. Bạn kiểm tra gì trước?
10. **Trắc nghiệm.** `SELECT gia, ten FROM san_pham;` trả về cột theo thứ tự nào?
    A. `ten` rồi `gia`, như trong bảng.
    B. `gia` rồi `ten`, như trong câu lệnh.
    C. Theo bảng chữ cái.

<details>
<summary>Đáp án gợi ý</summary>

1. `SELECT * FROM phim;` và `SELECT ten, phut FROM phim;`.
2. Không phải chuyển dữ liệu thừa, và người đọc biết truy vấn cần cột nào.
3. 100 hàng; 12 hàng.
4. `SELECT rong * dai AS dien_tich FROM hinh;`.
5. Không. `SELECT` chỉ đọc. Đáp án sai thường gặp: có.
6. `thường`, `VIP`; rồi `1 | 55000`, `2 | 95000`, `3 | 55000`.
7. Thiếu dấu phẩy. SQL hiểu là lấy `ho_ten` và đặt tên cột là `email`. Sửa:
   `SELECT ho_ten, email FROM khach;`.
8. `FORM` phải là `FROM`. SQLite chỉ vào chữ ngay sau chỗ sai, vì `gia FORM` vẫn hiểu
   được là đặt tên cột.
9. So tên cột với lệnh `CREATE TABLE`; ở đây thừa chữ `i`.
10. B.

</details>
