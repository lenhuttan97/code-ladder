---
title: "SQLite từ Python: kết nối, giao dịch và một lớp giữ SQL"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/033-context-managers
  - tracks/database/core/L2-mid/024-sql-from-code
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/sqlite3.html
  - https://docs.python.org/3/library/sqlite3.html#sqlite3-controlling-transactions
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mở, dùng và đóng kết nối SQLite đúng cách.
2. Đọc dữ liệu theo tên cột, và xử lý trường hợp không có hàng nào.
3. Gộp nhiều lệnh ghi vào một giao dịch bằng `with conn:`.
4. Gom mọi câu SQL vào một lớp repository trả về đối tượng Python, và test nó bằng cơ sở dữ liệu trong bộ nhớ.

# Giải thích

`database/core#024` đã giải thích vì sao phải dùng tham số `?`. Bài này nói về phía Python: vòng đời của kết nối, và cách giữ SQL không lan khắp chương trình.

## Hai loại `with`

Đây là chỗ hay nhầm nhất của module `sqlite3`:

| Viết | Làm gì khi hết khối |
|---|---|
| `with conn:` | **chốt** nếu ổn, **hủy** nếu có lỗi; **không** đóng kết nối |
| `with closing(conn):` | đóng kết nối; **không** chốt |

Vì vậy chương trình thường có cả hai: `closing` ở ngoài cùng, và `with conn:` quanh mỗi nhóm lệnh ghi.

Mặc định, `sqlite3` tự mở giao dịch trước `INSERT`, `UPDATE`, `DELETE`. Quên chốt thì dữ liệu mất khi đóng kết nối.

## Repository

Nếu câu SQL nằm ở mười file, đổi tên một cột là phải tìm cả mười. **Repository** là một lớp gom mọi câu SQL về một bảng. Phần còn lại của chương trình gọi `books.find(3)` và nhận về một `Book`, không biết phía sau là
SQLite hay thứ khác.

# Ví dụ

## Ví dụ mẫu (I Do)

### Kết nối, ghi, đọc

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL, price INTEGER NOT NULL)")

    with conn:
        conn.executemany(
            "INSERT INTO books (title, price) VALUES (?, ?)",
            [("Học SQL", 90_000), ("Học Git", 60_000), ("Học Python", 120_000)],
        )

    for row in conn.execute("SELECT id, title, price FROM books WHERE price < ? ORDER BY price", (100_000,)):
        print(row["id"], row["title"], row["price"])

    one = conn.execute("SELECT title FROM books WHERE id = ?", (99,)).fetchone()
    print("missing row:", one)
```

Kết quả của `demo.py`:

```
2 Học Git 60000
1 Học SQL 90000
missing row: None
```

- `row_factory = sqlite3.Row` cho phép đọc `row["title"]`. Mặc định mỗi hàng là tuple, và `row[1]` dễ sai khi đổi thứ tự cột.
- `executemany` chạy một câu lệnh với nhiều bộ tham số, nhanh hơn gọi `execute` trong vòng lặp.
- Lặp trực tiếp trên con trỏ sẽ đọc từng hàng (bài 031). `fetchall()` nạp hết vào danh sách.
- `fetchone()` trả về `None` khi không có hàng nào. Phải kiểm tra trước khi viết `[0]`.

### Giao dịch

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:
    conn.execute("CREATE TABLE stock (name TEXT PRIMARY KEY, quantity INTEGER CHECK (quantity >= 0))")
    with conn:
        conn.execute("INSERT INTO stock VALUES ('tea', 5), ('cake', 1)")

    try:
        with conn:
            conn.execute("UPDATE stock SET quantity = quantity - 2 WHERE name = 'tea'")
            conn.execute("UPDATE stock SET quantity = quantity - 2 WHERE name = 'cake'")
    except sqlite3.IntegrityError as error:
        print("rolled back:", error)

    print(conn.execute("SELECT * FROM stock").fetchall())
    print("connection still open:", conn.execute("SELECT 1").fetchone())
```

Kết quả của `transactions.py`:

```
rolled back: CHECK constraint failed: quantity >= 0
[('tea', 5), ('cake', 1)]
connection still open: (1,)
```

Trà đã bị trừ trước khi bánh báo lỗi, nhưng cả hai lệnh nằm chung khối `with conn:` nên trà trở về 5.

### Repository

`repository.py`:

```python
# module used by the tests
import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    title: str
    price: int
    id: int | None = None


class DuplicateTitle(Exception):
    pass


class BookRepository:
    """The only place that knows SQL; callers see Book objects."""

    def __init__(self, conn):
        self._conn = conn

    def create_schema(self):
        with self._conn:
            self._conn.execute(
                "CREATE TABLE IF NOT EXISTS books ("
                " id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, price INTEGER NOT NULL CHECK (price > 0))"
            )

    def add(self, book):
        try:
            with self._conn:
                cursor = self._conn.execute("INSERT INTO books (title, price) VALUES (?, ?)", (book.title, book.price))
        except sqlite3.IntegrityError as error:
            if error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_UNIQUE:
                raise DuplicateTitle(book.title) from error
            raise
        return Book(book.title, book.price, cursor.lastrowid)

    def find(self, book_id):
        row = self._conn.execute("SELECT title, price, id FROM books WHERE id = ?", (book_id,)).fetchone()
        return Book(*row) if row else None

    def cheaper_than(self, price):
        rows = self._conn.execute("SELECT title, price, id FROM books WHERE price < ? ORDER BY price, id", (price,))
        return [Book(*row) for row in rows]

    def change_price(self, book_id, price):
        """Return False when the book does not exist."""
        with self._conn:
            cursor = self._conn.execute("UPDATE books SET price = ? WHERE id = ?", (price, book_id))
        return cursor.rowcount == 1

    def import_all(self, books):
        """Add every book, or none of them."""
        with self._conn:
            self._conn.executemany("INSERT INTO books (title, price) VALUES (?, ?)", [(b.title, b.price) for b in books])
```

- Lớp **nhận** kết nối từ ngoài, nên test đưa vào `:memory:` còn chương trình thật đưa vào file.
- `add` trả về một `Book` mới có `id`, thay vì sửa đối tượng cũ.
- Lỗi trùng tên được đổi thành `DuplicateTitle`, có nghĩa với nơi gọi. `from error` giữ lại nguyên nhân gốc. Các lỗi khác được ném nguyên vẹn, không bị gọi nhầm là trùng tên.

## Cùng làm (We Do): test repository

Mỗi test cần một cơ sở dữ liệu sạch:

```python
def setUp(self):
    conn = sqlite3.connect(____)
    self.addCleanup(____)
    self.books = BookRepository(conn)
    self.books.____()

def test_change_price(self):
    saved = self.books.add(Book("Học Git", 60_000))
    self.assertTrue(self.books.change_price(saved.id, 50_000))
    self.____(self.books.change_price(99, 50_000))
```

Gợi ý: `UPDATE` một `id` không tồn tại có báo lỗi không? Hàm phải cho nơi gọi biết bằng cách nào?

Đáp án nằm trong `test_repository.py`:

```python
import sqlite3
import unittest

from repository import Book, BookRepository, DuplicateTitle


class RepositoryTest(unittest.TestCase):
    def setUp(self):
        conn = sqlite3.connect(":memory:")
        self.addCleanup(conn.close)
        self.books = BookRepository(conn)
        self.books.create_schema()

    def test_add_and_find(self):
        saved = self.books.add(Book("Học SQL", 90_000))
        self.assertEqual(self.books.find(saved.id), saved)
        self.assertIsNone(self.books.find(99))

    def test_errors(self):
        self.books.add(Book("Học SQL", 90_000))
        with self.assertRaises(DuplicateTitle):
            self.books.add(Book("Học SQL", 1))
        with self.assertRaises(sqlite3.IntegrityError):
            self.books.add(Book("Miễn phí", 0))

    def test_change_price(self):
        saved = self.books.add(Book("Học Git", 60_000))
        self.assertTrue(self.books.change_price(saved.id, 50_000))
        self.assertFalse(self.books.change_price(99, 50_000))
        self.assertEqual(self.books.cheaper_than(55_000), [Book("Học Git", 50_000, saved.id)])

    def test_import_is_all_or_nothing(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.books.import_all([Book("A", 1), Book("B", 2), Book("A", 3)])
        self.assertEqual(self.books.cheaper_than(1_000), [])


if __name__ == "__main__":
    unittest.main()
```

## Tự làm (You Do)

Che `repository.py` lại và tự viết các phương thức sau; chạy `test_repository.py` để kiểm tra.

1. `cheaper_than(price)`: trả về danh sách `Book`, rẻ nhất trước.
2. `import_all(books)`: thêm tất cả hoặc không thêm cuốn nào.
3. Thêm `delete(book_id)` trả về `True` hoặc `False`, và viết test cho cả hai trường hợp.
4. `change_price` nên nằm chung hay riêng giao dịch với việc ghi lịch sử giá? Viết phương thức làm cả hai.

# Lỗi hay gặp

```python
import os
import sqlite3
import tempfile
from contextlib import closing

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "shop.db")
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE t (n INTEGER)")
    conn.execute("INSERT INTO t VALUES (1)")
    conn.close()
    with closing(sqlite3.connect(path)) as conn:
        print("closed without commit:", conn.execute("SELECT COUNT(*) FROM t").fetchone()[0], "rows")

    with sqlite3.connect(path) as conn:
        pass
    print("with does not close:", conn.execute("SELECT 1").fetchone())
    conn.close()

with closing(sqlite3.connect(":memory:")) as conn:
    cursor = conn.execute("SELECT 1 UNION SELECT 2")
    print("first read:", cursor.fetchall(), "| second read:", cursor.fetchall())

first, second = sqlite3.connect(":memory:"), sqlite3.connect(":memory:")
first.execute("CREATE TABLE t (n INTEGER)")
try:
    second.execute("SELECT * FROM t")
except sqlite3.OperationalError as error:
    print("two :memory: databases:", error)
first.close()
second.close()
```

Kết quả của `misconceptions.py`:

```
closed without commit: 0 rows
with does not close: (1,)
first read: [(1,), (2,)] | second read: []
two :memory: databases: no such table: t
```

1. **Đóng mà không chốt.** Bảng còn đó nhưng hàng vừa thêm đã mất. Đặt lệnh ghi trong `with conn:`.
2. **Tưởng `with sqlite3.connect(...)` sẽ đóng kết nối.** Nó chỉ chốt hoặc hủy. Từ Python 3.13, kết nối không được đóng rõ ràng sẽ gây `ResourceWarning`.
3. **Đọc con trỏ hai lần.** Lần sau rỗng, giống generator.
4. **Hai kết nối tới `:memory:`.** Mỗi kết nối có cơ sở dữ liệu **riêng**. Test phải dùng chung một kết nối.

# Tóm tắt

- `with closing(conn)` để đóng, `with conn` để chốt hoặc hủy.
- Luôn dùng tham số `?`; `executemany` cho nhiều hàng.
- `fetchone()` có thể là `None`; `rowcount` cho biết `UPDATE` có trúng hàng nào không.
- Repository giữ mọi câu SQL ở một chỗ và trả về đối tượng.
- `:memory:` cho test nhanh và sạch, mỗi kết nối một cơ sở dữ liệu.

Bài tiếp theo: `044-project-tested-inventory`, ghép dataclass, SQLite, log và pytest thành một ứng dụng quản lý kho.
