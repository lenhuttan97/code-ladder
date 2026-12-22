---
title: "Truy vấn con trong WHERE, FROM và EXISTS"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/011-group-by-aggregate
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_expr.html  # truy vấn con vô hướng, IN, EXISTS
  - https://www.postgresql.org/docs/current/functions-subquery.html  # EXISTS, IN, NOT IN và NULL
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. So từng dòng với một con số tính từ cả bảng, như giá trung bình.
2. Lọc theo danh sách lấy từ truy vấn khác bằng `IN` và `EXISTS`.
3. Dùng kết quả một truy vấn như một bảng tạm trong `FROM`.
4. Giải thích vì sao `NOT IN` hỏng khi danh sách có `NULL`.

# Giải thích

"Sản phẩm nào đắt hơn mức trung bình?" Phải biết trung bình trước rồi mới lọc được. Chạy hai
truy vấn và chép con số bằng tay thì mai dữ liệu đổi là sai. **Truy vấn con** (subquery) là
một `SELECT` trong ngoặc, nằm bên trong câu lệnh khác.

## 1. Truy vấn con trả về một giá trị

```sql
SELECT name FROM products WHERE price > (SELECT AVG(price) FROM products);
```

Phần trong ngoặc ra một con số, rồi dùng như viết số vào đó. Nó phải trả về một cột và tối
đa một dòng.

## 2. `IN`: trả về một danh sách

`WHERE id IN (SELECT product_id FROM order_items)` giữ các dòng có `id` nằm trong danh sách.
Khác với `JOIN`: sản phẩm bán 10 lần vẫn chỉ hiện một dòng.

## 3. `EXISTS`: có ít nhất một dòng không

`EXISTS (SELECT 1 FROM ... WHERE ...)` đúng khi truy vấn con có ít nhất một dòng. Bên trong
thường nhắc tới dòng của truy vấn ngoài (`i.product_id = p.id`), nên có thể hình dung nó được
hỏi lại cho từng dòng ngoài. Viết `SELECT 1` vì chỉ cần biết có hay không.

`NOT EXISTS` là cách an toàn để tìm "không có": sản phẩm chưa bán, khách chưa mua.

## 4. Trong `FROM`: một bảng tạm

Khi cần gộp hai lần, ví dụ trung bình của các tổng, đặt lần gộp thứ nhất trong `FROM` và đặt
tên cho nó: `FROM (SELECT ... GROUP BY ...) AS totals`.

# Ví dụ

Mỗi ví dụ chạy sau `code/setup.sql`. `products`: Bút (1) 5000, Vở (2) 12000, Cặp (3) 250000,
Thước (4) 8000. `order_items (order_id, product_id, quantity)`: đơn 1 có 2 Bút và 1 Cặp; đơn 2
có 5 Bút; đơn 3 có 3 Vở.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products);

SELECT name
FROM products
WHERE id IN (SELECT product_id FROM order_items)
ORDER BY id;

SELECT p.name AS never_sold
FROM products AS p
WHERE NOT EXISTS (SELECT 1 FROM order_items AS i WHERE i.product_id = p.id);

SELECT AVG(order_total) AS avg_order
FROM (
    SELECT i.order_id, SUM(i.quantity * p.price) AS order_total
    FROM order_items AS i
    JOIN products AS p ON p.id = i.product_id
    GROUP BY i.order_id
) AS totals;
```

```text
-- name | price
Cặp | 250000
-- name
Bút
Vở
Cặp
-- never_sold
Thước
-- avg_order
107000.0
```

Lý do của từng quyết định:

- Trung bình giá là 68750, chỉ Cặp vượt qua. Không viết được `WHERE price > AVG(price)` vì
  `WHERE` chạy trước khi gộp (bài 011).
- `IN` cho Bút một dòng dù bán ở hai đơn. Dùng `JOIN` sẽ ra Bút hai lần.
- Câu thứ ba đọc gần như tiếng Việt: sản phẩm mà không tồn tại dòng bán nào của nó.
- Câu cuối gộp hai lần. Tổng ba đơn là 260000, 25000, 36000; trung bình 107000. Tính
  `AVG(quantity * price)` trực tiếp sẽ ra trung bình theo **dòng**, không theo đơn.

Chạy riêng truy vấn con trước để thấy kết quả của nó, rồi mới lồng vào.

## Cùng làm (We Do): sản phẩm bán chạy hơn mức chung

Yêu cầu: tính tổng số lượng bán của từng sản phẩm, rồi giữ sản phẩm bán được nhiều hơn mức
trung bình của các tổng đó.

```sql
SELECT p.name, SUM(i.quantity) AS sold
FROM order_items AS i
JOIN products AS p ON p.id = i.product_id
GROUP BY p.id
____ SUM(i.quantity) > (
    SELECT ____
    FROM (SELECT SUM(quantity) AS sold FROM order_items GROUP BY ____) AS per_product
);
```

Gợi ý: điều kiện đặt trên kết quả gộp thì dùng mệnh đề nào?

Đáp án (`we_do.sql`):

```sql
SELECT p.name, SUM(i.quantity) AS sold
FROM order_items AS i
JOIN products AS p ON p.id = i.product_id
GROUP BY p.id
HAVING SUM(i.quantity) > (
    SELECT AVG(sold)
    FROM (SELECT SUM(quantity) AS sold FROM order_items GROUP BY product_id) AS per_product
);
```

```text
-- name | sold
Bút | 7
```

Các tổng là 7, 3, 1; trung bình khoảng 3,67. Vở bán 3 nên không đạt.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in tên sản phẩm rẻ nhất, dùng truy vấn con với `MIN`. Kết quả: `Bút`.
2. **`you_do_2.sql`** — in mã các đơn có mua `Bút`, không dùng `JOIN`. Kết quả: `1`, `2`.
3. **`you_do_3.sql`** — in mỗi sản phẩm kèm chênh lệch giá so với sản phẩm đắt nhất, theo
   `id`. Gợi ý: truy vấn con một giá trị đặt được trong `SELECT`. Kết quả: `Bút | 245000`,
   `Vở | 238000`, `Cặp | 0`, `Thước | 242000`.

# Lỗi hay gặp

## 1. `NOT IN` với danh sách có `NULL`

Đoạn này không báo lỗi mà không trả về gì (`misconception_not_in_null.sql`):

```sql
INSERT INTO order_items (order_id, product_id, quantity) VALUES (4, NULL, 1);
SELECT name FROM products WHERE id NOT IN (SELECT product_id FROM order_items);
```

```text
-- name
```

Vì sao: `4 NOT IN (1, NULL)` nghĩa là "4 khác 1 **và** 4 khác `NULL`". So với `NULL` cho kết quả
không xác định, nên cả điều kiện không bao giờ đúng. Cách sửa: dùng `NOT EXISTS`, nó không bị
`NULL` ảnh hưởng.

## 2. Truy vấn con trả về nhiều dòng sau dấu `=`

Đoạn này chạy trong SQLite nhưng bỏ sót dữ liệu (`misconception_many_rows.sql`):

```sql
SELECT name FROM products WHERE id = (SELECT product_id FROM order_items ORDER BY product_id);
```

```text
-- name
Bút
```

Vì sao: `=` chỉ so với một giá trị; SQLite lặng lẽ lấy dòng đầu. PostgreSQL báo
`more than one row returned by a subquery used as an expression`. Cách sửa: dùng `IN`.

## 3. Truy vấn con trả về nhiều cột

Sai (`broken_two_columns.sql`):

```sql
SELECT name FROM products WHERE id IN (SELECT order_id, product_id FROM order_items);
```

```text
ERROR: sub-select returns 2 columns - expected 1
```

Vì sao: `id` là một giá trị, không so được với cặp hai cột. Cách sửa: chỉ `SELECT product_id`.

# Tóm tắt

- Truy vấn con là một `SELECT` trong ngoặc: một giá trị (`=`, `>`), một danh sách (`IN`), một
  câu hỏi có/không (`EXISTS`), hoặc một bảng tạm (`FROM`).
- `IN` và `EXISTS` không nhân dòng như `JOIN`.
- Tìm "không có" thì dùng `NOT EXISTS`, tránh `NOT IN` khi có thể có `NULL`.
- Chạy thử truy vấn con riêng trước khi lồng.

Bài tiếp theo: `014-project-todo-schema` — thiết kế ba bảng cho ứng dụng việc cần làm.
