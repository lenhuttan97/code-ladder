# Quiz: SQLite, PostgreSQL và MySQL

1. SQLite lưu dữ liệu ở đâu? PostgreSQL thì sao?
2. Điểm khác nhau lớn nhất khi nhiều nơi cùng ghi là gì?
3. Image và container khác nhau thế nào?
4. Vì sao ghi `postgres:18` thay vì `postgres:latest`?
5. Ghi `'abc'` vào cột `INTEGER`: SQLite làm gì, PostgreSQL làm gì? Làm sao để SQLite cũng từ
   chối?
6. Viết khai báo khóa chính tự tăng cho từng hệ.
7. **Tìm lỗi.** `SELECT * FROM users WHERE name = "Lan";` chạy trên SQLite, lên PostgreSQL thì
   báo `column "Lan" does not exist`. Sửa sao?
8. **Tìm lỗi.** Tìm kiếm tên hoạt động ở máy lập trình viên (SQLite), lên máy chủ PostgreSQL thì
   gõ chữ thường không ra kết quả. Vì sao?
9. Chọn hệ: (a) phần mềm máy tính lưu cài đặt; (b) hệ thống đặt hàng 20 máy chủ ứng dụng.
10. "Học SQLite trước là phí công vì đi làm dùng PostgreSQL." Bạn trả lời thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Trong một file cạnh chương trình; trong máy chủ riêng, kết nối qua mạng.
2. SQLite cho một nơi ghi tại một thời điểm; PostgreSQL và MySQL cho nhiều nơi ghi vào các dòng
   khác nhau.
3. Image là gói đóng sẵn; container là một bản đang chạy từ image đó.
4. `latest` thay đổi theo thời gian; ghi rõ bản thì mọi máy giống nhau.
5. SQLite lưu luôn chữ; PostgreSQL báo lỗi. Tạo bảng với `STRICT`.
6. SQLite: `INTEGER PRIMARY KEY`; PostgreSQL:
   `INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY`; MySQL: `INTEGER AUTO_INCREMENT PRIMARY KEY`.
7. Dùng nháy đơn: `'Lan'`. Nháy kép là tên cột.
8. `LIKE` của SQLite không phân biệt hoa thường với chữ cái a–z, PostgreSQL thì có. Dùng `ILIKE`
   và kiểm tra trên PostgreSQL từ đầu.
9. (a) SQLite: một file, không cần máy chủ. (b) PostgreSQL hoặc MySQL: nhiều nơi cùng ghi.
10. Phần lõi giống nhau và dùng lại được; chỉ cần nhớ các chỗ khác ở mục 3.

</details>
