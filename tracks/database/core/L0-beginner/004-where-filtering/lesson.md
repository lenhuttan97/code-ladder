---
title: "Lọc với WHERE"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/003-select-basics
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_expr.html  # so sánh, AND/OR, LIKE, IN, IS NULL
  - https://www.postgresql.org/docs/current/functions-matching.html  # LIKE phân biệt hoa thường, ILIKE thì không
  - https://dev.mysql.com/doc/refman/8.4/en/case-sensitivity.html  # MySQL mặc định so chuỗi không phân biệt hoa thường
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Lọc hàng bằng `WHERE` với `=`, `<>`, `<`, `>`, `<=`, `>=`.
2. Ghép điều kiện bằng `AND`, `OR` và đặt ngoặc đúng chỗ.
3. Tìm theo danh sách bằng `IN`, tìm theo một phần chữ bằng `LIKE`.
4. Tìm hàng thiếu giá trị bằng `IS NULL` và giải thích vì sao `= NULL` không ra gì.

# Giải thích

Bài 003 chọn **cột**. Bài này chọn **hàng**. Một cửa hàng có mười nghìn cuốn sách;
khách chỉ hỏi "sách tin học dưới 100 nghìn". `WHERE` trả lời loại câu hỏi đó.

## 1. `WHERE` và so sánh

`WHERE` đứng sau `FROM`. SQLite xét điều kiện cho từng hàng và chỉ giữ hàng nào đúng.

- Bằng là `=` (một dấu), khác là `<>`.
- Chữ nằm trong nháy đơn: `category = 'Tin học'`. Số thì không: `price > 100000`.

## 2. `AND`, `OR`

- `AND`: mọi điều kiện đều phải đúng, nên kết quả thường ít đi.
- `OR`: chỉ cần một điều kiện đúng, nên kết quả thường nhiều lên.

Khi trộn cả hai, `AND` được xét trước `OR`, giống nhân trước cộng. Hãy đặt ngoặc để
nói rõ ý mình.

## 3. `IN` và `LIKE`

- `category IN ('Tin học', 'Khoa học')` là cách viết gọn của hai phép `=` nối bằng `OR`.
- `title LIKE '%python%'` tìm theo mẫu. Dấu `%` thay cho đoạn chữ bất kỳ, kể cả
  không có chữ nào. `'Python%'` là bắt đầu bằng Python, `'%Python'` là kết thúc bằng
  Python.

## 4. `IS NULL`

`NULL` là "chưa biết" (bài 002). So một thứ chưa biết với bất cứ gì, kể cả với một
thứ chưa biết khác, thì câu trả lời cũng là chưa biết. `WHERE` chỉ giữ hàng chắc
chắn đúng, nên `= NULL` không bao giờ giữ hàng nào. Muốn tìm hàng thiếu giá trị, dùng
`IS NULL`; ngược lại là `IS NOT NULL`.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

Dữ liệu của một hiệu sách, dùng cho cả bài này và hai bài sau:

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

Cuốn số 4 chưa rõ năm xuất bản, cuốn số 8 chưa có tên.

Câu hỏi 1: cuốn nào trên 100 nghìn?

```sql
SELECT id, title, price FROM books WHERE price > 100000;
```

```text
1 | Lập trình Python | 120000
5 | Hóa học cơ bản | 110000
7 | Python nâng cao | 150000
```

Câu hỏi 2: sách Văn học dưới 80 nghìn? Có hai yêu cầu và phải đủ cả hai, nên dùng
`AND`.

```sql
SELECT id, title, price FROM books WHERE category = 'Văn học' AND price < 80000;
```

```text
4 | Dế Mèn phiêu lưu ký | 60000
6 | Văn học thế giới | 70000
```

Câu hỏi 3: sách của Nguyễn Văn A, và cả sách Khoa học? Câu tiếng Việt có chữ "và",
nhưng một cuốn chỉ cần thuộc một trong hai nhóm là được lấy, nên phải dùng `OR`.

```sql
SELECT id, title, author, category FROM books WHERE author = 'Nguyễn Văn A' OR category = 'Khoa học';
```

```text
1 | Lập trình Python | Nguyễn Văn A | Tin học
5 | Hóa học cơ bản | Lê Văn C | Khoa học
6 | Văn học thế giới | Nguyễn Văn A | Văn học
7 | Python nâng cao | Nguyễn Văn A | Tin học
8 | NULL | Lê Văn C | Khoa học
```

Câu hỏi 4: sách Tin học hoặc Khoa học? Hai giá trị của cùng một cột, `IN` gọn hơn
`OR`.

```sql
SELECT id, title, category FROM books WHERE category IN ('Tin học', 'Khoa học');
```

```text
1 | Lập trình Python | Tin học
2 | Cơ sở dữ liệu | Tin học
5 | Hóa học cơ bản | Khoa học
7 | Python nâng cao | Tin học
8 | NULL | Khoa học
```

Câu hỏi 5: cuốn nào có chữ "python" trong tên?

```sql
SELECT id, title FROM books WHERE title LIKE '%python%';
```

```text
1 | Lập trình Python
7 | Python nâng cao
```

Dữ liệu ghi `Python` viết hoa mà vẫn tìm ra, lý do ở mục "Lỗi hay gặp" số 3.

Câu hỏi 6: cuốn nào chưa có năm xuất bản?

```sql
SELECT id, title FROM books WHERE published_year IS NULL;
```

```text
4 | Dế Mèn phiêu lưu ký
```

## Cùng làm (We Do): `we_do.sql`

Ba câu hỏi trên cùng dữ liệu: (1) sách Tin học giá không quá 120 nghìn; (2) sách có
chữ "học" trong tên; (3) cuốn nào chưa có tên, của tác giả nào. Kết quả cần đạt:

```text
-- SELECT id, title, price FROM books WHERE category = 'Tin học' AND price <= 120000
1 | Lập trình Python | 120000
2 | Cơ sở dữ liệu | 95000
-- SELECT id, title FROM books WHERE title LIKE '%học%'
5 | Hóa học cơ bản
6 | Văn học thế giới
-- SELECT id, author FROM books WHERE title IS NULL
8 | Lê Văn C
```

Muốn tự chạy, chép `demo.sql` sang file mới, giữ phần `CREATE TABLE` và `INSERT`, xóa
các câu `SELECT` rồi viết câu của bạn vào cuối file. Điền các chỗ `____`. Gợi ý: "không quá 120 nghìn" có tính
cuốn đúng 120 nghìn không?

```sql
SELECT id, title, price FROM books WHERE category = ____ ____ price ____ 120000;
SELECT id, title FROM books WHERE title ____ ____;
SELECT id, author FROM books WHERE title ____;
```

Đáp án (cuối file `we_do.sql`):

```sql
SELECT id, title, price FROM books WHERE category = 'Tin học' AND price <= 120000;
SELECT id, title FROM books WHERE title LIKE '%học%';
SELECT id, author FROM books WHERE title IS NULL;
```

Câu 1 thiếu cuốn "Lập trình Python" nghĩa là bạn dùng `<`.

## Tự làm (You Do)

Đáp án nằm trong `code/` và được `run.sh` kiểm tra.

1. `you_do_1.sql`: mọi cột của sách do Tô Hoài viết.
2. `you_do_2.sql`: `id`, `title`, `published_year` của sách xuất bản từ 2015 đến
   2020, tính cả hai năm đó. Kết quả: 4 cuốn, mã 2, 5, 6, 8.
3. `you_do_3.sql`: `id`, `title`, `category` của sách không phải Tin học và đã có tên.
   Kết quả: 4 cuốn, mã 3, 4, 5, 6.
4. `you_do_4.sql`: `id`, `title` của sách có tên bắt đầu bằng "Python". Kết quả: 1
   cuốn, mã 7.

# Lỗi hay gặp

Cả ba lỗi dưới đây đều không có thông báo. SQLite chạy bình thường và trả về kết quả
khác điều bạn cần.

## 1. Dùng `= NULL`

Sai (`broken_equals_null.sql`):

```sql
SELECT id, title FROM books WHERE published_year = NULL;
```

Kết quả thật: chỉ có dòng câu lệnh, không có hàng nào.

```text
-- SELECT id, title FROM books WHERE published_year = NULL
```

Vì sao: so với `NULL` luôn cho "chưa biết", nên không hàng nào được giữ. Cách sửa:
`WHERE published_year IS NULL`.

## 2. Trộn `AND` với `OR` mà không có ngoặc

Sai (`broken_and_or.sql`), định tìm sách Tin học hoặc Văn học, dưới 80 nghìn:

```sql
SELECT id, title, category, price FROM books WHERE category = 'Tin học' OR category = 'Văn học' AND price < 80000;
```

Kết quả thật, có cả sách 150 nghìn:

```text
-- SELECT id, title, category, price FROM books WHERE category = 'Tin học' OR category = 'Văn học' AND price < 80000
1 | Lập trình Python | Tin học | 120000
2 | Cơ sở dữ liệu | Tin học | 95000
4 | Dế Mèn phiêu lưu ký | Văn học | 60000
6 | Văn học thế giới | Văn học | 70000
7 | Python nâng cao | Tin học | 150000
```

Vì sao: `AND` xét trước, nên câu trên nghĩa là "mọi sách Tin học, hoặc sách Văn học
dưới 80 nghìn". Cách sửa (`fixed_and_or.sql`): đặt ngoặc quanh phần `OR`.

```sql
SELECT id, title, category, price FROM books WHERE (category = 'Tin học' OR category = 'Văn học') AND price < 80000;
```

```text
-- SELECT id, title, category, price FROM books WHERE (category = 'Tin học' OR category = 'Văn học') AND price < 80000
4 | Dế Mèn phiêu lưu ký | Văn học | 60000
6 | Văn học thế giới | Văn học | 70000
```

## 3. Quên dấu `%` trong `LIKE`

Sai (câu thứ nhất và thứ hai trong `misconception_like.sql`):

```sql
SELECT id, title FROM books WHERE title = 'python';
SELECT id, title FROM books WHERE title LIKE 'python';
SELECT id, title FROM books WHERE title LIKE '%python%';
```

Kết quả thật:

```text
-- SELECT id, title FROM books WHERE title = 'python'
-- SELECT id, title FROM books WHERE title LIKE 'python'
-- SELECT id, title FROM books WHERE title LIKE '%python%'
1 | Lập trình Python
7 | Python nâng cao
```

Vì sao: không có `%`, `LIKE 'python'` đòi cả tên sách đúng bằng "python". Cách sửa:
thêm `%` ở hai đầu.

Về chữ hoa và chữ thường: trong SQLite, `LIKE` coi `P` và `p` như nhau nhưng chỉ với
chữ cái không dấu, nên `LIKE '%HỌC%'` không tìm ra "học". `LIKE` của PostgreSQL phân
biệt hoa thường, muốn bỏ qua thì dùng `ILIKE`. MySQL mặc định không phân biệt.

# Tóm tắt

- `WHERE` giữ lại những hàng thỏa điều kiện.
- `AND` cần đủ mọi điều kiện, `OR` cần một; trộn hai thứ thì đặt ngoặc.
- `IN (...)` so với một danh sách; `LIKE` với `%` tìm một phần chữ.
- Tìm giá trị thiếu bằng `IS NULL`, không dùng `= NULL`.

Bài tiếp theo: `005-order-by-limit` — sắp xếp kết quả và chỉ lấy vài hàng đầu.
