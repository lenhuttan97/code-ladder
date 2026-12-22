---
title: "Mini-project: đơn hàng cửa hàng"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/018-indexes-basics
  - tracks/database/core/L2-mid/019-transactions
  - tracks/database/core/L2-mid/020-migrations
  - tracks/database/core/L2-mid/021-views
  - tracks/database/core/L2-mid/022-cte
  - tracks/database/core/L2-mid/023-window-functions
  - tracks/database/core/L2-mid/024-sql-from-code
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang.html
  - https://sqlite.org/lang_update.html  # UPDATE ... FROM
  - https://docs.python.org/3/library/sqlite3.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thiết kế lược đồ đơn hàng có ràng buộc, index và view, từ một bản yêu cầu.
2. Viết hàm đặt hàng và hủy đơn không bao giờ để lại dữ liệu dở dang.
3. Viết báo cáo doanh thu tháng có tổng lũy kế và khách mua nhiều nhất.
4. Viết test cho cả trường hợp đơn bị từ chối.

# Giải thích

Bài 024 đã gọi SQL từ Python an toàn. Dự án này không có cú pháp mới. Phần khó là quyết định dùng
công cụ nào ở đâu.

## Yêu cầu

1. Đặt hàng: một khách mua nhiều sản phẩm. Kho phải giảm tương ứng. Thiếu hàng dù chỉ một món thì từ
   chối cả đơn.
2. Hóa đơn cũ không được đổi khi giá sản phẩm thay đổi.
3. Hủy đơn: trả hàng về kho, và không hủy được hai lần.
4. Xem các đơn gần nhất của một khách, phải nhanh.
5. Báo cáo doanh thu từng tháng kèm lũy kế, và khách mua nhiều nhất mỗi tháng. Không tính đơn đã hủy.

## Từ yêu cầu đến công cụ

Che cột phải và tự trả lời trước:

| Yêu cầu | Công cụ | Bài |
|---|---|---|
| một đơn nhiều sản phẩm | bảng nối `order_items` | 016 |
| giá cũ giữ nguyên | cột `unit_price` trong `order_items` | 017 |
| đơn của một khách, mới nhất trước | index `(customer_id, ordered_on)` | 018 |
| tất cả hoặc không gì cả | giao dịch | 019 |
| tổng tiền đơn dùng ở nhiều nơi | view `order_totals` | 021 |
| báo cáo nhiều bước | CTE | 022 |
| lũy kế, hạng nhất mỗi tháng | window function | 023 |
| giá trị từ người dùng | tham số ràng buộc | 024 |

# Ví dụ

## Ví dụ mẫu (I Do): lược đồ và đặt hàng

`schema.sql`:

```sql
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    price INTEGER NOT NULL CHECK (price > 0),
    stock INTEGER NOT NULL CHECK (stock >= 0)
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    ordered_on TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'paid' CHECK (status IN ('paid', 'cancelled'))
);

CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price INTEGER NOT NULL CHECK (unit_price > 0),
    PRIMARY KEY (order_id, product_id)
);

CREATE INDEX idx_orders_customer_date ON orders (customer_id, ordered_on);
CREATE INDEX idx_order_items_product ON order_items (product_id);

CREATE VIEW order_totals AS
SELECT orders.id AS order_id, orders.customer_id, orders.ordered_on, orders.status,
       SUM(order_items.quantity * order_items.unit_price) AS total
FROM orders
JOIN order_items ON order_items.order_id = orders.id
GROUP BY orders.id;
```

- `CHECK (stock >= 0)` là lớp bảo vệ cuối. Dù code có lỗi, kho cũng không thể âm.
- Đơn đã hủy vẫn được giữ với `status = 'cancelled'`, vì xóa đi là mất lịch sử.
- Dự án thật sẽ đặt file này thành migration số 1 (bài 020). Ở đây lược đồ được tạo mới mỗi lần chạy.

Mở kết nối và quản lý giao dịch (`shop.py`):

```python
def open_shop(path=":memory:"):
    conn = sqlite3.connect(path, isolation_level=None)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript((Path(__file__).parent / "schema.sql").read_text(encoding="utf-8"))
    return conn


@contextmanager
def transaction(conn):
    conn.execute("BEGIN IMMEDIATE")
    try:
        yield
        conn.execute("COMMIT")
    except BaseException:
        conn.execute("ROLLBACK")
        raise
```

`transaction` gói mẫu `BEGIN`, `COMMIT`, `ROLLBACK` của bài 019 vào một chỗ, để hàm nào cũng viết
`with transaction(conn):` mà không thể quên nhánh hủy.

Đặt hàng:

```python
def place_order(conn, customer_id, ordered_on, items):
    """items maps product_id to quantity. Return the new order id."""
    if not items:
        raise OrderError("order has no items")
    with transaction(conn):
        if conn.execute("SELECT 1 FROM customers WHERE id = ?", (customer_id,)).fetchone() is None:
            raise OrderError(f"customer {customer_id} not found")
        order_id = conn.execute(
            "INSERT INTO orders (customer_id, ordered_on) VALUES (?, ?)", (customer_id, ordered_on)
        ).lastrowid
        for product_id, quantity in items.items():
            if quantity <= 0:
                raise OrderError("quantity must be positive")
            taken = conn.execute(
                "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
                (quantity, product_id, quantity),
            )
            if taken.rowcount != 1:
                raise OrderError(f"product {product_id}: not found or not enough stock")
            conn.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, unit_price) "
                "SELECT ?, id, ?, price FROM products WHERE id = ?",
                (order_id, quantity, product_id),
            )
    return order_id
```

Cách nghĩ ở những chỗ dễ sai:

- **Kiểm tra và trừ kho trong một lệnh.** `UPDATE ... WHERE id = ? AND stock >= ?` chỉ sửa khi còn đủ
  hàng, rồi `rowcount` cho biết có sửa được không. Nếu đọc kho bằng `SELECT` rồi mới `UPDATE`, hai
  khách cùng lúc có thể cùng thấy "còn 1".
- **Giá lấy từ cơ sở dữ liệu**, không nhận từ nơi gọi. `INSERT ... SELECT` chép giá hiện tại vào
  `unit_price`. Nhận giá từ trình duyệt thì khách tự đặt giá được.
- **`raise` bên trong `with`** là đủ để hủy tất cả: đơn đã chèn và kho đã trừ của các món trước.

Chạy thử (`demo.py`):

```python
from shop import (
    OrderError, best_customer_per_month, cancel_order, monthly_revenue, open_shop, place_order,
)

conn = open_shop()
conn.execute("INSERT INTO customers VALUES (1, 'Lan'), (2, 'Minh')")
conn.execute("INSERT INTO products VALUES (1, 'Vở', 10000, 20), (2, 'Bút bi', 5000, 10)")

place_order(conn, 1, "2026-01-10", {1: 5, 2: 2})
place_order(conn, 2, "2026-01-15", {1: 3})
place_order(conn, 2, "2026-02-01", {2: 4})
mistake = place_order(conn, 1, "2026-02-03", {1: 10})
cancel_order(conn, mistake)

try:
    place_order(conn, 1, "2026-02-05", {1: 1, 2: 99})
except OrderError as error:
    print("rejected:", error)

print("stock:", conn.execute("SELECT name, stock FROM products").fetchall())
print("orders:", conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
for row in monthly_revenue(conn):
    print("revenue:", row)
for row in best_customer_per_month(conn):
    print("best:", row)
conn.close()
```

```
rejected: product 2: not found or not enough stock
stock: [('Vở', 12), ('Bút bi', 4)]
orders: 4
revenue: ('2026-01', 90000, 90000)
revenue: ('2026-02', 20000, 110000)
best: ('2026-01', 'Lan', 60000)
best: ('2026-02', 'Minh', 20000)
```

Đơn bị từ chối có một món đủ hàng (Vở) và một món thiếu (Bút bi). Kho Vở vẫn là 12: việc trừ kho của
món đầu đã được hủy. Bảng có 4 đơn, gồm cả đơn đã hủy.

## Cùng làm (We Do)

### Hủy đơn

Hủy phải đổi trạng thái và trả hàng về kho. Điền chỗ trống:

```python
def cancel_order(conn, order_id):
    with ____:
        changed = conn.execute(
            "UPDATE orders SET status = 'cancelled' WHERE id = ? AND ____", (order_id,)
        )
        if ____:
            raise OrderError(f"order {order_id} is not a paid order")
        conn.execute(
            "UPDATE products SET stock = stock + ____ FROM order_items "
            "WHERE order_items.product_id = products.id AND order_items.order_id = ?",
            (order_id,),
        )
```

Gợi ý: nếu gọi hàm hai lần cho cùng một đơn, kho có được cộng hai lần không? Điều kiện nào ngăn việc
đó?

Đáp án:

```python
def cancel_order(conn, order_id):
    with transaction(conn):
        changed = conn.execute(
            "UPDATE orders SET status = 'cancelled' WHERE id = ? AND status = 'paid'", (order_id,)
        )
        if changed.rowcount != 1:
            raise OrderError(f"order {order_id} is not a paid order")
        conn.execute(
            "UPDATE products SET stock = stock + order_items.quantity FROM order_items "
            "WHERE order_items.product_id = products.id AND order_items.order_id = ?",
            (order_id,),
        )
```

### Doanh thu tháng

Báo cáo có hai bước: tổng mỗi tháng, rồi cộng dồn các tháng. Phác hai bước đó thành CTE trước khi xem
đáp án:

```python
def monthly_revenue(conn):
    """Rows of (month, revenue, running_total), cancelled orders excluded."""
    return conn.execute("""
        WITH months AS (
            SELECT substr(ordered_on, 1, 7) AS month, SUM(total) AS revenue
            FROM order_totals
            WHERE status = 'paid'
            GROUP BY month
        )
        SELECT month, revenue, SUM(revenue) OVER (ORDER BY month) AS running_total
        FROM months
        ORDER BY month
    """).fetchall()
```

## Tự làm (You Do)

Viết từng hàm rồi so với `you_do.py`. `test_shop.py` kiểm tra cả ba phần của dự án.

1. `recent_orders(conn, customer_id, limit=5)`: các đơn mới nhất của một khách kèm tổng tiền. Dùng view.
2. `best_sellers(conn, limit=3)`: sản phẩm bán chạy theo số lượng, chỉ tính đơn `paid`.
3. `best_customer_per_month(conn)`: khách chi nhiều nhất mỗi tháng. Hai người bằng nhau thì cả hai đều
   có mặt. Lời giải nằm trong `shop.py`.
4. Viết một test chứng minh rằng tăng giá sản phẩm không đổi tổng tiền đơn cũ. So với
   `test_order_takes_stock_and_keeps_price`.

Test quan trọng nhất của dự án chụp lại dữ liệu trước và sau một đơn bị từ chối:

```python
def test_rejected_order_changes_nothing(self):
    before = self.snapshot()
    ...
    self.assertEqual(self.snapshot(), before)
```

Một test chỉ kiểm tra "có ném lỗi" sẽ bỏ sót trường hợp ném lỗi nhưng kho đã bị trừ.

# Lỗi hay gặp

## 1. Cộng tổng đơn sau khi nối thêm bảng chi tiết

`misconception_join_total.py` có một đơn trị giá 15000, gồm hai món:

```python
from shop import open_shop, place_order

conn = open_shop()
conn.execute("INSERT INTO customers VALUES (1, 'Lan')")
conn.execute("INSERT INTO products VALUES (1, 'Vở', 10000, 20), (2, 'Bút bi', 5000, 10)")
place_order(conn, 1, "2026-01-10", {1: 1, 2: 1})

print("order total:", conn.execute("SELECT SUM(total) FROM order_totals").fetchone()[0])
print("joined total:", conn.execute("""
    SELECT SUM(order_totals.total)
    FROM order_totals
    JOIN order_items ON order_items.order_id = order_totals.order_id
""").fetchone()[0])
conn.close()
```

```
order total: 15000
joined total: 30000
```

Vì sao: nối với `order_items` làm đơn này xuất hiện hai lần, mỗi món một hàng, nên tổng bị cộng hai
lần.

Sửa: tính tổng ở mức đơn trước, và chỉ nối với bảng có tối đa một hàng cho mỗi đơn. Số liệu gấp đôi,
gấp ba bất thường thì nghi ngay chỗ `JOIN`.

## 2. Đọc kho rồi mới quyết định

```python
stock = conn.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()[0]
if stock >= quantity:
    conn.execute("UPDATE products SET stock = ? WHERE id = ?", (stock - quantity, product_id))
```

Vì sao sai: khi đoạn này không nằm trong giao dịch giành quyền ghi từ đầu, hai người có thể cùng đọc
`stock = 1` trước khi ai kịp ghi. Cả hai đều mua được, và kho về 0 thay vì báo hết hàng. Test chạy một
mình không bao giờ thấy lỗi này.

Sửa: đặt điều kiện vào chính lệnh `UPDATE`, như `place_order`.

## 3. Quên loại đơn đã hủy trong báo cáo

Mỗi báo cáo phải tự lọc `status = 'paid'`, nên quên một chỗ là doanh thu lệch mà không có lỗi nào.

Sửa: test báo cáo với ít nhất một đơn đã hủy, như `test_reports_ignore_cancelled_orders`. Nếu mọi báo
cáo đều cần lọc, tạo thêm view `paid_order_totals`.

# Tóm tắt

- Đi từ yêu cầu, chọn công cụ cho từng yêu cầu, rồi mới viết code.
- Ràng buộc trong lược đồ là lớp bảo vệ cuối khi code có lỗi.
- Kiểm tra và thay đổi trong cùng một lệnh `UPDATE`, rồi đọc `rowcount`.
- Test đơn bị từ chối phải kiểm tra rằng **không có gì** thay đổi.
- Nối thêm bảng chi tiết có thể làm nhân đôi tổng.

Bài tiếp theo: `026-explain-basics` (bậc L3), đọc kế hoạch truy vấn kỹ hơn để tìm chỗ chậm.
