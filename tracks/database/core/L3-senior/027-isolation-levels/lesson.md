---
title: "Mức cô lập: giao dịch chạy cùng lúc thấy gì của nhau?"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L2-mid/019-transactions
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/transaction-iso.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html
  - https://sqlite.org/isolation.html
  - https://sqlite.org/rescode.html#busy_snapshot
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra dirty read, non-repeatable read, phantom và lost update từ một chuỗi thao tác.
2. Nêu bốn mức cô lập và mỗi mức chặn hiện tượng nào.
3. Giữ một báo cáo gồm nhiều truy vấn nhất quán bằng một ảnh chụp chung.
4. Sửa lỗi bán trùng hàng bằng `UPDATE` có điều kiện hoặc bằng cách thử lại cả giao dịch.

# Giải thích

Bài 019 giới thiệu chữ I trong ACID: giao dịch chạy cùng lúc không thấy việc dở dang của nhau. Thực
tế có nhiều mức "không thấy". Mức càng chặt thì càng dễ suy luận, nhưng các giao dịch càng dễ phải
chờ hoặc phải làm lại.

## Ba hiện tượng khi đọc

Giao dịch B đang đọc, giao dịch A đang ghi:

| Hiện tượng | Điều B thấy |
|---|---|
| **Dirty read** (đọc bẩn) | Dữ liệu A **chưa** `COMMIT` |
| **Non-repeatable read** | Đọc lại **cùng một hàng**, giá trị đã khác vì A vừa `COMMIT` |
| **Phantom** (hàng ma) | Chạy lại **cùng một điều kiện**, xuất hiện thêm hoặc mất hàng vì A vừa `COMMIT` |

## Bốn mức cô lập của chuẩn SQL

| Mức | Dirty read | Non-repeatable read | Phantom |
|---|---|---|---|
| `READ UNCOMMITTED` | có thể | có thể | có thể |
| `READ COMMITTED` | không | có thể | có thể |
| `REPEATABLE READ` | không | không | có thể |
| `SERIALIZABLE` | không | không | không |

`SERIALIZABLE` còn hứa nhiều hơn ba cột này: kết quả phải giống như các giao dịch chạy lần lượt theo
một thứ tự nào đó.

Chuẩn chỉ quy định mức tối thiểu, nên từng hệ làm khác nhau:

- PostgreSQL mặc định `READ COMMITTED`. `READ UNCOMMITTED` của nó chạy như `READ COMMITTED`, và
  `REPEATABLE READ` chặn luôn phantom.
- MySQL (InnoDB) mặc định `REPEATABLE READ`.
- SQLite chỉ có `SERIALIZABLE`, trừ một chế độ đặc biệt ta dùng bên dưới để tạo dirty read.

## Ảnh chụp

Nhiều hệ cài đặt cô lập bằng **ảnh chụp** (snapshot): người đọc thấy dữ liệu đúng như ở một thời điểm,
dù người khác đang ghi. Khác biệt giữa hai mức hay dùng nằm ở lúc chụp:

- `READ COMMITTED` trong PostgreSQL: mỗi **câu lệnh** một ảnh mới.
- `REPEATABLE READ` trong PostgreSQL: cả **giao dịch** một ảnh.

# Ví dụ

Các ví dụ dùng hai kết nối A và B tới cùng một file SQLite ở chế độ WAL (`shop_db.py`). Kho ban đầu có
10 cây bút và 5 cuốn sách:

```python
"""Create a small WAL database file and open connections to it."""
import os
import sqlite3


def connect(path):
    # isolation_level=None: only our own BEGIN and COMMIT start and end transactions.
    return sqlite3.connect(path, isolation_level=None, timeout=0.2)


def create(folder):
    path = os.path.join(folder, "shop.db")
    conn = connect(path)
    conn.execute("PRAGMA journal_mode = WAL")
    conn.executescript("""
        CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, stock INTEGER NOT NULL);
        INSERT INTO products VALUES (1, 'Pen', 10), (2, 'Book', 5);
    """)
    conn.close()
    return path


def stock(conn, product_id):
    return conn.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()[0]


def count(conn):
    return conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
```

## Ví dụ mẫu (I Do)

### Dirty read

`dirty_read.py` bật chế độ shared cache kèm `read_uncommitted`, chỉ để thấy hiện tượng:

```python
"""Dirty read: B sees a change that A later rolls back."""
import sqlite3

URI = "file:shop?mode=memory&cache=shared"
a = sqlite3.connect(URI, uri=True, isolation_level=None)
b = sqlite3.connect(URI, uri=True, isolation_level=None)
a.executescript("CREATE TABLE products (id INTEGER PRIMARY KEY, stock INTEGER); INSERT INTO products VALUES (1, 10);")
b.execute("PRAGMA read_uncommitted = ON")

a.execute("BEGIN")
a.execute("UPDATE products SET stock = 0 WHERE id = 1")
print("B reads:", b.execute("SELECT stock FROM products WHERE id = 1").fetchone()[0])
a.execute("ROLLBACK")
print("B reads:", b.execute("SELECT stock FROM products WHERE id = 1").fetchone()[0])
```

```
B reads: 0
B reads: 10
```

B đọc thấy hết hàng, nhưng A đã hủy: con số 0 chưa từng tồn tại chính thức. Nếu B kịp từ chối một khách
vì "hết hàng" thì quyết định đó sai.

### Ảnh theo câu lệnh và ảnh theo giao dịch

`demo.py` cho B đọc hai lần, còn A `COMMIT` ở giữa. A bán 3 cây bút và thêm một sản phẩm mới. B ghi lại
cặp (số bút, số sản phẩm):

```python
"""Non-repeatable read and phantom: one snapshot per statement or per transaction."""
import tempfile

from shop_db import connect, count, create, stock


def report(path, one_snapshot):
    """B reads twice; A commits two changes in between."""
    a, b = connect(path), connect(path)
    if one_snapshot:
        b.execute("BEGIN")
    before = (stock(b, 1), count(b))
    a.execute("BEGIN")
    a.execute("UPDATE products SET stock = stock - 3 WHERE id = 1")
    a.execute("INSERT INTO products (name, stock) VALUES ('Ruler', 8)")
    a.execute("COMMIT")
    after = (stock(b, 1), count(b))
    if one_snapshot:
        b.execute("COMMIT")
    a.close()
    b.close()
    return before, after


for one_snapshot in (False, True):
    with tempfile.TemporaryDirectory() as folder:
        before, after = report(create(folder), one_snapshot)
    name = "one snapshot per transaction" if one_snapshot else "one snapshot per statement"
    print(name)
    print("  first read :", before)
    print("  second read:", after)
```

```
one snapshot per statement
  first read : (10, 2)
  second read: (7, 3)
one snapshot per transaction
  first read : (10, 2)
  second read: (10, 2)
```

- Lần đầu, B không mở giao dịch, nên mỗi `SELECT` có ảnh riêng, giống cách `READ COMMITTED` hoạt động.
  Số bút đổi từ 10 thành 7 là non-repeatable read. Số sản phẩm đổi từ 2 thành 3 là phantom.
- Lần sau, B có `BEGIN`, nên cả hai lần đọc dùng chung một ảnh. A vẫn ghi được, B không phải chờ.

### Ảnh cũ thì không được ghi

Giữ ảnh cũ rồi ghi dựa trên nó là nguy hiểm. `broken_stale_snapshot.py` cho B đọc, A bán hàng, rồi B
mới ghi:

```python
"""A transaction that wants to write after its snapshot became old is refused."""
import sqlite3
import tempfile

from shop_db import connect, create, stock

with tempfile.TemporaryDirectory() as folder:
    path = create(folder)
    a, b = connect(path), connect(path)
    b.execute("BEGIN")
    seen = stock(b, 1)
    a.execute("UPDATE products SET stock = stock - 3 WHERE id = 1")
    try:
        b.execute("UPDATE products SET stock = ? WHERE id = 1", (seen - 4,))
    except sqlite3.OperationalError as error:
        print("ERROR:", error, "|", error.sqlite_errorname)
        b.execute("ROLLBACK")
    print("stock left:", stock(b, 1))
    a.close()
    b.close()
```

```
ERROR: database is locked | SQLITE_BUSY_SNAPSHOT
stock left: 7
```

SQLite từ chối, vì B tính `10 - 4` từ con số đã cũ. PostgreSQL ở mức `REPEATABLE READ` cũng từ chối, với
thông báo `could not serialize access due to concurrent update`.

Đây không phải sự cố, mà là phần việc của ứng dụng: **làm lại cả giao dịch từ đầu**, kể cả bước đọc
(`retry.py`):

```python
def buy(conn, product_id, quantity, attempts=3, after_read=lambda: None):
    """Return True when sold, False when there is not enough stock."""
    for attempt in range(1, attempts + 1):
        conn.execute("BEGIN")
        try:
            left = stock(conn, product_id)
            after_read()
            if left < quantity:
                conn.execute("ROLLBACK")
                return False
            conn.execute("UPDATE products SET stock = ? WHERE id = ?", (left - quantity, product_id))
            conn.execute("COMMIT")
            return True
        except sqlite3.OperationalError as error:
            conn.execute("ROLLBACK")
            if error.sqlite_errorname != "SQLITE_BUSY_SNAPSHOT" or attempt == attempts:
                raise
            print(f"attempt {attempt}: stale snapshot, read again")
```

```
attempt 1: stale snapshot, read again
sold: True | stock left: 3
```

Vì sao viết như vậy:

- `stock(...)` nằm **trong** vòng lặp. Thử lại mà dùng số cũ thì vẫn sai.
- Chỉ thử lại đúng loại lỗi ảnh cũ. Lỗi khác, như sai tên bảng, thử lại bao nhiêu lần cũng vô ích.
- Có giới hạn số lần. `after_read` chỉ là chỗ để ví dụ và test chen A vào giữa.

## Cùng làm (We Do): báo cáo khớp số

Báo cáo in tổng kho rồi in từng dòng. Nếu có người bán hàng giữa hai truy vấn thì tổng không khớp với
các dòng. Điền chỗ trống:

```python
def stock_report(conn):
    conn.execute("____")
    total = conn.execute("SELECT SUM(stock) FROM products").fetchone()[0]
    rows = conn.execute("SELECT name, stock FROM products ORDER BY id").fetchall()
    conn.execute("____")
    return total, rows
```

Gợi ý: hai truy vấn này cần nhìn cùng một thời điểm. Thứ gì quyết định phạm vi của một ảnh?

Đáp án (`we_do.py`, thêm `between` để chen một lần bán vào giữa):

```python
def stock_report(conn, between=lambda: None):
    conn.execute("BEGIN")
    total = conn.execute("SELECT SUM(stock) FROM products").fetchone()[0]
    between()
    rows = conn.execute("SELECT name, stock FROM products ORDER BY id").fetchall()
    conn.execute("COMMIT")
    return total, rows
```

```
total: 15 | sum of rows: 15
```

Trên PostgreSQL, chỉ `BEGIN` thì chưa đủ vì mặc định là `READ COMMITTED`. Phải viết
`BEGIN ISOLATION LEVEL REPEATABLE READ`.

## Tự làm (You Do)

1. Viết `buy_atomic(conn, product_id, quantity)` bán hàng bằng **một** câu `UPDATE`, không đọc trước, và
   trả về `False` khi không đủ hàng. Lời giải: `you_do_1.py`.
2. Với mỗi tình huống, gọi tên hiện tượng:
   a) đếm đơn hôm nay hai lần, lần sau nhiều hơn 1;
   b) đọc số dư 500, đọc lại thấy 300;
   c) thấy một đơn hàng, sau đó đơn biến mất vì phía kia `ROLLBACK`.
3. Trong `demo.py`, bỏ `b.execute("BEGIN")` nhưng giữ `one_snapshot=True`. Lỗi nào xuất hiện ở
   `COMMIT`, và vì sao?

Lời giải bài 1:

```python
def buy_atomic(conn, product_id, quantity):
    cursor = conn.execute(
        "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
        (quantity, product_id, quantity),
    )
    return cursor.rowcount == 1
```

```
True True False
stock left: 3
```

`test_isolation.py` kiểm tra hàm này cùng `retry.py` và `we_do.py`.

Lời giải bài 2: a) phantom, b) non-repeatable read, c) dirty read.

Lời giải bài 3: `cannot commit - no transaction is active`, vì không có `BEGIN` thì mỗi lệnh đã tự chốt.

# Lỗi hay gặp

## 1. Đọc, tính trong code, rồi ghi đè

`misconception_lost_update.py` có hai người mua cùng lúc, một người mua 3, một người mua 4:

```python
"""Lost update: two buyers read 10, then both write their own result."""
import tempfile

from shop_db import connect, create, stock

with tempfile.TemporaryDirectory() as folder:
    path = create(folder)
    a, b = connect(path), connect(path)
    seen_by_a = stock(a, 1)
    seen_by_b = stock(b, 1)
    a.execute("UPDATE products SET stock = ? WHERE id = 1", (seen_by_a - 3,))
    b.execute("UPDATE products SET stock = ? WHERE id = 1", (seen_by_b - 4,))
    print("sold 3 + 4, stock left:", stock(a, 1))
    a.close()
    b.close()
```

```
sold 3 + 4, stock left: 6
```

Bán 7 cây mà kho chỉ giảm 4. Không có lỗi nào được báo.

Vì sao: cả hai cùng đọc 10. B ghi `10 - 4` đè lên kết quả của A. Hiện tượng này gọi là **lost update**.
Mỗi lệnh tự là một giao dịch, nên cơ sở dữ liệu không biết phép ghi dựa vào lần đọc trước đó.

Sửa: dùng `SET stock = stock - ?` kèm điều kiện (bài tập 1), hoặc đọc và ghi trong cùng một giao dịch rồi
thử lại khi bị từ chối (`retry.py`).

## 2. Tưởng `BEGIN` là đủ trên mọi hệ

Cùng đoạn "đọc, tính, ghi" đặt trong `BEGIN ... COMMIT` thì SQLite từ chối ghi. PostgreSQL ở mức mặc định
`READ COMMITTED` thì **không** báo lỗi: lệnh `UPDATE ... SET stock = 6` vẫn chạy và đè mất lần bán kia.

Sửa: biết mức mặc định của hệ bạn dùng, và chọn cách chống lost update rõ ràng thay vì trông vào `BEGIN`.

## 3. Đặt mọi thứ ở `SERIALIZABLE` rồi quên thử lại

Mức chặt nhất giữ kết quả đúng bằng cách từ chối bớt giao dịch. Ứng dụng không có code thử lại sẽ trả
lỗi cho người dùng khi đông khách.

Sửa: đã chọn `REPEATABLE READ` hoặc `SERIALIZABLE` cho giao dịch có ghi thì viết luôn vòng thử lại.

# Tóm tắt

- Dirty read thấy dữ liệu chưa chốt; non-repeatable read thấy một hàng đổi giá trị; phantom thấy tập
  hàng thay đổi.
- Bốn mức, từ lỏng tới chặt: `READ UNCOMMITTED`, `READ COMMITTED`, `REPEATABLE READ`, `SERIALIZABLE`.
- Cùng tên mức nhưng mỗi hệ làm khác nhau; mức mặc định cũng khác.
- Báo cáo nhiều truy vấn cần một ảnh chụp chung.
- Ghi dựa trên số cũ gây lost update: dùng `UPDATE` có điều kiện hoặc thử lại cả giao dịch.

Bài tiếp theo: `028-locking-deadlock`, khi hai giao dịch chờ khóa của nhau.
