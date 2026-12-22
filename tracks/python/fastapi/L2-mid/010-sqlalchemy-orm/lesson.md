---
title: "SQLAlchemy 2.0: bảng thành lớp, hàng thành đối tượng"
track: python/fastapi
level: L2
prereqs:
  - tracks/database/core/L1-junior/012-constraints
  - tracks/database/core/L2-mid/019-transactions
  - tracks/python/core/L2-mid/039-dataclasses
status: verified
scene3d: null
sources:
  - https://docs.sqlalchemy.org/en/20/orm/quickstart.html
  - https://docs.sqlalchemy.org/en/21/orm/quickstart.html
  - https://docs.sqlalchemy.org/en/21/orm/queryguide/relationships.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo model có kiểu, khóa ngoại và quan hệ.
2. Thêm, đọc, sửa, xóa qua `Session`, theo cú pháp 2.0.
3. Nhận ra và sửa vấn đề N+1 bằng `selectinload`.
4. Giải thích vòng đời của `Session`: khi nào ghi, khi nào chốt, khi nào phải `rollback`.

# Giải thích

`python/core#043` viết SQL bằng tay và đổi từng hàng thành dataclass. **ORM** (object-relational mapping) làm phần chuyển đổi đó: lớp ứng với bảng, thuộc tính ứng với cột, và bạn viết điều kiện bằng Python.

ORM không thay cho hiểu biết về SQL. Mỗi dòng Python vẫn thành một câu SQL, và bạn cần đoán được câu đó.

## Ba nhân vật

- **Engine**: giữ các kết nối. Mỗi ứng dụng có một.
- **Model**: lớp kế thừa `Base`. `Mapped[int]` là cột bắt buộc, `Mapped[str | None]` là cột cho phép `NULL`.
- **Session**: bàn làm việc. Nó nhớ những đối tượng bạn đã lấy hoặc thêm, và những gì đã đổi. Mỗi việc (mỗi request) có một session **ngắn**.

## Session ghi lúc nào?

```text
session.add(x)   nhớ, chưa gửi gì
flush            gửi INSERT/UPDATE, vẫn trong giao dịch (tự chạy trước mỗi truy vấn)
commit           flush rồi chốt giao dịch
rollback         hủy
```

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): tác giả và sách

`models.py`:

```python
# module: mapped classes
from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    books: Mapped[list["Book"]] = relationship(back_populates="author", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"
    __table_args__ = (CheckConstraint("price > 0"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    price: Mapped[int]
    subtitle: Mapped[str | None]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"), index=True)
    author: Mapped[Author] = relationship(back_populates="books")
```

`relationship` không tạo cột nào. Nó cho phép viết `book.author` và `author.books`; cột thật là `author_id`. `cascade="all, delete-orphan"`: xóa tác giả thì xóa luôn sách.

`demo.py`:

```python
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from models import Author, Base, Book

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    lan = Author(name="Lan", books=[Book(title="Học SQL", price=90), Book(title="Học Git", price=60)])
    session.add_all([lan, Author(name="Minh", books=[Book(title="Học Python", price=120)])])
    print("id before commit:", lan.id)
    session.commit()
    print("id after commit:", lan.id)

with Session(engine) as session:
    cheap = select(Book).where(Book.price < 100).order_by(Book.price)
    print("cheap:", [book.title for book in session.scalars(cheap)])

    book = session.get(Book, 1)
    print("author:", book.author.name, "| missing:", session.get(Book, 99))

    totals = select(Author.name, func.count(Book.id), func.sum(Book.price)).join(Author.books).group_by(Author.id)
    print("totals:", [tuple(row) for row in session.execute(totals)])

    book.price = 95
    print("changed:", book in session.dirty)
    session.commit()

with Session(engine) as session:
    print("saved:", session.scalar(select(Book.price).where(Book.id == 1)))
    session.delete(session.get(Author, 1))
    session.commit()
    print("books left:", session.scalars(select(Book.title)).all())
```

```
id before commit: None
id after commit: 1
cheap: ['Học Git', 'Học SQL']
author: Lan | missing: None
totals: [('Lan', 2, 150), ('Minh', 1, 120)]
changed: True
saved: 95
books left: ['Học Python']
```

- Thêm `Author` kèm `books` thì cả hai bảng được ghi, đúng thứ tự khóa ngoại.
- `id` chỉ có sau khi ghi.
- `select(Book)` với `session.scalars` cho **đối tượng**. Chọn nhiều cột thì dùng `session.execute` và nhận từng hàng.
- Sửa thuộc tính là đủ; `Session` tự biết để sinh `UPDATE`.

## N+1

`author.books` chưa được lấy sẵn. Chạm vào nó là thêm một câu truy vấn (*lazy loading*). `n_plus_one.py` đếm:

```python
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session, selectinload

from models import Author, Base, Book

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.add_all(Author(name=f"a{n}", books=[Book(title=f"b{n}", price=1)]) for n in range(20))
    session.commit()

queries = []
event.listen(engine, "before_cursor_execute", lambda *args: queries.append(args[2]))

for label, statement in (("lazy", select(Author)), ("selectinload", select(Author).options(selectinload(Author.books)))):
    queries.clear()
    with Session(engine) as session:
        for author in session.scalars(statement):
            len(author.books)
    print(f"{label}: {len(queries)} queries for 20 authors")
```

```
lazy: 21 queries for 20 authors
selectinload: 2 queries for 20 authors
```

1 câu lấy tác giả, rồi 20 câu lấy sách. `selectinload` lấy sách của mọi tác giả trong một câu thứ hai. Với 1000 tác giả là 1001 câu so với vài câu.

## Cùng làm (We Do): tác giả chưa có sách

```python
def authors_without_books(session: Session) -> list[str]:
    statement = select(____).where(____Author.books.any()).order_by(Author.name)
    return list(session.____(statement))
```

Gợi ý: `Author.books.any()` thành `EXISTS (...)` trong SQL. Phủ định một điều kiện SQLAlchemy bằng ký hiệu nào?

Đáp án: `Author.name`, `~`, `scalars`. Dùng `not` của Python không được, vì nó tính ngay thay vì dựng câu SQL.

## Tự làm (You Do)

1. `search_books(session, text, limit)`: tìm theo một phần tựa đề. Người dùng gõ `100%` thì dấu `%` phải là chữ bình thường.
2. `most_expensive_by_author(session)`: `dict` từ tên tác giả sang giá cao nhất.
3. Thêm bảng nối nhiều-nhiều giữa `Book` và `Tag`. Đọc phần *Many To Many* trong tài liệu.

Lời giải bài 1 và 2 (`repository.py`, kiểm tra bằng `test_repository.py`):

```python
# module: solutions for the exercises
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models import Author, Book


def search_books(session: Session, text: str, limit: int = 10) -> list[Book]:
    statement = select(Book).where(Book.title.contains(text, autoescape=True)).order_by(Book.title).limit(limit)
    return list(session.scalars(statement))


def authors_without_books(session: Session) -> list[str]:
    return list(session.scalars(select(Author.name).where(~Author.books.any()).order_by(Author.name)))


def most_expensive_by_author(session: Session) -> dict[str, int]:
    statement = select(Author.name, func.max(Book.price)).join(Author.books).group_by(Author.id)
    return dict(session.execute(statement).tuples().all())
```

# Lỗi hay gặp

```python
from sqlalchemy import create_engine, select
from sqlalchemy.exc import IntegrityError, PendingRollbackError
from sqlalchemy.orm import Session
from sqlalchemy.orm.exc import DetachedInstanceError

from models import Author, Base

engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add(Author(name="Lan"))
with Session(engine) as session:
    print("no commit:", session.scalars(select(Author.name)).all())

with Session(engine) as session:
    author = Author(name="Lan")
    session.add(author)
    session.commit()
try:
    print(author.name)
except DetachedInstanceError as error:
    print("outside the session:", type(error).__name__)

with Session(engine) as session:
    session.add(Author(name="Lan"))
    try:
        session.flush()
    except IntegrityError as error:
        print("IntegrityError:", error.orig)
    try:
        session.scalars(select(Author)).all()
    except PendingRollbackError as error:
        print("still broken:", type(error).__name__)
    session.rollback()
    print("after rollback:", len(session.scalars(select(Author)).all()))
```

Kết quả của `misconceptions.py`:

```
no commit: []
outside the session: DetachedInstanceError
IntegrityError: UNIQUE constraint failed: authors.name
still broken: PendingRollbackError
after rollback: 1
```

1. **Quên `commit`.** Ra khỏi khối `with`, session đóng và hủy những gì chưa chốt.
2. **Dùng đối tượng sau khi session đã đóng.** Sau `commit`, thuộc tính bị đánh dấu cần đọc lại, mà không còn session để đọc. Lấy đủ dữ liệu **trong** session, rồi đổi sang model Pydantic trước khi ra ngoài.
3. **Gặp lỗi rồi dùng tiếp.** Sau `IntegrityError`, session từ chối mọi việc cho tới khi `rollback()`.
4. **Viết theo hướng dẫn cũ.** `session.query(Book).filter(...)` và `Column(Integer)` là kiểu 1.x. Vẫn chạy, nhưng code mới nên dùng `select` và `Mapped`.
5. **Một `Session` toàn cục cho cả ứng dụng.** Nó không an toàn khi nhiều request chạy cùng lúc, và giữ dữ liệu cũ mãi. Bài 011 tạo session cho từng request.

# Tóm tắt

- `Mapped[...]` khai báo cột, `relationship` nối các lớp.
- `select`, `scalars`, `execute`, `get` để đọc; sửa thuộc tính rồi `commit` để ghi.
- `selectinload` để tránh N+1.
- Session ngắn, mỗi việc một cái; lỗi thì `rollback`.

Bài tiếp theo: `011-fastapi-database`, mỗi request một session.
