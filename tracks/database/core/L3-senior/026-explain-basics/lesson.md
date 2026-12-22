---
title: "Đọc kế hoạch truy vấn: cơ sở dữ liệu định làm gì?"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L2-mid/018-indexes-basics
status: verified
scene3d: null
sources:
  - https://sqlite.org/eqp.html
  - https://sqlite.org/optoverview.html
  - https://sqlite.org/lang_analyze.html
  - https://www.postgresql.org/docs/current/using-explain.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc kế hoạch của một truy vấn có `JOIN` và nói bảng nào được đọc trước.
2. Chỉ ra ba dấu hiệu tốn kém: `SCAN` bảng lớn, `SCAN` lặp trong truy vấn con, `USE TEMP B-TREE`.
3. Sửa một truy vấn chậm rồi so kế hoạch trước và sau.
4. Giải thích vì sao cùng một truy vấn có thể đổi kế hoạch sau `ANALYZE`.

# Giải thích

Bài 018 dùng `EXPLAIN QUERY PLAN` để hỏi một câu đơn giản: index có được dùng không? Truy vấn thật
thường nối nhiều bảng, nên kế hoạch có nhiều dòng. Bài này đọc hết các dòng đó.

## SQL nói "lấy gì", kế hoạch nói "lấy thế nào"

Bạn không ra lệnh cho cơ sở dữ liệu đọc bảng nào trước. Phần quyết định việc đó là **bộ tối ưu**
(query planner). Nó so các cách làm, ước lượng chi phí và chọn cách rẻ nhất. Kết quả lựa chọn gọi
là **kế hoạch truy vấn** (query plan).

## Phép nối là hai vòng lặp lồng nhau

SQLite nối bảng bằng vòng lặp lồng nhau: với mỗi hàng của bảng ngoài, tìm các hàng khớp ở bảng
trong. Trong kế hoạch, **dòng trên là vòng ngoài, dòng dưới là vòng trong**.

Vì vậy, vòng trong mà phải `SCAN` thì cả bảng bị đọc lại cho từng hàng của vòng ngoài. PostgreSQL và
MySQL còn có cách nối khác, như hash join, nên kế hoạch của chúng đa dạng hơn.

## Sắp xếp cũng tốn công

`USE TEMP B-TREE FOR ORDER BY` nghĩa là dữ liệu chưa có sẵn thứ tự, phải gom lại rồi sắp. Với vài
trăm hàng thì không sao. Với hàng triệu hàng mà chỉ lấy 10 hàng đầu thì rất phí.

## Ước lượng dựa trên thống kê

Bộ tối ưu không đếm hàng mỗi lần chạy. Nó dùng **thống kê** đã thu thập bằng lệnh `ANALYZE`. Không có
thống kê, nó phải đoán bằng con số mặc định.

# Ví dụ

Dữ liệu gồm 1000 khách, trong đó 20 khách ở Huế, và 20 000 đơn (`setup.sql`):

```sql
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    status TEXT NOT NULL,
    created_on TEXT NOT NULL,
    total INTEGER NOT NULL
);

WITH RECURSIVE numbers(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 1000
)
INSERT INTO customers
SELECT n, 'Customer ' || n, CASE WHEN n % 50 = 0 THEN 'Hue' ELSE 'Hanoi' END FROM numbers;

WITH RECURSIVE numbers(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 20000
)
INSERT INTO orders
SELECT n,
       n % 1000 + 1,
       CASE WHEN n % 100 = 0 THEN 'pending' ELSE 'done' END,
       date('2026-01-01', '+' || (n % 300) || ' days'),
       n % 90 + 10
FROM numbers;
```

## Ví dụ mẫu (I Do): đơn của khách ở Huế

Màn hình cần liệt kê đơn của khách ở Huế, đơn lớn nhất trước (`demo.sql`):

```sql
EXPLAIN QUERY PLAN
SELECT c.name, o.id, o.total
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
WHERE c.city = 'Hue'
ORDER BY o.total DESC;
```

```
-- id | parent | notused | detail
4 | 0 | 0 | SCAN o
6 | 0 | 0 | SEARCH c USING INTEGER PRIMARY KEY (rowid=?)
17 | 0 | 0 | USE TEMP B-TREE FOR ORDER BY
```

Đọc từng dòng:

1. `SCAN o`: vòng ngoài đọc cả 20 000 đơn, dù ta viết `FROM customers` trước. Thứ tự trong câu SQL
   không quyết định thứ tự chạy.
2. `SEARCH c USING INTEGER PRIMARY KEY`: mỗi đơn tra khách của nó, tức 20 000 lần tra.
3. `USE TEMP B-TREE FOR ORDER BY`: sắp các đơn còn lại.

Chỉ có 20 khách ở Huế, nên cách hợp lý là đi từ khách sang đơn. Muốn vậy cần hai đường tra: tìm khách
theo thành phố, và tìm đơn theo khách (`fixed.sql`):

```sql
CREATE INDEX idx_customers_city ON customers (city);
CREATE INDEX idx_orders_customer ON orders (customer_id);

EXPLAIN QUERY PLAN
SELECT c.name, o.id, o.total
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
WHERE c.city = 'Hue'
ORDER BY o.total DESC;
```

```
-- id | parent | notused | detail
6 | 0 | 0 | SEARCH c USING INDEX idx_customers_city (city=?)
11 | 0 | 0 | SEARCH o USING INDEX idx_orders_customer (customer_id=?)
23 | 0 | 0 | USE TEMP B-TREE FOR ORDER BY
```

Vòng ngoài giờ là khách ở Huế, vòng trong tra index của đơn. Số đơn phải đụng tới giảm từ 20 000
xuống khoảng 400 (20 khách, mỗi khách 20 đơn).

Bước sắp xếp vẫn còn. Ta chấp nhận: 400 hàng sắp rất nhanh, thêm index chỉ để bỏ nó thì không đáng.

## Kế hoạch có nhánh

Cột `parent` cho biết dòng nào nằm trong dòng nào (`tree.sql`):

```sql
EXPLAIN QUERY PLAN
SELECT name FROM customers WHERE id = 7
UNION ALL
SELECT status FROM orders WHERE customer_id = 7;

EXPLAIN QUERY PLAN
SELECT name,
       (SELECT COUNT(*) FROM orders AS o WHERE o.customer_id = c.id) AS order_count
FROM customers AS c;
```

```
-- id | parent | notused | detail
1 | 0 | 0 | COMPOUND QUERY
2 | 1 | 0 | LEFT-MOST SUBQUERY
4 | 2 | 0 | SEARCH customers USING INTEGER PRIMARY KEY (rowid=?)
9 | 1 | 0 | UNION ALL
11 | 9 | 0 | SCAN orders
-- id | parent | notused | detail
2 | 0 | 0 | SCAN c
6 | 0 | 0 | CORRELATED SCALAR SUBQUERY 1
11 | 6 | 0 | SCAN o
```

Ở kế hoạch thứ hai, dòng `SCAN o` có `parent` là 6, tức nằm **trong**
`CORRELATED SCALAR SUBQUERY`. Truy vấn con tương quan được tính lại cho từng khách. 1000 khách nhân
20 000 đơn là 20 triệu lần xem hàng. Đây là dòng cần sửa trước tiên.

Số `id` chỉ dùng để nối cha với con. Nó không phải chi phí hay số hàng.

## Thống kê làm đổi kế hoạch

Bảng `orders` có hai index, và truy vấn lọc theo cả hai cột (`stats.sql`):

```sql
CREATE INDEX idx_orders_date ON orders (created_on);
CREATE INDEX idx_orders_status ON orders (status);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE status = 'done' AND created_on = '2026-03-01';

ANALYZE;

SELECT idx, stat FROM sqlite_stat1 WHERE tbl = 'orders' ORDER BY idx;

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE status = 'done' AND created_on = '2026-03-01';
```

```
-- id | parent | notused | detail
3 | 0 | 0 | SEARCH orders USING INDEX idx_orders_status (status=?)
-- idx | stat
idx_orders_date | 20000 67
idx_orders_status | 20000 10000
-- id | parent | notused | detail
3 | 0 | 0 | SEARCH orders USING INDEX idx_orders_date (created_on=?)
```

- Trước `ANALYZE`, SQLite chọn index `status`. Nhưng 99% đơn là `done`, nên lựa chọn này gần như đọc
  hết bảng.
- `sqlite_stat1` ghi: mỗi ngày trung bình có 67 đơn, mỗi `status` trung bình có 10 000 đơn.
- Sau `ANALYZE`, SQLite chọn index ngày vì chỉ phải xem khoảng 67 hàng.

PostgreSQL thu thập thống kê tự động ở nền. Sau khi nạp nhiều dữ liệu một lúc, vẫn nên chạy
`ANALYZE` ngay.

## Cùng làm (We Do): hàng chờ xử lý

Lấy 10 đơn `pending` cũ nhất. Đọc kế hoạch đầu rồi điền index sao cho mất cả `SCAN` lẫn
`TEMP B-TREE`:

```sql
EXPLAIN QUERY PLAN
SELECT id, total FROM orders WHERE status = 'pending' ORDER BY created_on LIMIT 10;
-- SCAN orders
-- USE TEMP B-TREE FOR ORDER BY

CREATE INDEX idx_orders_status_date ON orders (____, ____);
```

Gợi ý: cột nào thu hẹp dữ liệu, và sau khi thu hẹp, dữ liệu cần nằm sẵn theo thứ tự nào?

Đáp án (`we_do.sql`):

```sql
EXPLAIN QUERY PLAN
SELECT id, total FROM orders WHERE status = 'pending' ORDER BY created_on LIMIT 10;

CREATE INDEX idx_orders_status_date ON orders (status, created_on);

EXPLAIN QUERY PLAN
SELECT id, total FROM orders WHERE status = 'pending' ORDER BY created_on LIMIT 10;
```

```
-- id | parent | notused | detail
4 | 0 | 0 | SCAN orders
19 | 0 | 0 | USE TEMP B-TREE FOR ORDER BY
-- id | parent | notused | detail
5 | 0 | 0 | SEARCH orders USING INDEX idx_orders_status_date (status=?)
```

Các đơn `pending` nằm liền nhau trong index và đã theo ngày, nên cơ sở dữ liệu dừng ngay sau 10 hàng.

## Tự làm (You Do)

Viết dự đoán ra giấy trước khi chạy. Lời giải nằm trong `code/`.

1. `you_do_1.sql`: đếm khách theo thành phố. Tạo index trên `city` thì dòng nào biến mất, và vì sao
   vẫn còn `SCAN`?
2. `you_do_2.sql`: tìm đơn của khách 7 **hoặc** đơn `pending`. Mới có một index trên `customer_id` thì
   index đó có được dùng không? Thêm index thứ hai thì sao?
3. `you_do_3.sql`: tính tổng tiền của khách 7 mà không cần đọc bảng `orders`. Sau đó đổi điều kiện
   thành `customer_id + 0 = 7` và giải thích kế hoạch mới.

Kết quả đúng của bài 2:

```
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
-- id | parent | notused | detail
4 | 0 | 0 | MULTI-INDEX OR
5 | 4 | 0 | INDEX 1
11 | 5 | 0 | SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
16 | 4 | 0 | INDEX 2
22 | 16 | 0 | SEARCH orders USING INDEX idx_orders_status (status=?)
```

# Lỗi hay gặp

## 1. Thấy tên index là yên tâm

`misconception_covering_scan.sql` đếm đơn tháng 3:

```sql
CREATE INDEX idx_orders_date ON orders (created_on);

EXPLAIN QUERY PLAN SELECT COUNT(*) FROM orders WHERE substr(created_on, 1, 7) = '2026-03';
```

```
-- id | parent | notused | detail
3 | 0 | 0 | SCAN orders USING COVERING INDEX idx_orders_date
```

Vì sao: có chữ `INDEX` nhưng động từ vẫn là `SCAN`. Cơ sở dữ liệu đọc **toàn bộ** index thay cho toàn
bộ bảng. Nhẹ hơn một chút vì index nhỏ hơn, nhưng dữ liệu tăng gấp đôi thì việc cũng tăng gấp đôi.

Sửa: đọc động từ trước, tên index sau. Ở đây viết điều kiện thành khoảng ngày để có `SEARCH`.

## 2. Đổi kiểu của cột khi so sánh

`misconception_type.sql` tìm người dùng theo số điện thoại, cột `phone` là `TEXT` và có index:

```sql
CREATE TABLE users (id INTEGER PRIMARY KEY, phone TEXT NOT NULL UNIQUE);
INSERT INTO users VALUES (1, '0901234567');

EXPLAIN QUERY PLAN SELECT id FROM users WHERE phone = '0901234567';
EXPLAIN QUERY PLAN SELECT id FROM users WHERE CAST(phone AS INTEGER) = 901234567;
```

```
-- id | parent | notused | detail
2 | 0 | 0 | SEARCH users USING COVERING INDEX sqlite_autoindex_users_1 (phone=?)
-- id | parent | notused | detail
2 | 0 | 0 | SCAN users
```

Vì sao: index sắp theo chuỗi gốc, không sắp theo kết quả `CAST`. Trên MySQL, so cột chuỗi với một số
(`WHERE phone = 901234567`) cũng gây ra việc đổi kiểu ngầm và mất index, dù bạn không viết `CAST`.

Sửa: truyền giá trị đúng kiểu của cột.

## 3. Đọc kế hoạch trên dữ liệu thử vài hàng

Bảng 10 hàng thì `SCAN` là cách nhanh nhất, và PostgreSQL thường bỏ qua index trong trường hợp đó.
Kết luận rút ra từ bảng nhỏ không áp dụng được cho bảng thật.

Sửa: xem kế hoạch trên dữ liệu có kích thước và tỷ lệ giống thật, sau khi đã `ANALYZE`.

## 4. Viết code phụ thuộc vào chữ trong kế hoạch

Tài liệu SQLite nói rõ `EXPLAIN QUERY PLAN` chỉ dành cho việc gỡ lỗi, và định dạng có thể đổi giữa
các phiên bản. Hãy đọc bằng mắt; đừng để ứng dụng phân tích chuỗi đó.

# Tóm tắt

- Kế hoạch truy vấn cho biết cách cơ sở dữ liệu lấy dữ liệu, không phải kết quả.
- Trong phép nối, dòng trên là vòng ngoài, dòng dưới là vòng trong.
- Tìm theo thứ tự: `SCAN` nằm ở vòng trong hoặc trong truy vấn con, `SCAN` bảng lớn, rồi `TEMP B-TREE`.
- `SCAN ... USING INDEX` vẫn là đọc hết.
- Bộ tối ưu chọn theo thống kê; `ANALYZE` cập nhật thống kê.

Bài tiếp theo: `027-isolation-levels`, chuyện gì xảy ra khi nhiều giao dịch chạy cùng lúc.
