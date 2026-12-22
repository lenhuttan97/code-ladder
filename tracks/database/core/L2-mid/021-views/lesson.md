---
title: "View: đặt tên cho một truy vấn"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/016-schema-design
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_createview.html
  - https://www.postgresql.org/docs/current/sql-createview.html  # updatable views
  - https://www.postgresql.org/docs/current/rules-materializedviews.html
  - https://dev.mysql.com/doc/refman/8.4/en/view-updatability.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tạo view từ một truy vấn có `JOIN` và `GROUP BY`, rồi truy vấn view đó như một bảng.
2. Giải thích vì sao dữ liệu trong view luôn mới.
3. Dùng view để che bớt cột nhạy cảm.
4. Phân biệt view thường với materialized view.

# Giải thích

Bài 016 và 017 chia dữ liệu thành nhiều bảng. Hệ quả là câu hỏi đơn giản như "đơn này bao nhiêu
tiền?" cần `JOIN` rồi `SUM`. Khi năm màn hình cùng chép đoạn SQL đó, sửa công thức là phải sửa
năm chỗ, và thế nào cũng sót.

## View là một truy vấn có tên

```sql
CREATE VIEW tên_view AS SELECT ...;
```

Sau lệnh này, `tên_view` đứng được ở chỗ của một bảng trong `FROM` và `JOIN`.

View **không lưu dữ liệu**. Cơ sở dữ liệu chỉ nhớ câu `SELECT`, và mỗi lần bạn hỏi view, nó chạy
câu đó trên các bảng gốc. Điều này dẫn tới hai hệ quả:

- Dữ liệu luôn mới, vì không có bản sao nào để cũ đi.
- View không làm truy vấn nhanh hơn. Nó chỉ giúp câu SQL ngắn và nhất quán.

## Materialized view

**Materialized view** thì có lưu kết quả ra đĩa. Đọc nhanh, nhưng dữ liệu cũ dần cho tới khi bạn
làm mới (`REFRESH MATERIALIZED VIEW` trong PostgreSQL). SQLite và MySQL không có sẵn loại này. Nó
là một dạng phi chuẩn hóa như ở bài 017, do cơ sở dữ liệu quản lý giúp.

# Ví dụ

Dữ liệu dùng chung (`setup.sql`):

```sql
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT NOT NULL);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    status TEXT NOT NULL
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price INTEGER NOT NULL,
    PRIMARY KEY (order_id, product)
);
INSERT INTO customers VALUES (1, 'Lan', '0901234567'), (2, 'Minh', '0907654321');
INSERT INTO orders VALUES (1, 1, 'paid'), (2, 2, 'paid'), (3, 1, 'cancelled');
INSERT INTO order_items VALUES
    (1, 'Vở', 5, 10000), (1, 'Bút bi', 2, 5000), (2, 'Vở', 1, 10000), (3, 'Bóng', 1, 90000);
```

## Ví dụ mẫu (I Do): tổng tiền của đơn

```sql
CREATE VIEW order_totals AS
SELECT orders.id AS order_id,
       orders.customer_id,
       orders.status,
       SUM(order_items.quantity * order_items.unit_price) AS total
FROM orders
JOIN order_items ON order_items.order_id = orders.id
GROUP BY orders.id;

SELECT order_id, total FROM order_totals WHERE status = 'paid';

SELECT customers.name, SUM(order_totals.total) AS spent
FROM order_totals
JOIN customers ON customers.id = order_totals.customer_id
WHERE order_totals.status = 'paid'
GROUP BY customers.id
ORDER BY spent DESC;
```

Lý do của từng quyết định:

- View trả về **mọi** đơn kèm cột `status`, không lọc sẵn `paid`. Nơi dùng tự lọc, nên màn hình
  "đơn đã hủy" cũng dùng lại được.
- `customer_id` có mặt để nơi dùng `JOIN` tiếp sang `customers`.
- Mỗi cột tính toán đều có tên rõ ràng (`AS total`), vì nơi dùng sẽ gọi theo tên đó.

Kết quả (`demo.sql`):

```
-- order_id | total
1 | 60000
2 | 10000
-- name | spent
Lan | 60000
Minh | 10000
```

Truy vấn thứ hai cộng tiếp trên view mà không phải nhắc lại công thức
`quantity * unit_price`.

## View luôn mới

`live.sql` đổi trạng thái một đơn rồi hỏi lại view:

```sql
CREATE VIEW paid_orders AS SELECT id, customer_id FROM orders WHERE status = 'paid';

SELECT COUNT(*) AS before_update FROM paid_orders;
UPDATE orders SET status = 'paid' WHERE id = 3;
SELECT COUNT(*) AS after_update FROM paid_orders;
```

```
-- before_update
2
-- after_update
3
```

Không cần tạo lại hay làm mới view.

## Cùng làm (We Do): che số điện thoại

Bộ phận giao hàng chỉ được thấy ba số cuối. Tạo view có tên khách và số đã che:

```sql
CREATE VIEW customer_contacts AS
SELECT id, name, '*******' || substr(____, ____) AS ____
FROM customers;
```

Gợi ý: `substr(chuỗi, vị_trí)` với vị trí âm đếm từ cuối chuỗi. Có cột nào **không** nên xuất
hiện trong view không?

Đáp án (`we_do.sql`):

```sql
CREATE VIEW customer_contacts AS
SELECT id, name, '*******' || substr(phone, -3) AS masked_phone
FROM customers;

SELECT * FROM customer_contacts;
```

```
-- id | name | masked_phone
1 | Lan | *******567
2 | Minh | *******321
```

View chỉ bảo vệ được dữ liệu khi người dùng không có quyền đọc bảng gốc. PostgreSQL và MySQL cấp
quyền riêng cho view bằng `GRANT`. SQLite không có hệ thống quyền: ai mở được file là đọc được
hết.

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.sql`: view `product_sales` cho biết mỗi sản phẩm bán được bao nhiêu, chỉ tính đơn
   `paid`. Hỏi sản phẩm bán chạy nhất.
2. `you_do_2.sql`: view `customer_order_counts` đếm số đơn của mỗi khách, kể cả khách chưa có đơn
   nào. Thêm khách Hoa **sau khi** tạo view rồi kiểm tra Hoa có xuất hiện không.
3. Không cần code: báo cáo doanh thu năm chạy mất 40 giây, và số liệu chậm một ngày vẫn chấp nhận
   được. View thường hay materialized view? Vì sao?

Kết quả đúng của bài 2:

```
-- name | order_count
Lan | 2
Minh | 1
Hoa | 0
```

Đáp án bài 3: materialized view, làm mới mỗi đêm. View thường vẫn mất 40 giây mỗi lần đọc.

# Lỗi hay gặp

## 1. Nghĩ rằng view làm truy vấn nhanh hơn

`misconception_speed.sql` hỏi kế hoạch của cùng một truy vấn, trên bảng và trên view:

```sql
CREATE VIEW orders_of_customers AS SELECT id, customer_id, status FROM orders;

EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;
EXPLAIN QUERY PLAN SELECT * FROM orders_of_customers WHERE customer_id = 1;
```

```
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
```

Hai kế hoạch giống nhau: đều quét bảng `orders`.

Vì sao: view chỉ là câu `SELECT` được thay vào chỗ tên view.

Sửa: tạo index trên **bảng gốc** (bài 018). View sẽ hưởng theo.

## 2. Ghi vào view

`broken_write_view.sql` thử `UPDATE` qua view:

```sql
CREATE VIEW paid_orders AS SELECT id, customer_id FROM orders WHERE status = 'paid';
UPDATE paid_orders SET customer_id = 2 WHERE id = 1;
```

```
ERROR: cannot modify paid_orders because it is a view
```

Vì sao: view trong SQLite chỉ để đọc. PostgreSQL và MySQL cho ghi qua view đơn giản trên một
bảng, nhưng không cho với view có `GROUP BY` hay hàm tổng hợp, vì không biết phải sửa hàng gốc nào.

Sửa: ghi thẳng vào bảng gốc.

## 3. Xóa bảng mà view còn dùng

`broken_dropped_table.sql` xóa bảng `customers` trong khi view `contacts` vẫn trỏ tới nó:

```sql
CREATE VIEW contacts AS SELECT name, phone FROM customers;
DROP TABLE customers;
SELECT * FROM contacts;
```

```
ERROR: no such table: main.customers
```

Vì sao: SQLite không ngăn việc xóa, nên lỗi chỉ lộ ra khi có người đọc view. PostgreSQL từ chối
lệnh `DROP TABLE` nếu còn view phụ thuộc, trừ khi bạn thêm `CASCADE`.

Sửa: khi viết migration đổi bảng, tìm các view dùng bảng đó và đổi chúng trong cùng migration.

# Tóm tắt

- View là một câu `SELECT` có tên, dùng được như bảng.
- View không lưu dữ liệu: luôn mới, và không nhanh hơn truy vấn gốc.
- Dùng view để giữ một công thức ở một chỗ và để che cột nhạy cảm.
- Materialized view có lưu kết quả: đọc nhanh, phải làm mới.
- Đổi bảng gốc thì phải kiểm tra các view phụ thuộc.

Bài tiếp theo: `022-cte`, đặt tên cho truy vấn con chỉ dùng trong một câu lệnh.
