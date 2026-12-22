# Quiz: Migration

Trả lời mà không mở lại bài.

1. Nêu hai vấn đề khi sửa lược đồ bằng tay trên máy chủ.
2. Phần `up` và `down` của một migration dùng để làm gì?
3. Vì sao số phiên bản phải được ghi trong **cùng giao dịch** với thay đổi lược đồ? Mô tả tình
   huống xấu nếu ghi riêng.
4. Viết `down` cho migration sau. Thứ tự hai lệnh có quan trọng không?

   ```sql
   ALTER TABLE products ADD COLUMN sku TEXT;
   CREATE UNIQUE INDEX idx_products_sku ON products (sku);
   ```

5. Lệnh này lỗi trên bảng đang có dữ liệu. Vì sao? Nêu hai cách sửa.

   ```sql
   ALTER TABLE users ADD COLUMN country TEXT NOT NULL;
   ```

6. Đồng nghiệp phát hiện `005_add_status.up.sql`, đã chạy trên máy chủ tuần trước, thiếu một
   index. Bạn ấy định mở file 005 ra thêm vào. Khuyên thế nào?
7. Sắp xếp các bước đổi cột `price` thành `unit_price` không gây gián đoạn: xóa `price`; thêm
   `unit_price`; triển khai code dùng `unit_price`; chép dữ liệu sang.
8. "Có `down` rồi nên xóa cột lúc nào cũng an toàn." Câu này sai ở đâu?
9. Một migration có ba lệnh `ALTER TABLE`, lệnh thứ ba lỗi. Kết quả trên PostgreSQL và trên MySQL
   khác nhau thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Các máy khác không có thay đổi đó; không có lịch sử nên không biết mỗi nơi ở trạng thái nào;
   không có đường lùi.
2. `up` áp dụng thay đổi, `down` đảo ngược cấu trúc về trước đó.
3. Nếu máy dừng giữa hai việc, lược đồ đã đổi mà phiên bản chưa tăng. Lần sau công cụ chạy lại
   file đó và lỗi vì cột đã tồn tại.
4. `DROP INDEX idx_products_sku;` rồi `ALTER TABLE products DROP COLUMN sku;`. Có: SQLite không
   cho xóa cột còn index dùng tới. Làm ngược thứ tự `up` là cách an toàn trên mọi hệ.
5. Hàng cũ không có giá trị cho cột mới. Thêm `DEFAULT`, hoặc thêm cột cho phép `NULL`, điền dữ
   liệu rồi siết ràng buộc.
6. Không sửa file 005, vì máy chủ sẽ không chạy lại nó. Viết `006_add_status_index`.
7. Thêm `unit_price`; chép dữ liệu sang; triển khai code dùng `unit_price`; xóa `price`. Trong
   lúc chuyển, code phải ghi cả hai cột để dữ liệu mới không bị thiếu.
8. `down` chỉ tạo lại cột rỗng. Dữ liệu trong cột đã mất nếu không sao lưu.
9. PostgreSQL hủy được cả ba nếu chúng nằm trong một giao dịch. MySQL đã tự chốt hai lệnh đầu nên
   lược đồ dở dang.

</details>
