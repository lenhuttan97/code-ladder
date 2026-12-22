# Quiz: Thiết kế lược đồ

Trả lời mà không mở lại bài.

1. Hai câu hỏi nào giúp phân biệt quan hệ 1-n với n-n? Vì sao hỏi một câu là chưa đủ?
2. Một phòng ban có nhiều nhân viên, mỗi nhân viên thuộc một phòng ban. Khóa ngoại nằm ở
   bảng nào? Giải thích điều gì hỏng nếu đặt ở bảng còn lại.
3. Vì sao không thể biểu diễn quan hệ n-n chỉ bằng hai bảng thực thể với các cột thường?
4. Sách và tác giả: một cuốn có nhiều tác giả, một tác giả viết nhiều cuốn. Viết
   `CREATE TABLE` cho bảng nối, gồm cả khóa chính.
5. Điểm cuối khóa của học viên nên là cột của `students`, `courses` hay `enrollments`?
   Vì sao?
6. Một bạn chọn email làm khóa chính của `users` với lý do "email đã duy nhất rồi". Việc
   gì xảy ra khi người dùng đổi email? Nên làm thế nào?
7. Đoạn sau chạy trên một kết nối SQLite mới. Lệnh `INSERT` có báo lỗi không? Vì sao?

   ```sql
   CREATE TABLE teachers (id INTEGER PRIMARY KEY);
   CREATE TABLE courses (id INTEGER PRIMARY KEY, teacher_id INTEGER REFERENCES teachers (id));
   INSERT INTO courses VALUES (1, 42);
   ```

8. Tìm lỗi thiết kế và sửa:

   ```sql
   CREATE TABLE orders (id INTEGER PRIMARY KEY, product_ids TEXT);
   INSERT INTO orders VALUES (1, '3,7,12');
   ```

9. Bảng `likes (user_id, post_id)` không có khóa chính. Số lượt thích hiển thị có thể sai
   thế nào? Một thay đổi nào chặn được lỗi này?

<details><summary>Đáp án gợi ý</summary>

1. "Một A có nhiều B không?" và "một B có nhiều A không?". Một chiều trả lời "có" vẫn còn
   hai khả năng: 1-n hoặc n-n.
2. Ở `employees` (`department_id`), phía "nhiều". Đặt ở `departments` thì mỗi phòng chỉ
   trỏ tới được một nhân viên.
3. Mỗi ô chỉ chứa một giá trị, trong khi cả hai phía đều cần trỏ tới nhiều hàng. Sai lầm
   hay gặp: thêm cột `course_1`, `course_2`, `course_3`.
4. `CREATE TABLE book_authors (book_id INTEGER NOT NULL REFERENCES books (id), author_id
   INTEGER NOT NULL REFERENCES authors (id), PRIMARY KEY (book_id, author_id));`
5. `enrollments`, vì điểm thuộc về cặp học viên và khóa học. Đặt ở `students` thì mỗi
   người chỉ có một điểm cho mọi khóa.
6. Mọi bảng có khóa ngoại trỏ tới email phải đổi theo. Dùng `id` làm khóa chính và đặt
   `UNIQUE` cho email.
7. Không báo lỗi: SQLite mặc định tắt kiểm tra khóa ngoại. Phải chạy
   `PRAGMA foreign_keys = ON` trên kết nối đó. Câu trả lời sai hay gặp: "có, vì đã khai
   báo `REFERENCES`".
8. Danh sách id nằm trong một chuỗi, nên không có khóa ngoại và tìm sản phẩm `2` sẽ khớp
   nhầm `12`. Tách bảng `order_items (order_id, product_id, quantity)`.
9. Một người thích cùng bài nhiều lần sẽ được đếm nhiều lần. Thêm
   `PRIMARY KEY (user_id, post_id)`.

</details>
