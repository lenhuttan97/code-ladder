---
title: "Index: mục lục của bảng"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/017-normalization
status: verified
scene3d: null
sources:
  - https://use-the-index-luke.com/sql/anatomy
  - https://sqlite.org/queryplanner.html  # rowid lookup, index lookup, multi-column index
  - https://sqlite.org/eqp.html  # SCAN and SEARCH in EXPLAIN QUERY PLAN
  - https://sqlite.org/optoverview.html  # LIKE optimization
  - https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html
  - https://www.postgresql.org/docs/current/ddl-constraints.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao tìm bằng index nhanh hơn quét cả bảng.
2. Tạo index cho một truy vấn chậm và xác nhận nó được dùng bằng `EXPLAIN QUERY PLAN`.
3. Chọn đúng thứ tự cột cho index nhiều cột.
4. Nêu cái giá của index khi ghi và khi lưu trữ.

# Giải thích

Bài 017 tách dữ liệu ra nhiều bảng để không lưu trùng. Bảng lớn dần thì nảy ra câu hỏi mới:
tìm vài hàng trong 100 000 hàng thế nào cho nhanh?

## Không có index: đọc từng hàng

Với `WHERE customer_id = 42`, cơ sở dữ liệu không biết các đơn của khách 42 nằm ở đâu, nên
phải đọc hết bảng và kiểm tra từng hàng. Việc này gọi là **quét toàn bảng** (full table
scan). Bảng lớn gấp 10 thì tốn gấp khoảng 10.

## Có index: tra bảng đã sắp xếp

**Index** là một cấu trúc riêng, chứa giá trị của cột được chọn **đã sắp xếp**, kèm chỗ của
hàng tương ứng. Giống như mục lục cuối sách: tìm chữ cần tra theo thứ tự, rồi lật đúng trang.

Vì đã sắp xếp, mỗi bước tìm loại bỏ phần lớn dữ liệu còn lại. Đa số hệ quản trị lưu index
dạng **B-tree**, một cây thấp và rộng: bảng hàng triệu hàng cũng chỉ cần đi qua vài tầng.
Bài 033 mở B-tree ra xem bên trong.

## Khóa chính và `UNIQUE` đã có sẵn index

Cơ sở dữ liệu phải tra nhanh để biết giá trị có bị trùng không, nên `PRIMARY KEY` và
`UNIQUE` luôn có sẵn đường tra nhanh. **Khóa ngoại thì tùy hệ**: SQLite và PostgreSQL không
tự tạo index cho cột khóa ngoại, còn MySQL (InnoDB) thì có.

## Cái giá

Mỗi index là một bản sao đã sắp xếp của cột. Mỗi `INSERT`, `DELETE`, và `UPDATE` đụng tới cột
đó phải sửa thêm từng index. Index cũng chiếm đĩa. Vì vậy ta tạo index theo truy vấn thật,
không tạo cho mọi cột.

# Ví dụ

Mọi ví dụ dùng bảng `orders` có 100 000 đơn của 5000 khách (`setup.sql`). Phần
`WITH RECURSIVE` chỉ để sinh dữ liệu mẫu; bài 022 sẽ giải thích.

```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    created_on TEXT NOT NULL
);

WITH RECURSIVE numbers(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 100000
)
INSERT INTO orders
SELECT n,
       n % 5000 + 1,
       CASE WHEN n % 100 = 0 THEN 'pending' ELSE 'done' END,
       date('2026-01-01', '+' || (n % 300) || ' days')
FROM numbers;
```

## Ví dụ mẫu (I Do): tìm đơn của một khách

`EXPLAIN QUERY PLAN` đặt trước truy vấn để hỏi "bạn định tìm thế nào?" mà không chạy truy
vấn. Ta hỏi trước và sau khi tạo index (`demo.sql`):

```sql
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;

CREATE INDEX idx_orders_customer ON orders (customer_id);

EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;

SELECT COUNT(*) AS order_count FROM orders WHERE customer_id = 42;
```

```
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
-- id | parent | notused | detail
3 | 0 | 0 | SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
-- order_count
20
```

Đọc cột `detail`:

- `SCAN orders`: quét toàn bảng, xem 100 000 hàng.
- `SEARCH orders USING INDEX idx_orders_customer (customer_id=?)`: tra index, chỉ lấy đúng
  20 hàng của khách 42.

Truy vấn không đổi một chữ nào. Ta tạo index, còn việc dùng hay không do cơ sở dữ liệu quyết
định.

## Index nhiều cột: thứ tự cột quyết định

Màn hình "5 đơn mới nhất của khách" cần lọc theo khách **và** sắp theo ngày. Một index trên
`(customer_id, created_on)` phục vụ cả hai (`composite.sql`):

```sql
CREATE INDEX idx_orders_customer_date ON orders (customer_id, created_on);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 42 ORDER BY created_on DESC LIMIT 5;

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE created_on = '2026-03-01';
```

```
-- id | parent | notused | detail
5 | 0 | 0 | SEARCH orders USING INDEX idx_orders_customer_date (customer_id=?)
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
```

Danh bạ sắp theo họ rồi tới tên cũng như vậy: tìm mọi người họ Lê thì dễ, còn tìm mọi người
**tên** Lan thì phải đọc cả cuốn.

- Truy vấn đầu có `customer_id`, cột đứng đầu index, nên tra được. Các đơn của khách đó đã
  nằm sẵn theo ngày, nên không cần bước sắp xếp riêng.
- Truy vấn sau chỉ có `created_on`, cột đứng thứ hai, nên quay về `SCAN`.

Quy tắc khi chọn thứ tự: cột so sánh bằng (`=`) đứng trước, cột sắp xếp hoặc lọc khoảng đứng
sau.

## Đo cái được và cái mất

`measure.py` tạo hai file cùng 100 000 hàng, một file không có index và một file có 3 index,
rồi đo thời gian. Kết quả một lần chạy trên máy viết bài (số của bạn sẽ khác):

```
insert 100000 rows: no index 0.050s, 3 indexes 0.181s
100 lookups:        no index 0.209s, 3 indexes 0.0017s
file size:          no index 2648 KB, 3 indexes 7268 KB
```

Đọc nhanh hơn hẳn, đổi lại ghi chậm hơn và file lớn hơn.

## Cùng làm (We Do): đơn trong một ngày

Báo cáo ngày chạy `SELECT id FROM orders WHERE created_on = '2026-03-01'`. Dự đoán kế hoạch
trước và sau, rồi điền chỗ trống:

```sql
EXPLAIN QUERY PLAN SELECT id FROM orders WHERE created_on = '2026-03-01';   -- ____ orders

CREATE INDEX idx_orders_created_on ON ____ (____);

EXPLAIN QUERY PLAN SELECT id FROM orders WHERE created_on = '2026-03-01';   -- ____ orders ...
```

Gợi ý: index phục vụ cột nằm trong `WHERE`, không phải cột nằm sau `SELECT`.

Đáp án (`we_do.sql`):

```sql
EXPLAIN QUERY PLAN SELECT id FROM orders WHERE created_on = '2026-03-01';

CREATE INDEX idx_orders_created_on ON orders (created_on);

EXPLAIN QUERY PLAN SELECT id FROM orders WHERE created_on = '2026-03-01';
```

```
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
-- id | parent | notused | detail
2 | 0 | 0 | SEARCH orders USING COVERING INDEX idx_orders_created_on (created_on=?)
```

Chữ `COVERING` nghĩa là index đã chứa đủ mọi cột cần lấy (`id` luôn đi kèm trong index của
SQLite), nên không phải đọc bảng nữa.

## Tự làm (You Do)

Đoán kết quả `EXPLAIN QUERY PLAN` trước khi chạy. Lời giải nằm trong `code/`.

1. `you_do_1.sql`: tạo bảng `users` có `email UNIQUE`, không tạo thêm index nào. Tìm theo
   `email` và theo `id` sẽ là `SCAN` hay `SEARCH`?
2. `you_do_2.sql`: màn hình "đơn đang chờ, cũ nhất trước" lọc `status = 'pending'` và sắp
   theo `created_on`. Tạo **một** index để không cần bước sắp xếp riêng.
3. `you_do_3.sql`: lấy các đơn trong tháng 3/2026 sao cho index trên `created_on` được dùng.

Kết quả đúng của bài 2 (không có dòng `USE TEMP B-TREE FOR ORDER BY`):

```
-- id | parent | notused | detail
3 | 0 | 0 | SEARCH orders USING COVERING INDEX idx_orders_status_date (status=?)
```

# Lỗi hay gặp

## 1. Bọc cột trong hàm

`misconception_function.sql` cũng lấy đơn tháng 3, và cột đã có index:

```sql
CREATE INDEX idx_orders_created_on ON orders (created_on);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE strftime('%Y-%m', created_on) = '2026-03';
```

```
-- id | parent | notused | detail
2 | 0 | 0 | SCAN orders
```

Vẫn là `SCAN`.

Vì sao: index sắp theo `created_on`, không sắp theo kết quả của `strftime(...)`. Cơ sở dữ
liệu phải tính hàm cho từng hàng.

Sửa: để cột đứng một mình và viết điều kiện thành khoảng, như `you_do_3.sql`:

```
-- id | parent | notused | detail
3 | 0 | 0 | SEARCH orders USING INDEX idx_orders_created_on (created_on>? AND created_on<?)
```

## 2. `LIKE '%từ%'` và mong index giúp

`misconception_like.sql` thử hai mẫu tìm trên cùng một cột có index:

```sql
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT COLLATE NOCASE NOT NULL);
CREATE INDEX idx_products_name ON products (name);

EXPLAIN QUERY PLAN SELECT * FROM products WHERE name LIKE 'but%';
EXPLAIN QUERY PLAN SELECT * FROM products WHERE name LIKE '%but%';
```

```
-- id | parent | notused | detail
2 | 0 | 0 | SEARCH products USING COVERING INDEX idx_products_name (name>? AND name<?)
-- id | parent | notused | detail
2 | 0 | 0 | SCAN products
```

Vì sao: mục lục giúp tìm từ **bắt đầu** bằng "but", không giúp tìm từ **chứa** "but". Với
mẫu thứ hai, cơ sở dữ liệu quay về đọc hết bảng.

Sửa: dùng mẫu có phần đầu cố định, hoặc dùng tìm kiếm toàn văn (full-text search) khi cần tìm
giữa chuỗi. Trong SQLite, `LIKE` không phân biệt hoa thường nên cột cần `COLLATE NOCASE` thì
index mới dùng được; PostgreSQL và MySQL có quy tắc riêng.

## 3. Tạo index cho mọi cột "cho chắc"

Bảng đo ở trên cho thấy ba index làm việc ghi chậm đi rõ rệt. Cột chỉ có vài giá trị, như
`status`, thường cũng ít lợi: nếu 99% đơn là `done` thì tìm `done` qua index còn phải đọc gần
hết bảng.

Sửa: bắt đầu từ truy vấn chậm, tạo index cho nó, kiểm tra bằng `EXPLAIN QUERY PLAN`, và xóa
index không truy vấn nào dùng (`DROP INDEX`).

# Tóm tắt

- Index là bản sao đã sắp xếp của một hay nhiều cột, giúp tìm mà không quét cả bảng.
- `SCAN` là đọc hết, `SEARCH` là tra thẳng tới chỗ cần.
- Index `(a, b)` giúp lọc theo `a`, hoặc `a` và `b`; không giúp tra thẳng khi chỉ có `b`.
- Bọc cột trong hàm hoặc dùng `LIKE '%...'` khiến index không tra được.
- Mỗi index làm ghi chậm hơn và tốn đĩa, nên chỉ tạo theo truy vấn thật.

Bài tiếp theo: `019-transactions`, cách bảo đảm nhiều lệnh ghi cùng thành công hoặc cùng
không xảy ra.
