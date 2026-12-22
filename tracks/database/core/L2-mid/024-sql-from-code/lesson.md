---
title: "SQL từ code: tham số ràng buộc và SQL injection"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/019-transactions
status: verified
scene3d: null
sources:
  - https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
  - https://docs.python.org/3/library/sqlite3.html#sqlite3-placeholders
  - https://docs.python.org/3/library/sqlite3.html#sqlite3-connection-context-manager
  - https://peps.python.org/pep-0249/  # paramstyle
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích SQL injection bằng cách chỉ ra câu SQL thật sự được chạy.
2. Truyền giá trị vào SQL bằng tham số ràng buộc trong Python.
3. Ghi dữ liệu trong giao dịch và đọc `lastrowid`, `rowcount`.
4. Xử lý an toàn hai chỗ tham số không dùng trực tiếp được: danh sách `IN` và tên cột.

# Giải thích

Từ đầu track tới giờ, câu SQL do chính bạn viết. Trong ứng dụng thật, một phần của câu đó đến từ
người dùng: ô tìm kiếm, email đăng nhập, id trên đường dẫn. Bài 019 đã gọi SQL từ Python với dấu
`?` mà chưa nói vì sao. Bài này trả lời.

## Dữ liệu biến thành lệnh

Ghép giá trị vào chuỗi SQL là trộn **lệnh** của bạn với **dữ liệu** của người khác. Cơ sở dữ liệu
nhận một chuỗi duy nhất và không biết đoạn nào do ai viết. Người dùng gõ một dấu nháy đơn là thoát
ra khỏi vùng dữ liệu, và phần còn lại được hiểu là lệnh. Đó là **SQL injection**.

Hậu quả gồm đọc được dữ liệu của người khác, đăng nhập không cần mật khẩu, sửa hoặc xóa dữ liệu.

## Tham số ràng buộc

Với **tham số ràng buộc** (bound parameter), câu SQL chứa dấu giữ chỗ và giá trị được gửi **riêng**:

```python
conn.execute("SELECT ... WHERE email = ?", (email,))
```

Câu SQL được phân tích cú pháp trước, khi chưa có giá trị. Giá trị đến sau chỉ có thể là dữ liệu,
dù bên trong có dấu nháy hay chữ `DROP TABLE`.

Dấu giữ chỗ tùy thư viện: `sqlite3` dùng `?` và `:name`; nhiều thư viện Python cho PostgreSQL và
MySQL dùng `%s`. Đừng nhầm `%s` này với phép ghép chuỗi: giá trị vẫn đi riêng ở đối số thứ hai.

# Ví dụ

Dữ liệu dùng chung (`shop_db.py`):

```python
"""Sample database shared by every example in this lesson."""
import sqlite3


def open_db():
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            is_admin INTEGER NOT NULL DEFAULT 0
        );
        INSERT INTO users (name, email, is_admin) VALUES
            ('Lan', 'lan@example.com', 0),
            ('Minh', 'minh@example.com', 0),
            ('Quản trị', 'admin@example.com', 1);
    """)
    return conn
```

## Ví dụ mẫu (I Do)

### Thấy lỗ hổng

`broken_injection.py` ghép chuỗi bằng f-string và in ra câu SQL:

```python
from shop_db import open_db


def find_user(conn, email):
    sql = f"SELECT name, email FROM users WHERE email = '{email}'"
    print("SQL:", sql)
    return conn.execute(sql).fetchall()


conn = open_db()
print(find_user(conn, "lan@example.com"))
print(find_user(conn, "' OR '1'='1"))
conn.close()
```

```
SQL: SELECT name, email FROM users WHERE email = 'lan@example.com'
[('Lan', 'lan@example.com')]
SQL: SELECT name, email FROM users WHERE email = '' OR '1'='1'
[('Lan', 'lan@example.com'), ('Minh', 'minh@example.com'), ('Quản trị', 'admin@example.com')]
```

Dòng `SQL:` thứ hai cho thấy tất cả. Dấu nháy đầu tiên của người dùng đóng chuỗi email lại, và
`OR '1'='1'` trở thành một phần của điều kiện. `'1'='1'` luôn đúng, nên mọi tài khoản lọt ra.

### Đóng lỗ hổng

`demo.py` chỉ đổi cách truyền giá trị:

```python
from shop_db import open_db


def find_user(conn, email):
    return conn.execute(
        "SELECT name, email FROM users WHERE email = ?", (email,)
    ).fetchall()


conn = open_db()
print(find_user(conn, "lan@example.com"))
print(find_user(conn, "' OR '1'='1"))
conn.close()
```

```
[('Lan', 'lan@example.com')]
[]
```

Cùng đầu vào đó giờ chỉ là một email kỳ lạ mà không ai có, nên kết quả rỗng.

### Ghi dữ liệu

```python
from shop_db import open_db

conn = open_db()

with conn:
    cursor = conn.execute(
        "INSERT INTO users (name, email) VALUES (:name, :email)",
        {"name": "O'Brien", "email": "obrien@example.com"},
    )
print("new id:", cursor.lastrowid)

try:
    with conn:
        conn.execute("UPDATE users SET name = ? WHERE id = ?", ("Tên mới", 1))
        conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Giả", "lan@example.com"))
except conn.IntegrityError as error:
    print("rolled back:", error)

print(conn.execute("SELECT id, name FROM users ORDER BY id").fetchall())
conn.close()
```

Kết quả của `writes.py`:

```
new id: 4
rolled back: UNIQUE constraint failed: users.email
[(1, 'Lan'), (2, 'Minh'), (3, 'Quản trị'), (4, "O'Brien")]
```

- `:name` là tham số có tên, dễ đọc khi có nhiều giá trị. Tên `O'Brien` có dấu nháy vẫn lưu đúng.
- `with conn:` tự `COMMIT` khi khối chạy xong và tự `ROLLBACK` khi có lỗi. Lệnh đổi tên Lan nằm cùng
  khối với lệnh bị lỗi nên cũng bị hủy. `with conn:` **không** đóng kết nối.
- `lastrowid` cho biết `id` vừa được tạo.

## Cùng làm (We Do): ô tìm kiếm

Tìm người có tên chứa từ khóa, có giới hạn số kết quả. Điền chỗ trống:

```python
def search_by_name(conn, keyword, limit=10):
    return conn.execute(
        "SELECT name FROM users WHERE name LIKE ____ ORDER BY name LIMIT ____",
        (____, ____),
    ).fetchall()
```

Gợi ý: hai dấu `%` của `LIKE` là một phần của **giá trị**, không phải của câu SQL.

Đáp án (`we_do_search.py`):

```python
from shop_db import open_db


def search_by_name(conn, keyword, limit=10):
    return conn.execute(
        "SELECT name FROM users WHERE name LIKE ? ORDER BY name LIMIT ?",
        (f"%{keyword}%", limit),
    ).fetchall()


conn = open_db()
print(search_by_name(conn, "n"))
print(search_by_name(conn, "n", limit=1))
print(search_by_name(conn, "' OR 1=1 --"))
conn.close()
```

```
[('Lan',), ('Minh',), ('Quản trị',)]
[('Lan',)]
[]
```

f-string ở đây an toàn, vì nó tạo ra giá trị gửi riêng chứ không tạo ra câu SQL. Nếu người dùng gõ
`%` thì `LIKE` vẫn hiểu là "ký tự bất kỳ"; việc này làm kết quả rộng hơn chứ không chạy được lệnh lạ.

## Tự làm (You Do)

Viết ba hàm trong một file, rồi chạy `python3 test_you_do.py`. Lời giải nằm trong `code/you_do.py`.

1. `rename_user(conn, user_id, new_name)`: đổi tên, trả về `True` chỉ khi có đúng một người được sửa.
2. `find_by_ids(conn, ids)`: tìm theo danh sách id có độ dài bất kỳ. Gợi ý: một dấu `?` chỉ giữ chỗ
   cho **một** giá trị. Danh sách rỗng thì trả về gì?
3. `list_users(conn, sort_by)`: sắp theo cột người dùng chọn. Đọc lỗi số 3 bên dưới trước khi làm.

Lời giải:

```python
"""Solutions for the three exercises."""

SORT_COLUMNS = {"name": "name", "email": "email"}


def rename_user(conn, user_id, new_name):
    """Exercise 1: return True only when a user was changed."""
    with conn:
        cursor = conn.execute("UPDATE users SET name = ? WHERE id = ?", (new_name, user_id))
    return cursor.rowcount == 1


def find_by_ids(conn, ids):
    """Exercise 2: one placeholder per value."""
    if not ids:
        return []
    placeholders = ", ".join("?" for _ in ids)
    sql = f"SELECT id, name FROM users WHERE id IN ({placeholders}) ORDER BY id"
    return conn.execute(sql, list(ids)).fetchall()


def list_users(conn, sort_by):
    """Exercise 3: a column name cannot be a parameter, so use an allowlist."""
    if sort_by not in SORT_COLUMNS:
        raise ValueError(f"cannot sort by {sort_by!r}")
    return conn.execute(f"SELECT name FROM users ORDER BY {SORT_COLUMNS[sort_by]}").fetchall()
```

Bài 2 vẫn ghép chuỗi, nhưng thứ được ghép chỉ là các dấu `?` do code sinh ra. Bài 3 chỉ ghép tên cột
lấy từ danh sách cho phép (allowlist) do chính bạn viết.

# Lỗi hay gặp

## 1. Đặt dấu nháy quanh `?`

`broken_quoted_placeholder.py` viết `WHERE email = '?'`:

```
ERROR: Incorrect number of bindings supplied. The current statement uses 0, and there are 1 supplied.
```

Vì sao: `'?'` là chuỗi có một dấu hỏi, không phải chỗ giữ. Câu SQL không có tham số nào mà lại nhận
được một.

Sửa: bỏ dấu nháy. Thư viện tự lo kiểu dữ liệu.

## 2. Quên dấu phẩy của tuple một phần tử

`broken_missing_comma.py` truyền `("lan@example.com")`:

```
ERROR: Incorrect number of bindings supplied. The current statement uses 1, and there are 15 supplied.
```

Vì sao: không có dấu phẩy thì đó chỉ là chuỗi trong ngoặc. Python coi chuỗi là một dãy ký tự, và email
này có 15 ký tự.

Sửa: viết `("lan@example.com",)`.

## 3. Dùng `?` cho tên cột

`misconception_order_by.py` so hai cách sắp theo email:

```python
from shop_db import open_db

conn = open_db()
print(conn.execute("SELECT name FROM users ORDER BY ?", ("email",)).fetchall())
print(conn.execute("SELECT name FROM users ORDER BY email").fetchall())
conn.close()
```

```
[('Lan',), ('Minh',), ('Quản trị',)]
[('Quản trị',), ('Lan',), ('Minh',)]
```

Không có lỗi, nhưng dòng đầu không được sắp theo email.

Vì sao: tham số luôn là **giá trị**. `ORDER BY 'email'` sắp theo một chuỗi cố định, giống nhau ở mọi
hàng, nên không sắp gì cả.

Sửa: chọn tên cột từ một allowlist, như `list_users`.

## 4. Tự viết hàm "làm sạch" chuỗi

Thay `'` bằng `''` rồi vẫn ghép chuỗi sẽ sót trường hợp, ví dụ khi giá trị nằm ở chỗ không có dấu
nháy: `WHERE id = {user_id}` với `user_id` là `1 OR 1=1`. OWASP xếp cách tự thoát ký tự vào loại rất
không khuyến khích.

Sửa: dùng tham số ràng buộc cho mọi giá trị, kể cả giá trị bạn tin là số.

# Tóm tắt

- SQL injection xảy ra khi dữ liệu được ghép vào chuỗi lệnh.
- Tham số ràng buộc gửi giá trị tách khỏi câu SQL, nên giá trị không bao giờ thành lệnh.
- `with conn:` tự chốt hoặc hủy giao dịch; `rowcount` và `lastrowid` cho biết kết quả ghi.
- `IN` cần một `?` cho mỗi giá trị.
- Tên bảng và tên cột không dùng tham số được: chọn từ allowlist.

Bài tiếp theo: `025-project-shop-orders`, gộp lược đồ, giao dịch, index và báo cáo vào một dự án.
