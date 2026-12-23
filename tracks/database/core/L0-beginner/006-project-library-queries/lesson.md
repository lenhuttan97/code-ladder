---
title: "Mini-project: tra cứu thư viện sách"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/005-order-by-limit
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # SELECT, WHERE, ORDER BY, LIMIT
  - https://sqlite.org/datatype3.html  # thứ tự so sánh giữa số và chữ
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi một câu hỏi tiếng Việt thành truy vấn theo bốn bước cố định.
2. Trả lời 5 câu hỏi của hiệu sách trên một bảng 8 cuốn.
3. Kiểm tra kết quả bằng cách đối chiếu với dữ liệu, không chỉ nhìn xem có lỗi không.

# Giải thích

Bài 003–005 dạy từng mảnh của `SELECT`. Mini-project này không có cú pháp mới. Cái
mới là tự quyết định dùng mảnh nào, vì ngoài đời không ai hỏi "hãy viết `WHERE`".

## 1. Năm câu hỏi

Bạn phụ quản lý hiệu sách ở bài 004. Chủ hiệu hỏi:

1. Sách loại Tin học có những cuốn nào?
2. Ba cuốn đắt nhất là gì?
3. Cuốn nào chưa có năm xuất bản, của ai, để tôi hỏi lại?
4. Liệt kê sách của Nguyễn Văn A và sách Khoa học.
5. Khách có từ 70 đến 100 nghìn thì mua được cuốn nào, rẻ xếp trước?

## 2. Bốn bước

Với mỗi câu, trả lời lần lượt:

| Bước | Tự hỏi | Phần của truy vấn |
|---|---|---|
| 1 | Người hỏi cần thấy những cột nào? | `SELECT` |
| 2 | Giữ những hàng nào? | `WHERE` |
| 3 | Có cần thứ tự không? Chữ "nhất", "trước", "mới" là dấu hiệu | `ORDER BY` |
| 4 | Cần bao nhiêu hàng? | `LIMIT` |

Bước nào trả lời "không cần" thì bỏ phần đó. `FROM` luôn là `books` vì chỉ có một
bảng.

## 3. Kiểm tra kết quả

Truy vấn chạy được chưa chắc đã đúng. Bảng chỉ có 8 cuốn, nên hãy tự tìm câu trả lời
bằng mắt trước, rồi so với kết quả. Khi làm với bảng lớn, bạn cũng thử trên một phần
dữ liệu nhỏ như vậy.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

Dữ liệu (giống bài 004 và 005):

```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    price INTEGER,
    category TEXT,
    published_year INTEGER
);
INSERT INTO books VALUES (1, 'Lập trình Python', 'Nguyễn Văn A', 120000, 'Tin học', 2021);
INSERT INTO books VALUES (2, 'Cơ sở dữ liệu', 'Trần Thị B', 95000, 'Tin học', 2020);
INSERT INTO books VALUES (3, 'Tôi thấy hoa vàng trên cỏ xanh', 'Nguyễn Nhật Ánh', 85000, 'Văn học', 2010);
INSERT INTO books VALUES (4, 'Dế Mèn phiêu lưu ký', 'Tô Hoài', 60000, 'Văn học', NULL);
INSERT INTO books VALUES (5, 'Hóa học cơ bản', 'Lê Văn C', 110000, 'Khoa học', 2019);
INSERT INTO books VALUES (6, 'Văn học thế giới', 'Nguyễn Văn A', 70000, 'Văn học', 2015);
INSERT INTO books VALUES (7, 'Python nâng cao', 'Nguyễn Văn A', 150000, 'Tin học', 2022);
INSERT INTO books VALUES (8, NULL, 'Lê Văn C', 50000, 'Khoa học', 2018);
```

**Câu 1: sách loại Tin học có những cuốn nào?**

- Cột: mã, tên, giá là đủ để giới thiệu.
- Hàng: loại đúng bằng Tin học.
- Thứ tự, số lượng: không nhắc tới.

```sql
SELECT id, title, price FROM books WHERE category = 'Tin học';
```

```text
1 | Lập trình Python | 120000
2 | Cơ sở dữ liệu | 95000
7 | Python nâng cao | 150000
```

Đối chiếu: trong dữ liệu, các dòng ghi `'Tin học'` là 1, 2, 7. Đúng.

**Câu 2: ba cuốn đắt nhất?**

- Cột: mã, tên, giá.
- Hàng: xét mọi cuốn, không có `WHERE`.
- Thứ tự: "đắt nhất" là giá giảm dần.
- Số lượng: 3.

```sql
SELECT id, title, price FROM books ORDER BY price DESC LIMIT 3;
```

```text
7 | Python nâng cao | 150000
1 | Lập trình Python | 120000
5 | Hóa học cơ bản | 110000
```

Đối chiếu: các giá trên 100 nghìn là 150, 120, 110. Đúng.

## Cùng làm (We Do): `we_do.sql`

Đến lượt câu 3, 4, 5. Kết quả cần đạt:

```text
-- SELECT id, author FROM books WHERE published_year IS NULL
4 | Tô Hoài
-- SELECT id, title FROM books WHERE author = 'Nguyễn Văn A' OR category = 'Khoa học'
1 | Lập trình Python
5 | Hóa học cơ bản
6 | Văn học thế giới
7 | Python nâng cao
8 | NULL
-- SELECT id, title, price FROM books WHERE price >= 70000 AND price <= 100000 ORDER BY price
6 | Văn học thế giới | 70000
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000
2 | Cơ sở dữ liệu | 95000
```

Chép `demo.sql` sang file mới, thay hai câu `SELECT` bằng khung dưới đây rồi điền.
Gợi ý: câu 4 có chữ "và", nhưng một cuốn có cần thỏa cả hai điều kiện không? Câu 5 có
tính đúng 70 nghìn không?

```sql
SELECT id, ____ FROM books WHERE ____;
SELECT id, title FROM books WHERE ____ ____ ____;
SELECT id, title, price FROM books WHERE ____ AND ____ ____;
```

Đáp án (cuối file `we_do.sql`):

```sql
SELECT id, author FROM books WHERE published_year IS NULL;
SELECT id, title FROM books WHERE author = 'Nguyễn Văn A' OR category = 'Khoa học';
SELECT id, title, price FROM books WHERE price >= 70000 AND price <= 100000 ORDER BY price;
```

Câu 4 có 5 cuốn: ba cuốn của Nguyễn Văn A (1, 6, 7) và hai cuốn Khoa học (5, 8). Cuốn
8 hiện `NULL` vì chưa có tên, không phải vì truy vấn sai.

## Tự làm (You Do)

Chủ hiệu hỏi thêm bốn câu. Lần này không có khung. Đáp án nằm trong `code/` và được
`run.sh` kiểm tra.

1. `you_do_1.sql`: sách của Lê Văn C dưới 100 nghìn (`id`, `title`, `price`). Kết
   quả: mã 8.
2. `you_do_2.sql`: hai cuốn mới xuất bản nhất (`id`, `title`, `published_year`). Kết
   quả: mã 7, 1.
3. `you_do_3.sql`: sách có chữ "học" trong tên nhưng không thuộc loại Khoa học (`id`,
   `title`). Kết quả: mã 6.
4. `you_do_4.sql`: những tác giả nào có sách dưới 90 nghìn? Mỗi người một lần, xếp
   theo tên. Kết quả: 4 người.

# Lỗi hay gặp

Ba truy vấn dưới đây đều chạy không báo lỗi. Chỉ bước đối chiếu mới phát hiện được.

## 1. Dịch chữ "và" thành `AND`

Sai (`broken_and_same_column.sql`), định lấy sách Tin học và sách Khoa học:

```sql
SELECT id, title FROM books WHERE category = 'Tin học' AND category = 'Khoa học';
```

Kết quả thật, không có hàng nào:

```text
-- SELECT id, title FROM books WHERE category = 'Tin học' AND category = 'Khoa học'
```

Vì sao: `AND` đòi một cuốn sách vừa là Tin học vừa là Khoa học. Mỗi cuốn chỉ ghi một
loại. Cách sửa: `category IN ('Tin học', 'Khoa học')`.

## 2. Lấy "top 3" mà quên sắp xếp

Sai (`broken_limit_only.sql`), định lấy ba cuốn đắt nhất:

```sql
SELECT id, title, price FROM books LIMIT 3;
```

Kết quả thật:

```text
-- SELECT id, title, price FROM books LIMIT 3
1 | Lập trình Python | 120000
2 | Cơ sở dữ liệu | 95000
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000
```

Vì sao: không có `ORDER BY` thì `LIMIT` lấy 3 hàng gặp trước. Cuốn 150 nghìn không có
mặt. Cách sửa: thêm `ORDER BY price DESC` trước `LIMIT`.

## 3. So số với chữ

Sai (`broken_number_as_text.sql`), định tìm sách trên 100 nghìn:

```sql
SELECT id, title, price FROM books WHERE price > '100000đ';
```

Kết quả thật, không có hàng nào:

```text
-- SELECT id, title, price FROM books WHERE price > '100000đ'
```

Vì sao: `'100000đ'` là chữ và không chuyển thành số được. SQLite xếp mọi số nhỏ hơn
mọi chữ nên không giá nào "lớn hơn" nó. Cách sửa: viết số trần, `price > 100000`.

# Tóm tắt

- Đổi câu hỏi thành truy vấn theo bốn bước: cột, hàng, thứ tự, số lượng.
- "Nhất" cần `ORDER BY` kèm `LIMIT`.
- Chữ "và" trong câu hỏi có khi là `OR` hoặc `IN`; hãy hỏi một hàng có thể thỏa cả
  hai không.
- Chạy không lỗi chưa phải là đúng; đối chiếu với dữ liệu.

Bạn đã học xong bậc L0. Bài tiếp theo, mở đầu bậc L1: `007-insert` — thêm một và
nhiều bản ghi.
