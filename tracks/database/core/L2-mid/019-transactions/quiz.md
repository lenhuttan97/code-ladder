# Quiz: Giao dịch và ACID

Trả lời mà không mở lại bài.

1. Chuyện gì có thể xảy ra nếu chuyển tiền bằng hai lệnh `UPDATE` không có `BEGIN`?
2. Nêu bốn tính chất ACID, mỗi tính chất một câu gắn với việc đặt vé xem phim.
3. Tài khoản có 100. Đoán số dư in ra:

   ```sql
   BEGIN;
   UPDATE accounts SET balance = 0 WHERE id = 1;
   ROLLBACK;
   SELECT balance FROM accounts WHERE id = 1;
   ```

4. Bảng `accounts` không có `CHECK`. Một giao dịch làm số dư còn -300 rồi `COMMIT`. Cơ sở dữ
   liệu có từ chối không? Chữ C trong ACID nói gì về việc này?
5. Điền chỗ trống: khi không viết `BEGIN`, mỗi lệnh ghi tự là một ____ và được ____ ngay.
6. Tìm lỗi trong đoạn Python sau:

   ```python
   conn.execute("BEGIN")
   try:
       conn.execute("UPDATE accounts SET balance = balance + 900 WHERE id = 2")
       conn.execute("UPDATE accounts SET balance = balance - 900 WHERE id = 1")
   except sqlite3.IntegrityError:
       print("not enough money")
   conn.execute("COMMIT")
   ```

7. Trong SQLite, một lệnh vi phạm `CHECK` ở giữa giao dịch. Các lệnh thành công trước đó còn
   hiệu lực không? PostgreSQL xử lý khác thế nào?
8. `UPDATE accounts SET balance = balance + 50 WHERE id = 99` chạy khi không có tài khoản 99.
   Có lỗi không? Code nên kiểm tra điều gì?
9. Bạn vừa `COMMIT` một lệnh `DELETE` nhầm. `ROLLBACK` có cứu được không? Còn cách nào?

<details><summary>Đáp án gợi ý</summary>

1. Dừng giữa hai lệnh thì tiền đã trừ mà chưa cộng (hoặc ngược lại), tổng tiền sai.
2. A: vừa giữ ghế vừa thu tiền, hoặc không gì cả. C: một ghế không bán hai lần nhờ `UNIQUE`.
   I: người khác không thấy ghế ở trạng thái dở dang. D: đã báo thành công thì vé còn dù máy
   chủ khởi động lại.
3. `100`.
4. Không từ chối. Cơ sở dữ liệu chỉ bảo vệ những quy tắc đã khai báo.
5. Giao dịch; chốt (commit).
6. Nhánh `except` chỉ in ra rồi vẫn chạy `COMMIT`, nên lệnh cộng 900 được chốt. Phải
   `ROLLBACK` trong `except` và chỉ `COMMIT` khi cả hai lệnh thành công.
7. Còn hiệu lực trong giao dịch và sẽ được lưu nếu `COMMIT`. PostgreSQL khóa giao dịch, bắt
   phải hủy.
8. Không có lỗi, chỉ là 0 hàng được sửa. Kiểm tra `cursor.rowcount`.
9. Không. Ghi lại dữ liệu bằng thay đổi bù hoặc khôi phục từ bản sao lưu.

</details>
