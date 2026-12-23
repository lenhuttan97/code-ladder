# Quiz: Lọc với WHERE

Các câu dùng bảng `books` (`id`, `title`, `author`, `price`, `category`,
`published_year`) của bài.

1. Viết truy vấn lấy tên các cuốn sách giá đúng 85000.
2. Khách hỏi: "Có sách Tin học và sách Văn học nào không?". Điều kiện dùng `AND` hay
   `OR`? Vì sao?
3. Viết lại bằng `IN`: `category = 'Tin học' OR category = 'Văn học' OR category = 'Khoa học'`.
4. Viết mẫu `LIKE` cho: tên bắt đầu bằng "Cơ"; tên kết thúc bằng "bản"; tên có chữ
   "dữ" ở bất kỳ đâu.
5. Vì sao `WHERE published_year = NULL` không trả về hàng nào dù có sách thiếu năm?
6. **Đoán output.** Với dữ liệu trong bài, truy vấn này trả về mã nào?
   ```sql
   SELECT id FROM books WHERE category = 'Khoa học' AND price > 100000;
   ```
7. **Tìm lỗi.** Bạn muốn tìm sách của Lê Văn C hoặc Tô Hoài, giá dưới 100 nghìn,
   nhưng kết quả có cuốn 110 nghìn. Sửa thế nào?
   ```sql
   SELECT * FROM books WHERE author = 'Lê Văn C' OR author = 'Tô Hoài' AND price < 100000;
   ```
8. **Tìm lỗi.** `SELECT * FROM books WHERE title LIKE 'Python';` không ra cuốn nào.
   Vì sao?
9. **Trắc nghiệm.** Không có cuốn nào giá 1. `SELECT * FROM books WHERE price = 1;` cho:
   A. Báo lỗi.
   B. Kết quả rỗng.
   C. Toàn bộ bảng.
10. Cuốn số 4 có `published_year` là `NULL`. Truy vấn `WHERE published_year <> 2021` có
    trả về cuốn này không? Vì sao?

<details>
<summary>Đáp án gợi ý</summary>

1. `SELECT title FROM books WHERE price = 85000;`.
2. `OR` (hoặc `IN`). Một cuốn chỉ có một loại nên `category = 'Tin học' AND category =
   'Văn học'` không bao giờ đúng. Đáp án sai thường gặp: `AND`, vì câu hỏi có chữ
   "và".
3. `category IN ('Tin học', 'Văn học', 'Khoa học')`.
4. `'Cơ%'`; `'%bản'`; `'%dữ%'`.
5. So với `NULL` cho kết quả "chưa biết", và `WHERE` chỉ giữ hàng chắc chắn đúng.
   Dùng `IS NULL`.
6. Mã 5.
7. `AND` xét trước `OR` nên điều kiện giá chỉ áp cho Tô Hoài. Sửa:
   `(author = 'Lê Văn C' OR author = 'Tô Hoài') AND price < 100000`.
8. Không có `%` nên cả tên sách phải đúng bằng "Python". Dùng `'%Python%'`.
9. B. Không tìm thấy không phải là lỗi.
10. Không. `NULL <> 2021` cũng là "chưa biết". Muốn lấy cả nó thì thêm
    `OR published_year IS NULL`. Đáp án sai thường gặp: có.

</details>
