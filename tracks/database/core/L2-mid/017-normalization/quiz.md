# Quiz: Chuẩn hóa

Trả lời mà không mở lại bài.

1. Kể tên ba loại lỗi do lưu trùng thông tin. Cho mỗi loại một ví dụ với bảng
   `loans (book_title, author, author_country, borrower)`.
2. Giải thích ký hiệu `A → B` bằng lời của bạn.
3. Vì sao bảng có khóa chính một cột không thể vi phạm 2NF?
4. Bảng `grades (student_id, subject_id, subject_name, grade)`, khóa là
   `(student_id, subject_id)`. Cột nào vi phạm, vi phạm dạng chuẩn nào? Tách bảng ra sao?
5. Bảng `cars (id, model, brand, brand_country)`: viết chuỗi phụ thuộc dẫn tới vi phạm 3NF.
6. Đồng nghiệp muốn xóa cột `order_items.unit_price` vì "giá đã có trong `products`".
   Hậu quả là gì?
7. Đoán kết quả:

   ```sql
   CREATE TABLE t (emp TEXT, dept TEXT, floor INTEGER);
   INSERT INTO t VALUES ('An', 'IT', 3), ('Chi', 'IT', 3);
   UPDATE t SET floor = 5 WHERE emp = 'An';
   SELECT COUNT(DISTINCT floor) FROM t WHERE dept = 'IT';
   ```

8. Một bảng có `email1`, `email2`, `email3`. Bảng này vướng điều gì ở 1NF dù mỗi ô chỉ có
   một giá trị? Nêu hai bất tiện khi truy vấn hoặc mở rộng.
9. Trang chủ cần số bình luận của 50 bài và phép đếm đang chậm. Nêu các bước nên thử trước
   khi lưu sẵn `comment_count`, và việc phải làm thêm nếu lưu sẵn.

<details><summary>Đáp án gợi ý</summary>

1. Cập nhật: đổi quốc gia của tác giả ở một hàng, hàng khác còn giá trị cũ. Thêm: chưa ai
   mượn thì không ghi được sách mới. Xóa: xóa lượt mượn cuối là mất thông tin sách.
2. Biết giá trị của A thì xác định được đúng một giá trị của B.
3. 2NF cấm phụ thuộc vào **một phần** của khóa, mà khóa một cột không có phần nhỏ hơn.
4. `subject_name` chỉ phụ thuộc vào `subject_id`, vi phạm 2NF. Tách
   `subjects (id, name)` và giữ `grades (student_id, subject_id, grade)`.
5. `id → model → brand → brand_country` (giả sử mỗi mẫu xe thuộc một hãng).
6. Khi giá sản phẩm đổi, tổng tiền của mọi đơn cũ đổi theo. Giá lúc bán và giá hiện tại là
   hai sự thật khác nhau.
7. `2`: phòng IT có hai tầng khác nhau, chính là lỗi cập nhật.
8. Đó là nhóm cột lặp. Tìm một email phải `OR` ba cột; người có email thứ tư phải thêm cột.
9. Đo truy vấn, thêm index, viết lại truy vấn để đếm một lần cho 50 bài. Nếu lưu sẵn, mọi
   chỗ thêm hoặc xóa bình luận phải cập nhật con số trong cùng một giao dịch.

</details>
