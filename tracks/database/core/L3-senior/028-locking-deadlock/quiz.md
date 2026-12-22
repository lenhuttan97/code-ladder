# Quiz: Khóa và deadlock

Trả lời mà không mở lại bài.

1. Một lệnh `UPDATE` lấy khóa. Khóa đó được trả lại lúc nào: khi lệnh chạy xong, hay lúc khác?
2. Trên PostgreSQL, A đang sửa hàng 1 và chưa `COMMIT`. B làm ba việc: đọc hàng 1, sửa hàng 2, sửa hàng 1. Việc nào phải chờ?
3. Câu 2 trên SQLite, hai hàng nằm cùng một file, thì khác thế nào?
4. Vẽ vòng chờ: T1 giữ A xin B, T2 giữ B xin C, T3 giữ C xin A.
5. Tìm nguyên nhân gây deadlock và sửa:

   ```python
   def transfer(conn, source, target, amount):
       conn.execute("BEGIN")
       add(conn, source, -amount)
       add(conn, target, amount)
       conn.execute("COMMIT")
   ```

6. Vì sao khóa theo thứ tự cố định làm vòng chờ không thể hình thành?
7. Đồng nghiệp tăng `timeout` từ 5 lên 60 giây để hết deadlock. Người dùng sẽ thấy gì?
8. Sau khi bị hủy vì deadlock, code chỉ chạy lại câu `UPDATE` cuối. Hậu quả là gì?
9. Kể hai việc không nên làm khi đang giữ khóa, và nói vì sao.

<details><summary>Đáp án gợi ý</summary>

1. Khi giao dịch kết thúc bằng `COMMIT` hoặc `ROLLBACK`. Sai thường gặp: nghĩ khóa được trả ngay sau câu lệnh.
2. Chỉ việc sửa hàng 1. Khóa hàng không chặn `SELECT` thường và không chặn hàng khác.
3. Sửa hàng 2 cũng phải chờ, vì SQLite cho một người ghi trên cả file.
4. T1 → T2 → T3 → T1.
5. Hai lần chuyển ngược chiều khóa hai tài khoản theo thứ tự ngược nhau. Sắp hai thay đổi theo `id` rồi mới chạy.
6. Người đến sau dừng ở khóa đầu tiên trong thứ tự chung mà người trước đang giữ. Không ai giữ khóa "lớn" rồi quay lại xin khóa "nhỏ".
7. Vẫn lỗi, nhưng phải chờ tới 60 giây mới thấy.
8. Cả giao dịch đã bị hủy, nên phần trừ tiền mất, còn phần cộng tiền vẫn chạy. Phải chạy lại từ `BEGIN`.
9. Ví dụ: gọi dịch vụ qua mạng, chờ người dùng bấm nút. Khóa bị giữ suốt thời gian đó và người khác phải chờ.

</details>
