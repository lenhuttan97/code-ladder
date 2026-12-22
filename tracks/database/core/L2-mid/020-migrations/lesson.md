---
title: "Migration: đổi lược đồ có phiên bản và có đường lùi"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/019-transactions
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/ddl-alter.html
  - https://sqlite.org/lang_altertable.html  # what ALTER TABLE can and cannot do
  - https://sqlite.org/pragma.html#pragma_user_version
  - https://dev.mysql.com/doc/refman/8.4/en/implicit-commit.html  # DDL commits implicitly in MySQL
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao không sửa lược đồ bằng tay trên cơ sở dữ liệu thật.
2. Viết một migration gồm phần tiến (`up`) và phần lùi (`down`).
3. Chạy migration tiến và lùi bằng một công cụ nhỏ viết bằng Python.
4. Đổi tên một cột theo hai giai đoạn để ứng dụng đang chạy không bị lỗi.

# Giải thích

Bài 019 bảo đảm các thay đổi **dữ liệu** diễn ra trọn vẹn. Bài này làm điều tương tự với
**cấu trúc** bảng.

Bảng `customers` đang chạy thật và bạn cần thêm cột `email`. Gõ thẳng `ALTER TABLE` trên máy
chủ thì được ngay, nhưng máy của đồng nghiệp và máy chạy thử không có cột đó. Vài tháng sau,
không ai biết mỗi nơi đang ở trạng thái nào.

## Migration

**Migration** là một thay đổi lược đồ được viết thành file, đánh số, và lưu trong Git cùng với
code. Mỗi migration gồm:

- `up`: áp dụng thay đổi;
- `down`: đảo ngược thay đổi đó.

Chạy các file theo đúng thứ tự trên một cơ sở dữ liệu trống sẽ luôn ra cùng một lược đồ.

## Cơ sở dữ liệu tự nhớ phiên bản

Công cụ phải biết file nào đã chạy. SQLite có sẵn một ô số nguyên tên `user_version`, đọc và
ghi bằng `PRAGMA`. Các công cụ khác thường tạo một bảng riêng để ghi lại các migration đã chạy.
Ý tưởng là một: **phiên bản nằm trong chính cơ sở dữ liệu**.

## Mỗi migration một giao dịch

Migration có ba lệnh mà lệnh thứ ba lỗi thì lược đồ dở dang. Đặt tất cả trong một giao dịch,
**kèm cả việc ghi số phiên bản**, thì hoặc xong hết, hoặc như chưa chạy.

SQLite và PostgreSQL cho phép hủy hầu hết lệnh đổi cấu trúc. MySQL thì không: `CREATE TABLE`
và `ALTER TABLE` tự `COMMIT` ngay, nên trên MySQL mỗi migration chỉ nên có một lệnh đổi cấu
trúc.

# Ví dụ

## Ví dụ mẫu (I Do): ba migration và công cụ chạy

Thư mục `migrations/` có ba cặp file. Migration số 3 thêm email, điền giá trị cho hàng cũ rồi
mới bắt buộc duy nhất:

`migrations/003_add_email.up.sql`

```sql
ALTER TABLE customers ADD COLUMN email TEXT;
UPDATE customers SET email = 'unknown-' || id || '@example.com';
CREATE UNIQUE INDEX idx_customers_email ON customers (email);
```

`migrations/003_add_email.down.sql`

```sql
DROP INDEX idx_customers_email;
ALTER TABLE customers DROP COLUMN email;
```

Phần `down` làm ngược thứ tự: bỏ index trước, bỏ cột sau, vì không thể xóa cột đang có index
dùng tới.

Công cụ chạy (`migrate.py`):

```python
"""Apply or revert numbered SQL migrations; the version lives inside the database."""
import sqlite3
import sys
from pathlib import Path

MIGRATIONS = Path(__file__).parent / "migrations"


def current_version(conn):
    return conn.execute("PRAGMA user_version").fetchone()[0]


def find_script(folder, version, direction):
    matches = list(folder.glob(f"{version:03d}_*.{direction}.sql"))
    if len(matches) != 1:
        raise FileNotFoundError(f"need exactly one {direction} script for version {version}")
    return matches[0]


def run_step(conn, script, new_version):
    """Run one script and record the new version in the same transaction."""
    sql = script.read_text(encoding="utf-8")
    try:
        conn.executescript(f"BEGIN;\n{sql}\nPRAGMA user_version = {new_version};\nCOMMIT;")
    except sqlite3.Error:
        if conn.in_transaction:
            conn.execute("ROLLBACK")
        raise
    print(f"{script.name}: now at version {new_version}")


def migrate(conn, target, folder=MIGRATIONS):
    while current_version(conn) < target:
        version = current_version(conn) + 1
        run_step(conn, find_script(folder, version, "up"), version)
    while current_version(conn) > target:
        version = current_version(conn)
        run_step(conn, find_script(folder, version, "down"), version - 1)


if __name__ == "__main__":
    database, target = sys.argv[1], int(sys.argv[2])
    connection = sqlite3.connect(database, isolation_level=None)
    try:
        migrate(connection, target)
    finally:
        connection.close()
```

Lý do của từng quyết định:

- `migrate` chỉ nhận **phiên bản đích**. Nó tự biết phải tiến hay lùi, và gọi lại lần nữa thì
  không làm gì.
- `PRAGMA user_version = ...` nằm trong cùng giao dịch với file SQL, nên lược đồ và số phiên bản
  không thể lệch nhau.
- Khi lỗi, hàm hủy giao dịch rồi `raise` lại để quá trình triển khai dừng hẳn.

Chạy thử (`demo.py`): lên phiên bản 1, thêm dữ liệu, lên 3, chạy lại, rồi lùi về 1.

```python
import sqlite3

from migrate import current_version, migrate


def columns(conn):
    return [row[1] for row in conn.execute("PRAGMA table_info(customers)")]


conn = sqlite3.connect(":memory:", isolation_level=None)
migrate(conn, 1)
conn.execute("INSERT INTO customers (full_name) VALUES ('Lan'), ('Minh')")
migrate(conn, 3)
print(columns(conn))
print(conn.execute("SELECT * FROM customers").fetchall())

migrate(conn, 3)
print("run again: still at version", current_version(conn))

migrate(conn, 1)
print(columns(conn))
print(conn.execute("SELECT * FROM customers").fetchall())
conn.close()
```

```
001_create_customers.up.sql: now at version 1
002_add_phone.up.sql: now at version 2
003_add_email.up.sql: now at version 3
['id', 'full_name', 'phone', 'email']
[(1, 'Lan', None, 'unknown-1@example.com'), (2, 'Minh', None, 'unknown-2@example.com')]
run again: still at version 3
003_add_email.down.sql: now at version 2
002_add_phone.down.sql: now at version 1
['id', 'full_name']
[(1, 'Lan'), (2, 'Minh')]
```

Sau khi lùi, cột `phone` và `email` biến mất nhưng Lan và Minh vẫn còn. Để ý: email đã lưu thì
**mất hẳn**. `down` khôi phục cấu trúc, không khôi phục dữ liệu trong cột đã xóa.

`test_migrate.py` kiểm tra hai điều đáng kiểm nhất: bước nào cũng lùi được về đúng lược đồ
trước đó, và một file lỗi giữa chừng không để lại dấu vết.

## Cùng làm (We Do): đổi tên cột mà không làm sập ứng dụng

Cần đổi `full_name` thành `name`. Nếu đổi tên ngay, bản ứng dụng cũ còn đang chạy sẽ lỗi vì
không thấy `full_name`. Cách an toàn chia làm hai migration, gọi là **expand and contract** (mở
rộng rồi thu gọn):

```sql
-- Migration A (expand): both columns exist
ALTER TABLE customers ____;
UPDATE customers SET ____ = ____;

-- Deploy the new code; it writes both columns, then only the new one.

-- Migration B (contract): nobody uses the old column any more
ALTER TABLE customers ____;
```

Gợi ý: sau migration A, câu truy vấn của cả code cũ lẫn code mới đều phải chạy được.

Đáp án (`we_do_rename.py`):

```python
"""Rename full_name to name without breaking code that still uses the old column."""
import sqlite3

EXPAND = """
ALTER TABLE customers ADD COLUMN name TEXT;
UPDATE customers SET name = full_name;
"""
CONTRACT = "ALTER TABLE customers DROP COLUMN full_name;"

conn = sqlite3.connect(":memory:", isolation_level=None)
conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, full_name TEXT)")
conn.execute("INSERT INTO customers VALUES (1, 'Lan')")

conn.executescript(EXPAND)
print("old code:", conn.execute("SELECT full_name FROM customers").fetchall())
print("new code:", conn.execute("SELECT name FROM customers").fetchall())

conn.executescript(CONTRACT)
print("after contract:", conn.execute("SELECT * FROM customers").fetchall())
conn.close()
```

```
old code: [('Lan',)]
new code: [('Lan',)]
after contract: [(1, 'Lan')]
```

## Tự làm (You Do)

Viết cả `up` lẫn `down`. Lời giải nằm trong `code/you_do/`, và `test_migrate.py` chạy chúng tiến, lùi,
rồi tiến lại.

1. `004_create_addresses`: thêm bảng `addresses` (một khách có nhiều địa chỉ)
   kèm index cho khóa ngoại.
2. `005_add_status`: thêm cột `status` bắt buộc có giá trị, khách cũ nhận
   giá trị `active`.
3. Không cần code: migration "xóa cột `phone`" có `down` là "thêm cột `phone`". Lùi lại rồi thì
   còn thiếu gì, và nên làm gì trước khi chạy `up`?

Đáp án bài 3: cột trở lại nhưng rỗng. Trước khi xóa cần sao lưu, hoặc ngừng dùng cột một thời
gian rồi mới xóa.

# Lỗi hay gặp

## 1. Thêm cột `NOT NULL` vào bảng đã có dữ liệu

`broken_not_null.py` thử thêm cột bắt buộc, lần đầu không có giá trị mặc định:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, full_name TEXT NOT NULL)")
conn.execute("INSERT INTO customers (full_name) VALUES ('Lan')")
try:
    conn.execute("ALTER TABLE customers ADD COLUMN city TEXT NOT NULL")
except sqlite3.OperationalError as error:
    print("ERROR:", error)
conn.execute("ALTER TABLE customers ADD COLUMN city TEXT NOT NULL DEFAULT 'unknown'")
print(conn.execute("SELECT full_name, city FROM customers").fetchall())
conn.close()
```

```
ERROR: Cannot add a NOT NULL column with default value NULL
[('Lan', 'unknown')]
```

Vì sao: các hàng cũ chưa có giá trị cho cột mới, nên chúng vi phạm `NOT NULL` ngay khi cột xuất
hiện.

Sửa: thêm `DEFAULT`, hoặc thêm cột cho phép `NULL`, điền dữ liệu, rồi mới siết ràng buộc.

## 2. Sửa file migration đã chạy

Bạn sửa `002_add_phone.up.sql` sau khi đã triển khai. Máy chủ đang ở phiên bản 3 nên bỏ qua file
này, còn máy mới cài thì chạy bản đã sửa. Hai nơi cùng ghi "phiên bản 3" nhưng lược đồ khác nhau.

Sửa: file đã chạy ở nơi khác thì coi như đóng băng. Muốn thay đổi, viết `004_...`.

## 3. Gộp đổi tên cột và triển khai code vào một lúc

Giữa lúc cơ sở dữ liệu đã đổi và lúc bản code mới chạy xong, bản cũ vẫn nhận yêu cầu và truy vấn
một cột không còn tồn tại. Lỗi chỉ kéo dài vài phút nên rất khó tái hiện trên máy cá nhân.

Sửa: làm theo hai giai đoạn như phần Cùng làm.

# Tóm tắt

- Migration là thay đổi lược đồ viết thành file có đánh số, lưu trong Git.
- Phiên bản nằm trong chính cơ sở dữ liệu và được ghi cùng giao dịch với thay đổi.
- `down` khôi phục cấu trúc, không khôi phục dữ liệu đã xóa.
- Không sửa migration đã chạy; viết cái mới.
- Đổi tên hoặc xóa cột đang dùng thì chia hai giai đoạn: mở rộng, rồi thu gọn.

Bài tiếp theo: `021-views`, đặt tên cho một truy vấn phức tạp để dùng lại.
