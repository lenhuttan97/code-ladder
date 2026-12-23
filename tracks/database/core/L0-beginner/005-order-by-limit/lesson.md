---
title: "Sắp xếp và giới hạn"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/004-where-filtering
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # ORDER BY, LIMIT, OFFSET, vị trí của NULL
  - https://www.postgresql.org/docs/current/queries-order.html  # PostgreSQL xếp NULL cuối khi tăng dần
  - https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html  # MySQL xếp NULL đầu khi tăng dần
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Sắp xếp kết quả tăng dần, giảm dần, theo một hoặc hai cột.
2. Lấy N hàng đứng đầu bằng `ORDER BY` kèm `LIMIT`.
3. Lấy đúng trang thứ hai, thứ ba bằng `OFFSET`.
4. Đoán được hàng có `NULL` nằm ở đâu khi sắp xếp và loại nó ra khi cần.

# Giải thích

Bài 004 đã lọc được hàng cần lấy. Nhưng khách hay hỏi "ba cuốn rẻ nhất", và trang
bán hàng chỉ hiện mười món mỗi trang. Hai việc đó cần sắp xếp và giới hạn.

## 1. `ORDER BY`

`ORDER BY price` xếp theo giá từ thấp đến cao (tăng dần, `ASC`, là mặc định).
`ORDER BY price DESC` xếp từ cao xuống thấp.

Có thể xếp theo nhiều cột: `ORDER BY category, price DESC` xếp theo loại trước; trong cùng
một loại thì cuốn đắt đứng trên. `DESC` chỉ áp cho cột ngay trước nó.

Không có `ORDER BY` thì CSDL được trả hàng theo thứ tự bất kỳ. Hôm nay thấy đúng
thứ tự thêm vào không có nghĩa là ngày mai vẫn vậy.

## 2. `LIMIT`

`LIMIT 3` lấy nhiều nhất 3 hàng đầu của kết quả. Đi cùng `ORDER BY` thì được "ba
cuốn đắt nhất". Đứng một mình thì chỉ là ba hàng nào đó.

## 3. `OFFSET`

`OFFSET 3` bỏ qua 3 hàng đầu rồi mới bắt đầu lấy. Đây là cách chia trang. Với 3
cuốn mỗi trang:

| Trang | Viết |
|---|---|
| 1 | `LIMIT 3 OFFSET 0` |
| 2 | `LIMIT 3 OFFSET 3` |
| 3 | `LIMIT 3 OFFSET 6` |

Số bỏ qua bằng (số trang − 1) nhân số hàng mỗi trang.

## 4. Thứ tự viết

Các phần luôn theo thứ tự: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`, `OFFSET`.
CSDL cũng lọc trước, sắp xếp sau, rồi mới cắt lấy vài hàng.

# Ví dụ

Dùng lại bảng `books` 8 cuốn của bài 004.

## Ví dụ mẫu (I Do): `demo.sql`

Câu hỏi 1: xếp sách từ rẻ đến đắt.

```sql
SELECT id, title, price FROM books ORDER BY price;
```

```text
8 | NULL | 50000
4 | Dế Mèn phiêu lưu ký | 60000
6 | Văn học thế giới | 70000
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000
2 | Cơ sở dữ liệu | 95000
5 | Hóa học cơ bản | 110000
1 | Lập trình Python | 120000
7 | Python nâng cao | 150000
```

Câu hỏi 2: ba cuốn đắt nhất? "Đắt nhất" là giảm dần, "ba cuốn" là `LIMIT 3`.

```sql
SELECT id, title, price FROM books ORDER BY price DESC LIMIT 3;
```

```text
7 | Python nâng cao | 150000
1 | Lập trình Python | 120000
5 | Hóa học cơ bản | 110000
```

Câu hỏi 3: trang tiếp theo của danh sách đó? Giữ nguyên cách sắp xếp, bỏ qua 3 cuốn
đã xem.

```sql
SELECT id, title, price FROM books ORDER BY price DESC LIMIT 3 OFFSET 3;
```

```text
2 | Cơ sở dữ liệu | 95000
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000
6 | Văn học thế giới | 70000
```

Câu hỏi 4: xếp theo loại, trong mỗi loại cuốn đắt đứng trước?

```sql
SELECT id, category, price FROM books ORDER BY category, price DESC;
```

```text
5 | Khoa học | 110000
8 | Khoa học | 50000
7 | Tin học | 150000
1 | Tin học | 120000
2 | Tin học | 95000
3 | Văn học | 85000
6 | Văn học | 70000
4 | Văn học | 60000
```

## Cùng làm (We Do): `we_do.sql`

Hai câu hỏi: (1) cuốn Tin học rẻ nhất; (2) xếp từ rẻ đến đắt, mỗi trang 2 cuốn, cho
xem trang 2. Kết quả cần đạt:

```text
-- SELECT id, title, price FROM books WHERE category = 'Tin học' ORDER BY price LIMIT 1
2 | Cơ sở dữ liệu | 95000
-- SELECT id, title, price FROM books ORDER BY price LIMIT 2 OFFSET 2
6 | Văn học thế giới | 70000
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000
```

Muốn tự chạy, chép `demo.sql` sang file mới, giữ phần `CREATE TABLE` và `INSERT`, xóa
các câu `SELECT` rồi viết câu của bạn vào cuối file. Điền các chỗ `____`. Gợi ý: ở câu 2, đã có mấy cuốn nằm ở
trang 1?

```sql
SELECT id, title, price FROM books ____ category = 'Tin học' ORDER BY ____ LIMIT ____;
SELECT id, title, price FROM books ORDER BY price LIMIT ____ OFFSET ____;
```

Đáp án (cuối file `we_do.sql`):

```sql
SELECT id, title, price FROM books WHERE category = 'Tin học' ORDER BY price LIMIT 1;
SELECT id, title, price FROM books ORDER BY price LIMIT 2 OFFSET 2;
```

## Tự làm (You Do)

Đáp án nằm trong `code/` và được `run.sh` kiểm tra.

1. `you_do_1.sql`: `id`, `title`, `price` của 5 cuốn rẻ nhất.
2. `you_do_2.sql`: `id`, `title`, `price` của sách Văn học, đắt trước rẻ sau. Kết
   quả: mã 3, 6, 4.
3. `you_do_3.sql`: `id`, `author`, `price` xếp theo tên tác giả; cùng tác giả thì cuốn
   rẻ đứng trước.

Ở bài 3, "Trần Thị B" đứng trước "Tô Hoài", khác từ điển tiếng Việt. SQLite so từng
ký tự theo mã số của nó, và chữ có dấu có mã lớn hơn mọi chữ không dấu.

# Lỗi hay gặp

## 1. Hàng `NULL` chen lên đầu

Sai (`broken_order_null.sql`), định tìm 3 cuốn cũ nhất:

```sql
SELECT id, title, published_year FROM books ORDER BY published_year LIMIT 3;
```

Kết quả thật:

```text
-- SELECT id, title, published_year FROM books ORDER BY published_year LIMIT 3
4 | Dế Mèn phiêu lưu ký | NULL
3 | Tôi thấy hoa vàng trên cỏ xanh | 2010
6 | Văn học thế giới | 2015
```

Vì sao: SQLite coi `NULL` nhỏ hơn mọi giá trị nên xếp đầu khi tăng dần. MySQL cũng
vậy; PostgreSQL thì ngược lại, xếp cuối. Cách sửa (`fixed_order_null.sql`): loại hàng
chưa có năm ra.

```sql
SELECT id, title, published_year FROM books WHERE published_year IS NOT NULL ORDER BY published_year LIMIT 3;
```

```text
-- SELECT id, title, published_year FROM books WHERE published_year IS NOT NULL ORDER BY published_year LIMIT 3
3 | Tôi thấy hoa vàng trên cỏ xanh | 2010
6 | Văn học thế giới | 2015
8 | NULL | 2018
```

Nếu vẫn muốn giữ hàng đó nhưng cho xuống cuối, viết `ORDER BY published_year NULLS LAST`.

## 2. Viết `LIMIT` trước `ORDER BY`

Sai (`broken_clause_order.sql`):

```sql
SELECT id, title, price FROM books LIMIT 3 ORDER BY price;
```

Lỗi thật:

```text
-- ERROR: near "ORDER": syntax error
```

Vì sao: `LIMIT` phải đứng sau `ORDER BY`. Cách sửa: `ORDER BY price LIMIT 3`.

## 3. Nhầm `OFFSET` là vị trí bắt đầu

Sai (`misconception_offset.sql`), định lấy từ cuốn rẻ thứ 3:

```sql
SELECT id, title, price FROM books ORDER BY price LIMIT 2 OFFSET 3;
```

Kết quả thật, bắt đầu từ cuốn rẻ thứ 4:

```text
-- SELECT id, title, price FROM books ORDER BY price LIMIT 2 OFFSET 3
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000
2 | Cơ sở dữ liệu | 95000
```

Vì sao: `OFFSET` là số hàng **bỏ qua**. Muốn bắt đầu từ hàng thứ 3 thì bỏ qua 2 hàng.
Cách sửa: `LIMIT 2 OFFSET 2`.

# Tóm tắt

- `ORDER BY column` xếp tăng dần, thêm `DESC` để giảm dần; xếp được theo nhiều cột.
- `LIMIT n` lấy nhiều nhất n hàng; muốn "top N" phải có `ORDER BY`.
- `OFFSET n` bỏ qua n hàng đầu, dùng để chia trang.
- Trong SQLite, `NULL` đứng đầu khi xếp tăng dần.
- Thứ tự viết: `WHERE`, `ORDER BY`, `LIMIT`, `OFFSET`.

Bài tiếp theo: `006-project-library-queries` — dùng mọi thứ đã học để trả lời câu
hỏi của một hiệu sách.
