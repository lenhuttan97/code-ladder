---
title: "JSONB: dữ liệu linh hoạt trong bảng"
track: database/postgresql
level: L1
prereqs:
  - tracks/database/postgresql/L1-junior/001-psql-and-data-types
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/datatype-json.html  # json và jsonb, @>, index GIN
  - https://www.postgresql.org/docs/current/functions-json.html  # ->, ->>, jsonb_set
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Lưu và đọc JSON bằng cột `jsonb`.
2. Phân biệt `->` với `->>`, và lọc bằng `@>`.
3. Tạo index GIN để lọc nhanh.
4. Quyết định khi nào dùng cột thường, khi nào dùng `jsonb`.

# Giải thích

Áo có cỡ và màu, sách có số trang và nhà xuất bản, tủ lạnh có dung tích. Tạo một cột cho mỗi thuộc tính thì bảng có hàng trăm cột gần như toàn `NULL`. **`jsonb`** cho phép mỗi dòng một bộ thuộc tính riêng.

## 1. `json` và `jsonb`

`json` giữ nguyên chuỗi bạn ghi vào, đọc phải phân tích lại. `jsonb` lưu dạng nhị phân đã phân tích: đọc nhanh, tạo index được, bỏ khoảng trắng và khóa trùng. Hầu như luôn chọn `jsonb`.

## 2. Đọc bên trong

| Toán tử | Trả về | Ví dụ |
|---|---|---|
| `->` | `jsonb` | `attrs -> 'size'` cho `"M"` (còn nháy) |
| `->>` | `text` | `attrs ->> 'size'` cho `M` |
| `#>>` | `text` theo đường dẫn | `attrs #>> '{dim,width}'` |
| `@>` | đúng/sai: trái có chứa phải không | `attrs @> '{"color": "đỏ"}'` |
| `?` | đúng/sai: có khóa này không | `attrs ? 'pages'` |

`->>` cho chữ, nên so số phải ép kiểu: `(attrs ->> 'pages')::int > 300`. Khóa không có thì kết quả là `NULL`.

## 3. Sửa

- `attrs || '{"color": "xanh"}'`: gộp, khóa trùng thì bên phải thắng.
- `attrs - 'color'`: bỏ khóa.
- `jsonb_set(attrs, '{dim,width}', '30')`: sửa một chỗ sâu bên trong.

## 4. Index

`CREATE INDEX ... USING gin (attrs)` giúp `@>` và `?` không phải đọc cả bảng. Nó **không** giúp điều kiện viết bằng `->>`.

## 5. Khi nào không dùng

Thuộc tính mọi dòng đều có, hay dùng để lọc, nối, hoặc cần ràng buộc (`NOT NULL`, khóa ngoại): dùng cột thường. `jsonb` dành cho phần thật sự thay đổi theo từng dòng, hoặc dữ liệu nguyên bản nhận từ nơi khác.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TABLE products (
    id int PRIMARY KEY,
    name text NOT NULL,
    price int NOT NULL,
    attrs jsonb NOT NULL DEFAULT '{}'
);
INSERT INTO products VALUES
    (1, 'Áo thun', 150000, '{"size": "M", "color": "đỏ"}'),
    (2, 'Sách SQL', 90000, '{"pages": 320, "tags": ["it", "sql"]}'),
    (3, 'Kệ gỗ', 700000, '{"color": "nâu", "dim": {"width": 80, "height": 120}}');
```

`name` và `price` là cột thường vì sản phẩm nào cũng có.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
SELECT attrs -> 'color' AS as_json, attrs ->> 'color' AS as_text FROM products WHERE id = 1;
SELECT name FROM products WHERE attrs @> '{"color": "nâu"}';
SELECT name FROM products WHERE attrs @> '{"tags": ["sql"]}';
SELECT name, (attrs #>> '{dim,width}')::int AS width FROM products ORDER BY id;
SELECT name FROM products WHERE (attrs ->> 'pages')::int > 300;
```

```text
 as_json | as_text
---------+---------
 "đỏ"    | đỏ
(1 row)

 name
-------
 Kệ gỗ
(1 row)

   name
----------
 Sách SQL
(1 row)

   name   | width
----------+-------
 Áo thun  |  NULL
 Sách SQL |  NULL
 Kệ gỗ    |    80
(3 rows)

   name
----------
 Sách SQL
(1 row)
```

- Cột đầu còn nháy kép vì vẫn là JSON; dùng `->>` khi cần so sánh hay in ra.
- `@>` với mảng hỏi "có chứa phần tử này không", không cần đúng toàn bộ mảng.
- Áo và sách không có `dim`, nên `width` là `NULL` chứ không báo lỗi.

## Ví dụ mẫu, tiếp: index có được dùng không, `index.sql`

```sql
INSERT INTO products
SELECT n, 'Hàng ' || n, 1000, jsonb_build_object('code', n) FROM generate_series(10, 20000) AS n;
CREATE INDEX products_attrs_idx ON products USING gin (attrs);
ANALYZE products;
EXPLAIN (COSTS off) SELECT * FROM products WHERE attrs @> '{"code": 500}';
EXPLAIN (COSTS off) SELECT * FROM products WHERE attrs ->> 'code' = '500';
```

```text
                      QUERY PLAN
-------------------------------------------------------
 Bitmap Heap Scan on products
   Recheck Cond: (attrs @> '{"code": 500}'::jsonb)
   ->  Bitmap Index Scan on products_attrs_idx
         Index Cond: (attrs @> '{"code": 500}'::jsonb)
(4 rows)

                     QUERY PLAN
----------------------------------------------------
 Seq Scan on products
   Filter: ((attrs ->> 'code'::text) = '500'::text)
(2 rows)
```

`EXPLAIN` cho biết PostgreSQL định làm gì. Câu đầu tra index; câu sau `Seq Scan`, tức là đọc cả 20 nghìn dòng, dù hỏi cùng một thứ.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: đổi màu áo thành xanh, bỏ khóa `size`, và đổi chiều rộng kệ thành 90 mà giữ nguyên chiều cao.

```sql
UPDATE products SET attrs = (attrs ____ '{"color": "xanh"}') ____ 'size' WHERE id = 1;
UPDATE products SET attrs = jsonb_set(attrs, '____', '90') WHERE id = 3;
```

Gợi ý: gộp `||` chỉ thay khóa ở **tầng ngoài cùng**, nên dùng nó cho `dim` thì mất gì?

Đáp án (`we_do.sql`):

```sql
UPDATE products SET attrs = (attrs || '{"color": "xanh"}') - 'size' WHERE id = 1;
UPDATE products SET attrs = jsonb_set(attrs, '{dim,width}', '90') WHERE id = 3;
SELECT id, attrs FROM products WHERE id IN (1, 3) ORDER BY id;
```

```text
 id |                         attrs
----+-------------------------------------------------------
  1 | {"color": "xanh"}
  3 | {"dim": {"width": 90, "height": 120}, "color": "nâu"}
(2 rows)
```

Viết `attrs || '{"dim": {"width": 90}}'` thì cả object `dim` bị thay, mất `height`.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in tên các sản phẩm có khóa `color`, theo `id`. Kết quả: `Áo thun`, `Kệ gỗ`.
2. **`you_do_2.sql`** — in từng nhãn của sách, mỗi nhãn một dòng, dùng `jsonb_array_elements_text`. Kết quả: `it`, `sql`.
3. **`you_do_3.sql`** — viết biểu thức kiểm tra "`pages`, nếu có, phải là số dương", dùng được trong `CHECK`. In kết quả cho cả ba dòng. Gợi ý: `COALESCE((attrs ->> 'pages')::int > 0, true)`. Kết quả: `t` cả ba.

# Lỗi hay gặp

## 1. So số bằng chữ

Đoạn này không báo lỗi mà ra kết quả sai (`wrong_text_compare.sql`):

```sql
SELECT name, attrs ->> 'pages' AS pages FROM products WHERE attrs ->> 'pages' > '1000';
```

```text
   name   | pages
----------+-------
 Sách SQL | 320
(1 row)
```

Vì sao: so chuỗi, `'320'` lớn hơn `'1000'` vì `'3' > '1'`. Cách sửa: `(attrs ->> 'pages')::int > 1000`.

## 2. JSON không hợp lệ

Sai (`broken_json.sql`):

```sql
INSERT INTO products VALUES (4, 'Bút', 5000, '{size: "S"}');
```

```text
ERROR:  invalid input syntax for type json
LINE 1: INSERT INTO products VALUES (4, 'Bút', 5000, '{size: "S"}');
                                                     ^
DETAIL:  Token "size" is invalid.
CONTEXT:  JSON data, line 1: {size...
```

Vì sao: tên khóa phải có nháy kép. Cách sửa: tạo JSON bằng thư viện trong code, đừng ghép chuỗi.

## 3. Dồn mọi thứ vào `jsonb`

Bảng chỉ có `id` và `data jsonb`. Gõ sai tên khóa không ai báo, không có khóa ngoại, câu nào cũng phải ép kiểu. Cách sửa: phần chung thành cột thật.

# Tóm tắt

- `jsonb` cho thuộc tính thay đổi theo dòng; phần chung vẫn là cột.
- `->` ra JSON, `->>` ra chữ; so số thì ép kiểu.
- `@>` cùng index GIN để lọc nhanh.
- `||` gộp tầng ngoài, `jsonb_set` sửa bên trong, `-` bỏ khóa.

Bài tiếp theo: `003-arrays-enums` — cột mảng và kiểu liệt kê.
