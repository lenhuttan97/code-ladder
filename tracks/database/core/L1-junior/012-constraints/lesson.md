---
title: "Ràng buộc: để cơ sở dữ liệu chặn dữ liệu sai"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/011-group-by-aggregate
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_createtable.html  # PRIMARY KEY, UNIQUE, NOT NULL, CHECK, DEFAULT
  - https://sqlite.org/foreignkeys.html  # khóa ngoại, PRAGMA foreign_keys, ON DELETE
  - https://www.postgresql.org/docs/current/ddl-constraints.html  # cùng khái niệm trên PostgreSQL
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng ràng buộc (`NOT NULL`, `UNIQUE`, `CHECK`, khóa chính, khóa ngoại) cho một quy
   tắc.
2. Viết khóa ngoại và bật kiểm tra khóa ngoại trong SQLite.
3. Quyết định chuyện gì xảy ra với dòng con khi xóa dòng cha.
4. Đọc thông báo lỗi ràng buộc và biết dòng nào sai.

# Giải thích

Bài 010 tìm thấy một đơn hàng của khách không tồn tại. Ứng dụng có kiểm tra cẩn thận tới
đâu thì vẫn có ngày ai đó chạy SQL bằng tay, hoặc một chương trình khác cùng ghi vào.
**Ràng buộc** (constraint) là quy tắc đặt ngay trong bảng, ai ghi cũng phải theo.

## 1. Quy tắc trên một cột

| Ràng buộc | Quy tắc |
|---|---|
| `NOT NULL` | không được để trống |
| `UNIQUE` | không trùng giá trị của dòng khác |
| `CHECK (price > 0)` | biểu thức không được sai |
| `DEFAULT 0` | giá trị khi `INSERT` không nhắc tới (không phải ràng buộc, nhưng hay đi kèm) |

`UNIQUE` vẫn cho nhiều dòng `NULL`, và `CHECK` cho qua khi kết quả là `NULL`. Cần cấm trống
thì thêm `NOT NULL`.

## 2. Khóa chính

`PRIMARY KEY` xác định duy nhất một dòng, mỗi bảng có một. Có thể gồm nhiều cột:
`PRIMARY KEY (student_id, course_id)` nghĩa là **cặp** này không lặp lại, từng cột riêng thì
được.

## 3. Khóa ngoại

`customer_id INTEGER NOT NULL REFERENCES customers (id)` nói rằng giá trị phải có trong
`customers.id`. Nó chặn hai việc: thêm đơn cho khách không tồn tại, và xóa khách đang còn
đơn.

SQLite **mặc định không kiểm tra** khóa ngoại. Phải chạy `PRAGMA foreign_keys = ON;` mỗi lần
mở kết nối. PostgreSQL và MySQL (InnoDB) luôn kiểm tra.

## 4. Xóa dòng cha thì dòng con ra sao

Thêm vào sau `REFERENCES`:

- không ghi gì: từ chối xóa. An toàn nhất, nên là lựa chọn đầu tiên.
- `ON DELETE CASCADE`: xóa luôn dòng con. Hợp khi con vô nghĩa nếu thiếu cha, như món trong
  đơn hàng.
- `ON DELETE SET NULL`: giữ con, bỏ liên kết. Cột phải cho phép `NULL`.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'paid', 'cancelled'))
);

CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id) ON DELETE CASCADE,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product)
);

INSERT INTO customers (id, name, email) VALUES (1, 'Lan', 'lan@example.com');
INSERT INTO orders (id, customer_id) VALUES (101, 1);
INSERT INTO order_items (order_id, product, quantity) VALUES (101, 'Bút', 2), (101, 'Vở', 1);
```

Lý do của từng quyết định:

- `email` là `UNIQUE` nhưng khóa chính vẫn là `id`: email có thể đổi, mà đổi khóa chính thì
  phải sửa mọi bảng trỏ tới.
- `status` chỉ nhận ba giá trị; gõ nhầm `'payed'` bị chặn ngay.
- Xóa khách còn đơn thì bị từ chối: đơn hàng là chứng từ. Xóa đơn thì món đi theo.
- `PRIMARY KEY (order_id, product)`: mỗi món chỉ có một dòng trong một đơn, mua thêm thì
  tăng `quantity`.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
SELECT status FROM orders WHERE id = 101;

SELECT COUNT(*) AS items_before FROM order_items;
DELETE FROM orders WHERE id = 101;
SELECT COUNT(*) AS items_after FROM order_items;

DELETE FROM customers WHERE id = 1;
SELECT COUNT(*) AS customers_left FROM customers;
```

```text
-- status
new
-- items_before
2
-- items_after
0
-- customers_left
0
```

`status` là `new` nhờ `DEFAULT`. Hai món biến mất cùng đơn do `CASCADE`. Xóa Lan được vì lúc
này không còn đơn nào trỏ tới; lỗi số 1 bên dưới là trường hợp còn đơn.

## Cùng làm (We Do): bảng đánh giá

Yêu cầu: khách đánh giá sản phẩm từ 1 tới 5 sao. Mỗi khách đánh giá một sản phẩm tối đa một
lần. Xóa khách thì giữ đánh giá nhưng bỏ tên.

```sql
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers (id) ____,
    product TEXT NOT NULL,
    stars INTEGER NOT NULL ____,
    ____ (customer_id, product)
);
```

Gợi ý: vì sao `customer_id` ở đây **không** có `NOT NULL`?

Đáp án (`we_do.sql`):

```sql
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers (id) ON DELETE SET NULL,
    product TEXT NOT NULL,
    stars INTEGER NOT NULL CHECK (stars BETWEEN 1 AND 5),
    UNIQUE (customer_id, product)
);
INSERT INTO customers (id, name, email) VALUES (2, 'Minh', 'minh@example.com');
INSERT INTO reviews (customer_id, product, stars) VALUES (2, 'Bút', 4);
DELETE FROM customers WHERE id = 2;
SELECT customer_id, product, stars FROM reviews;
```

```text
-- customer_id | product | stars
NULL | Bút | 4
```

`SET NULL` cần cột cho phép `NULL`, nên không thêm `NOT NULL` được.

## Tự làm (You Do)

1. **`you_do_1.sql`** — tạo bảng `products` với tên không trùng, giá bắt buộc lớn hơn 0, tồn
   kho mặc định 0 và không âm. Thêm `'Bút'` giá 5000 rồi in mọi cột. Kết quả:
   `1 | Bút | 5000 | 0`.
2. **`you_do_2.sql`** — tạo bảng `favorites` ghi khách thích món nào; mỗi cặp chỉ một lần;
   xóa khách thì xóa luôn. Thêm khách 3, cho thích hai món, xóa khách, đếm số dòng còn lại.
   Kết quả: `0`.
3. **`broken_you_do_3.sql`** — viết một câu `INSERT` vào `order_items` vi phạm khóa chính
   gồm hai cột. Kết quả là lỗi
   `UNIQUE constraint failed: order_items.order_id, order_items.product`.

# Lỗi hay gặp

## 1. Xóa dòng đang được trỏ tới

Sai (`broken_delete_parent.sql`):

```sql
DELETE FROM customers WHERE id = 1;
```

```text
ERROR: FOREIGN KEY constraint failed
```

Vì sao: đơn 101 còn trỏ tới khách 1. Ràng buộc đang làm đúng việc của nó. Cách sửa: xử lý đơn
trước, hoặc thêm cột `is_active` và đánh dấu ngừng dùng thay vì xóa. Đừng tắt kiểm tra cho qua.

## 2. Quên bật khóa ngoại trong SQLite

Đoạn này không báo lỗi mà ghi được dữ liệu sai (`misconception_fk_off.sql`):

```sql
PRAGMA foreign_keys = OFF;
INSERT INTO orders (id, customer_id) VALUES (102, 999);
SELECT id, customer_id FROM orders WHERE id = 102;
```

```text
-- id | customer_id
102 | 999
```

Vì sao: `REFERENCES` có trong bảng nhưng SQLite không kiểm tra khi chưa bật, và cài đặt này
không được lưu lại trong file. Cách sửa: chạy `PRAGMA foreign_keys = ON;` ngay sau khi mở mỗi
kết nối.

## 3. Trùng giá trị `UNIQUE`

Sai (`broken_unique.sql`):

```sql
INSERT INTO customers (name, email) VALUES ('Lan khác', 'lan@example.com');
```

```text
ERROR: UNIQUE constraint failed: customers.email
```

Vì sao: email đã có. Cách sửa: trong ứng dụng, bắt lỗi này và báo "email đã được dùng". Kiểm
tra trước bằng `SELECT` là chưa đủ: hai người đăng ký cùng lúc đều thấy email còn trống.

## 4. Vi phạm `CHECK`

Sai (`broken_check.sql`):

```sql
INSERT INTO order_items (order_id, product, quantity) VALUES (101, 'Tẩy', 0);
```

```text
ERROR: CHECK constraint failed: quantity > 0
```

Vì sao: số lượng 0 làm biểu thức sai. Thông báo in lại đúng biểu thức. Cách sửa: sửa dữ liệu;
nếu quy tắc thật sự đã đổi thì sửa bảng bằng migration (bài 020).

# Tóm tắt

- Quy tắc nào luôn phải đúng thì đặt trong bảng, không chỉ trong code.
- `NOT NULL`, `UNIQUE`, `CHECK` cho giá trị; khóa chính cho danh tính; khóa ngoại cho liên
  kết.
- SQLite cần `PRAGMA foreign_keys = ON` cho mỗi kết nối.
- `ON DELETE`: mặc định là từ chối; `CASCADE` và `SET NULL` là lựa chọn có chủ đích.

Bài tiếp theo: `013-subqueries` — đặt một truy vấn bên trong truy vấn khác.
