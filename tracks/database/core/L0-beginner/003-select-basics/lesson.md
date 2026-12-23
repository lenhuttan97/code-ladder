---
title: "Truy vấn SELECT"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/002-tables-rows-columns
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # SELECT, DISTINCT, AS
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc toàn bộ bảng bằng `SELECT *` và đọc riêng vài cột.
2. Lấy danh sách giá trị không lặp bằng `SELECT DISTINCT`.
3. Tính một cột mới ngay trong `SELECT` và đặt tên bằng `AS`.
4. Phát hiện lỗi thiếu dấu phẩy giữa hai cột, lỗi mà SQLite không báo.

# Giải thích

Bài 002 đã tạo bảng và thêm dữ liệu. Phần lớn thời gian làm việc với CSDL là đọc
dữ liệu ra, và lệnh để đọc là `SELECT`. Một câu `SELECT` gọi là một **truy vấn**
(query).

## 1. Chọn cột

- `SELECT * FROM products;` lấy mọi cột, mọi hàng.
- `SELECT name, price FROM products;` chỉ lấy hai cột, theo đúng thứ tự bạn viết.

`*` tiện khi muốn xem nhanh. Trong chương trình thật, hãy ghi rõ tên cột: đỡ phải
chuyển dữ liệu thừa, và người đọc biết bạn cần gì.

## 2. Bỏ giá trị lặp: `DISTINCT`

`SELECT DISTINCT category FROM products;` trả về mỗi loại một lần, dù có bao nhiêu sản
phẩm cùng loại. Hợp với câu hỏi "có những loại nào?".

## 3. Tính toán và đặt tên: `AS`

Trong `SELECT` có thể viết phép tính `+ - * /` trên cột. SQLite tính cho từng hàng.
`AS` đặt tên cho cột vừa tính.

`SELECT` chỉ đọc. Dữ liệu trong bảng không đổi, dù bạn tính gì trong đó.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

Dữ liệu đầu file:

```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    category TEXT
);
INSERT INTO products VALUES (1, 'Máy tính', 15000000, 'Điện tử');
INSERT INTO products VALUES (2, 'Chuột', 250000, 'Điện tử');
INSERT INTO products VALUES (3, 'Ghế', 900000, 'Nội thất');
```

Câu hỏi 1: trong bảng có gì?

```sql
SELECT * FROM products;
```

```text
1 | Máy tính | 15000000 | Điện tử
2 | Chuột | 250000 | Điện tử
3 | Ghế | 900000 | Nội thất
```

Câu hỏi 2: cần làm bảng giá cho khách, chỉ có tên và giá.

```sql
SELECT name, price FROM products;
```

```text
Máy tính | 15000000
Chuột | 250000
Ghế | 900000
```

Câu hỏi 3: cửa hàng có những loại hàng nào? Thử lấy cột `category` trước:

```sql
SELECT category FROM products;
```

```text
Điện tử
Điện tử
Nội thất
```

`Điện tử` bị lặp vì mỗi hàng cho một dòng. Thêm `DISTINCT`:

```sql
SELECT DISTINCT category FROM products;
```

```text
Điện tử
Nội thất
```

Câu hỏi 4: nếu giảm 50.000 đồng mỗi món thì giá là bao nhiêu?

```sql
SELECT name, price - 50000 AS sale_price FROM products;
```

```text
Máy tính | 14950000
Chuột | 200000
Ghế | 850000
```

Đọc lại bảng để kiểm tra giá gốc:

```sql
SELECT name, price FROM products;
```

```text
Máy tính | 15000000
Chuột | 250000
Ghế | 900000
```

Giá gốc còn nguyên. `sale_price` chỉ có trong kết quả của câu truy vấn. `run_sql.py`
không in tên cột; công cụ khác sẽ hiện `sale_price` ở đầu cột.

## Cùng làm (We Do): `we_do.sql`

Dữ liệu của một quán trà sữa:

```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer TEXT,
    quantity INTEGER,
    unit_price INTEGER
);
INSERT INTO orders VALUES (1, 'Lan', 2, 35000);
INSERT INTO orders VALUES (2, 'Minh', 1, 25000);
INSERT INTO orders VALUES (3, 'Lan', 3, 30000);
```

Trả lời hai câu: có những khách nào, và mỗi đơn hết bao nhiêu tiền. Kết quả cần đạt:

```text
-- SELECT DISTINCT customer FROM orders
Lan
Minh
-- SELECT id, quantity * unit_price AS total FROM orders
1 | 70000
2 | 25000
3 | 90000
```

Chép phần dữ liệu, thêm khung dưới đây, điền các chỗ `____`, rồi chạy. Gợi ý: Lan có
hai đơn mà chỉ được hiện một lần; tiền một đơn tính từ hai cột nào?

```sql
SELECT ____ customer FROM orders;
SELECT id, ____ * ____ ____ total FROM orders;
```

Đáp án (cuối file `we_do.sql`):

```sql
SELECT DISTINCT customer FROM orders;
SELECT id, quantity * unit_price AS total FROM orders;
```

## Tự làm (You Do)

Đáp án nằm trong `code/` và được `run.sh` kiểm tra.

1. `you_do_1.sql`: từ bảng `products`, lấy `id` và `name`.
2. `you_do_2.sql`: từ bảng `orders`, lấy khách hàng và số lượng.
3. `you_do_3.sql`: từ bảng `products`, lấy tên và giá tính bằng nghìn đồng, đặt tên
   cột là `price_thousand`. Máy tính phải ra `15000`.

# Lỗi hay gặp

Ba file dưới đây dùng cùng dữ liệu `products` ở trên.

## 1. Gõ tên cột không có

Sai (`broken_no_column.sql`):

```sql
SELECT selling_price FROM products;
```

Lỗi thật:

```text
-- ERROR: no such column: selling_price
```

Vì sao: bảng có `price`, không có `selling_price`. Cách sửa: xem lại tên cột trong
`CREATE TABLE`.

## 2. Gõ sai từ khóa

Sai (`broken_syntax.sql`):

```sql
SELCET * FROM products;
```

Lỗi thật:

```text
-- ERROR: near "SELCET": syntax error
```

Vì sao: SQLite không hiểu `SELCET`. Chữ sau `near` là chỗ nó bắt đầu không hiểu, nên
hãy nhìn vào đó và chữ ngay trước đó. Cách sửa: `SELECT`.

## 3. Quên dấu phẩy giữa hai cột

Sai (`broken_missing_comma.sql`), định lấy tên và giá:

```sql
SELECT name price FROM products;
```

Kết quả thật, không có lỗi nào:

```text
-- SELECT name price FROM products
Máy tính
Chuột
Ghế
```

Vì sao: SQL cho phép bỏ chữ `AS`, nên `name price` được hiểu là "lấy `name` và đặt tên nó
là `price`". Cách sửa: `SELECT name, price`. Thấy kết quả thiếu cột thì kiểm tra dấu phẩy
trước.

# Tóm tắt

- `SELECT *` lấy mọi cột; `SELECT column1, column2` lấy đúng các cột đã ghi.
- `DISTINCT` bỏ giá trị lặp.
- Tính được ngay trong `SELECT`, đặt tên kết quả bằng `AS`.
- `SELECT` chỉ đọc, không sửa bảng.
- Thiếu dấu phẩy giữa hai cột không báo lỗi mà mất một cột.

Bài tiếp theo: `004-where-filtering` — chỉ lấy những hàng thỏa điều kiện.
