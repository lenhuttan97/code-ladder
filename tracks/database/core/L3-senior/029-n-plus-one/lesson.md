---
title: "N+1: hàng trăm truy vấn ẩn sau một vòng lặp"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L2-mid/024-sql-from-code
  - tracks/database/core/L3-senior/026-explain-basics
status: verified
scene3d: null
sources:
  - https://use-the-index-luke.com/sql/join/nested-loops-join-n1-problem
  - https://docs.python.org/3/library/sqlite3.html#sqlite3.Connection.set_trace_callback
  - https://sqlite.org/np1queryprob.html
  - https://docs.djangoproject.com/en/stable/ref/models/querysets/#prefetch-related
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra N+1 khi đọc log SQL.
2. Giải thích vì sao ORM dễ tạo ra N+1 mà code không lộ.
3. Sửa N+1 bằng một `JOIN` hoặc bằng hai truy vấn theo lô.
4. Viết test chặn số truy vấn để lỗi không quay lại.

# Giải thích

Bài 026 giúp một truy vấn chạy nhanh. Nhưng một trang có thể chậm dù **mọi** truy vấn đều nhanh, vì nó chạy
quá nhiều truy vấn.

## N+1 là gì

Lấy danh sách N khách bằng 1 truy vấn, rồi với mỗi khách lại chạy 1 truy vấn lấy đơn. Tổng là **N + 1**.

Mỗi truy vấn tới PostgreSQL hay MySQL phải đi qua mạng một vòng. Giả sử một vòng mất 1 ms, thì 501 truy vấn
đã mất hơn nửa giây chỉ để đi và về, dù cơ sở dữ liệu trả lời tức thì.

SQLite chạy ngay trong tiến trình của ứng dụng, không qua mạng, nên N+1 ở đó ít hại hơn nhiều. Bài này dùng
SQLite để **đếm** truy vấn, không để đo thời gian.

## Vì sao ORM dễ gây ra

**ORM** (object-relational mapping) là thư viện biến hàng trong bảng thành đối tượng. Nhiều ORM dùng
**lazy loading**: chỉ khi code đụng tới `customer.orders` thì truy vấn mới chạy. Dòng code trông như đọc một
thuộc tính, và không có chữ SQL nào để nghi ngờ.

## Hai cách sửa

- **JOIN**: một truy vấn trả về khách kèm đơn.
- **Theo lô** (batch): một truy vấn lấy khách, một truy vấn lấy đơn của **tất cả** khách đó bằng `IN`.

# Ví dụ

Dữ liệu có 5 khách, khách cuối chưa có đơn. `record_queries` ghi lại mọi câu SQL, giống log SQL của một ORM
(`shop_db.py`):

```python
"""Sample shop and a query log that works like the SQL log of an ORM."""
import sqlite3


def open_db(customer_count=5):
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
        CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers (id),
            total INTEGER NOT NULL
        );
        CREATE INDEX idx_orders_customer ON orders (customer_id);
    """)
    with conn:
        for customer_id in range(1, customer_count + 1):
            conn.execute("INSERT INTO customers VALUES (?, ?)", (customer_id, f"C{customer_id}"))
            # The last customer has no order.
            if customer_id < customer_count:
                conn.executemany(
                    "INSERT INTO orders (customer_id, total) VALUES (?, ?)",
                    [(customer_id, customer_id * 10), (customer_id, 5)],
                )
    return conn


def record_queries(conn):
    """Return a list that receives every SQL statement run from now on."""
    log = []
    conn.set_trace_callback(log.append)
    return log
```

## Ví dụ mẫu (I Do)

### Đọc log

Trang cần tên khách kèm các đơn (`broken_n_plus_one.py`):

```python
from shop_db import open_db, record_queries


def customers_with_orders(conn):
    result = {}
    for customer_id, name in conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall():
        rows = conn.execute("SELECT total FROM orders WHERE customer_id = ? ORDER BY id", (customer_id,))
        result[name] = [total for (total,) in rows]
    return result


if __name__ == "__main__":
    conn = open_db()
    log = record_queries(conn)
    print(customers_with_orders(conn))
    print("\n".join(log))
    print("queries:", len(log))
```

```
{'C1': [10, 5], 'C2': [20, 5], 'C3': [30, 5], 'C4': [40, 5], 'C5': []}
SELECT id, name FROM customers ORDER BY id
SELECT total FROM orders WHERE customer_id = 1 ORDER BY id
SELECT total FROM orders WHERE customer_id = 2 ORDER BY id
SELECT total FROM orders WHERE customer_id = 3 ORDER BY id
SELECT total FROM orders WHERE customer_id = 4 ORDER BY id
SELECT total FROM orders WHERE customer_id = 5 ORDER BY id
queries: 6
```

Dấu hiệu trong log: một truy vấn danh sách, theo sau là **cùng một câu** lặp lại, chỉ khác giá trị `id`. Từng
câu đều dùng index và rất nhanh, nên nhật ký truy vấn chậm (slow query log) không bắt được.

### Khi ORM che mất truy vấn

`lazy_orm.py` là một ORM tí hon. Thuộc tính `orders` chạy truy vấn mỗi lần được đọc:

```python
"""A tiny ORM: reading customer.orders runs a query, but the code does not show it."""
from shop_db import open_db, record_queries


class Customer:
    def __init__(self, conn, customer_id, name):
        self._conn = conn
        self.id = customer_id
        self.name = name

    @property
    def orders(self):
        rows = self._conn.execute("SELECT total FROM orders WHERE customer_id = ? ORDER BY id", (self.id,))
        return [total for (total,) in rows]


def all_customers(conn):
    rows = conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall()
    return [Customer(conn, *row) for row in rows]


if __name__ == "__main__":
    for size in (5, 50, 500):
        conn = open_db(size)
        log = record_queries(conn)
        report = {customer.name: sum(customer.orders) for customer in all_customers(conn)}
        print(f"{size} customers: {len(log)} queries")
```

```
5 customers: 6 queries
50 customers: 51 queries
500 customers: 501 queries
```

Biểu thức tạo `report` không có chữ `execute` nào, vậy mà số truy vấn tăng theo số khách. Máy lập trình viên có
5 khách nên không ai thấy gì; máy thật có 500.

### Sửa bằng JOIN

Một truy vấn lấy cả khách lẫn đơn (`with_join.py`):

```python
def customers_with_orders(conn):
    result = {}
    rows = conn.execute("""
        SELECT c.name, o.total
        FROM customers AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        ORDER BY c.id, o.id
    """)
    for name, total in rows:
        totals = result.setdefault(name, [])
        if total is not None:
            totals.append(total)
    return result
```

```
{'C1': [10, 5], 'C2': [20, 5], 'C3': [30, 5], 'C4': [40, 5], 'C5': []}
queries: 1
```

- `LEFT JOIN` giữ lại C5. Dùng `JOIN` thì khách chưa có đơn biến mất khỏi trang.
- Tên khách lặp lại ở mỗi đơn, nên code phải gom lại.
- `total is not None` bỏ hàng rỗng mà `LEFT JOIN` tạo cho C5.

## Cùng làm (We Do): sửa theo lô

Điền chỗ trống để chỉ còn đúng hai truy vấn:

```python
customers = conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall()
totals = {customer_id: [] for customer_id, _ in customers}
marks = ", ".join("?" for _ in ____)
rows = conn.execute(
    f"SELECT customer_id, total FROM orders WHERE customer_id ____ ({marks}) ORDER BY id",
    list(____),
)
for customer_id, total in rows:
    totals[____].append(total)
```

Gợi ý: truy vấn thứ hai phải lấy đơn của mọi khách cùng lúc. Vậy nhờ đâu mà code biết đơn nào của ai?

Đáp án (`we_do_batch.py`):

```python
def customers_with_orders(conn):
    customers = conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall()
    if not customers:
        return {}
    totals = {customer_id: [] for customer_id, _ in customers}
    marks = ", ".join("?" for _ in totals)
    rows = conn.execute(
        f"SELECT customer_id, total FROM orders WHERE customer_id IN ({marks}) ORDER BY id",
        list(totals),
    )
    for customer_id, total in rows:
        totals[customer_id].append(total)
    return {name: totals[customer_id] for customer_id, name in customers}
```

```
{'C1': [10, 5], 'C2': [20, 5], 'C3': [30, 5], 'C4': [40, 5], 'C5': []}
queries: 2
```

Danh sách rỗng được xử lý riêng ở đầu hàm: không có khách thì không cần hỏi đơn. Số tham số trong `IN` có giới
hạn tùy hệ, nên danh sách hàng chục nghìn `id` phải chia thành nhiều lô.

## Chọn cách nào?

| Tình huống | Chọn |
|---|---|
| Mỗi hàng có **một** đối tượng liên quan (đơn và khách của đơn) | JOIN |
| Mỗi hàng có **nhiều** đối tượng con | Theo lô, hoặc JOIN nếu chỉ có một loại con |
| Có hai loại con trở lên (đơn **và** địa chỉ) | Theo lô, mỗi loại một truy vấn |
| Chỉ cần tổng hoặc số đếm | `GROUP BY` trong SQL |

ORM có sẵn cả hai cách. Ví dụ trong Django, `select_related` dùng JOIN còn `prefetch_related` dùng truy vấn
theo lô.

## Tự làm (You Do)

Viết ba hàm sau. Lời giải nằm trong `code/you_do.py`, và `test_queries.py` kiểm tra chúng.

1. `spending(conn)`: tổng tiền của từng khách bằng **một** truy vấn, khách chưa mua có tổng 0.
2. `max_queries(conn, limit)`: dùng với `with`, báo `AssertionError` nếu khối bên trong chạy quá `limit` câu.
3. `latest_order(conn, page_size)`: đơn mới nhất của mỗi khách trên trang đầu, trong một truy vấn. Cẩn thận chỗ
   đặt `LIMIT`.

Lời giải:

```python
"""Solutions for the exercises."""
import contextlib

from shop_db import record_queries


def spending(conn):
    """Exercise 1: when only a total is needed, let the database add it up."""
    return dict(conn.execute("""
        SELECT c.name, COALESCE(SUM(o.total), 0)
        FROM customers AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        GROUP BY c.id
        ORDER BY c.id
    """))


@contextlib.contextmanager
def max_queries(conn, limit):
    """Exercise 2: fail when a block runs more than `limit` statements."""
    log = record_queries(conn)
    try:
        yield log
    finally:
        conn.set_trace_callback(None)
    if len(log) > limit:
        raise AssertionError(f"{len(log)} queries, limit is {limit}. First: {log[0]}")


def latest_order(conn, page_size):
    """Exercise 3: the latest order of each customer on one page, in one query."""
    return conn.execute("""
        SELECT c.name, MAX(o.id)
        FROM (SELECT id, name FROM customers ORDER BY id LIMIT ?) AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        GROUP BY c.id
        ORDER BY c.id
    """, (page_size,)).fetchall()
```

Ở bài 3, `LIMIT` nằm trong truy vấn con để giới hạn số **khách**. Đặt `LIMIT` sau một `JOIN` chưa gom nhóm thì
nó giới hạn số **hàng**, và một khách nhiều đơn có thể chiếm cả trang.

# Lỗi hay gặp

## 1. JOIN hai bảng con cùng lúc

`misconception_two_joins.py` lấy khách kèm cả đơn và địa chỉ. Khách 1 có 2 đơn và 3 địa chỉ:

```python
"""Joining two child tables at once multiplies their rows."""
from shop_db import open_db

conn = open_db()
conn.executescript("""
    CREATE TABLE addresses (customer_id INTEGER NOT NULL, city TEXT NOT NULL);
    INSERT INTO addresses VALUES (1, 'Hue'), (1, 'Hanoi'), (1, 'Da Nang');
""")
rows = conn.execute("""
    SELECT o.id, o.total, a.city
    FROM customers AS c
    JOIN orders AS o ON o.customer_id = c.id
    JOIN addresses AS a ON a.customer_id = c.id
    WHERE c.id = 1
""").fetchall()
print("rows:", len(rows))
print("sum of totals:", sum(total for _, total, _ in rows))
print("real sum:", conn.execute("SELECT SUM(total) FROM orders WHERE customer_id = 1").fetchone()[0])
```

```
rows: 6
sum of totals: 45
real sum: 15
```

Vì sao: mỗi đơn được ghép với mỗi địa chỉ, thành 2 × 3 = 6 hàng. Mỗi đơn bị đếm ba lần.

Sửa: tách thành hai truy vấn theo lô, một cho đơn, một cho địa chỉ.

## 2. Sửa N+1 bằng cách thêm index

Index làm từng truy vấn nhanh hơn, nhưng vẫn còn N + 1 vòng đi về. Ví dụ ở trên đã có sẵn
`idx_orders_customer` mà vẫn chạy 501 truy vấn.

Sửa: giảm số truy vấn trước. Index trên cột nối vẫn cần, vì `JOIN` và `IN` cũng dùng nó.

## 3. Nạp sẵn mọi quan hệ cho chắc

Bật nạp sẵn (eager loading) ở mọi nơi khiến trang chỉ cần tên khách cũng kéo về toàn bộ đơn. N+1 được thay bằng
lượng dữ liệu thừa.

Sửa: khai báo việc nạp sẵn ở từng truy vấn, theo đúng thứ trang đó hiển thị.

# Tóm tắt

- N+1 là một truy vấn danh sách cộng thêm một truy vấn cho mỗi phần tử.
- Dấu hiệu: log có cùng một câu SQL lặp lại, chỉ khác giá trị.
- Lazy loading của ORM làm truy vấn trông như đọc thuộc tính.
- Sửa bằng `JOIN`, bằng lô với `IN`, hoặc để SQL tính tổng.
- Test số truy vấn để lỗi không quay lại.

Bài tiếp theo: `030-backup-concepts`, lấy lại dữ liệu khi có sự cố.
