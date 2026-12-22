---
title: "Quan hệ giữa model: 1-n, n-n, 1-1 và chuyện xóa"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/008-queries-orm
  - tracks/database/core/L2-mid/016-schema-design
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/db/models/
  - https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.on_delete
  - https://docs.djangoproject.com/en/6.1/ref/models/querysets/#prefetch-related
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn `ForeignKey`, `ManyToManyField` hay `OneToOneField` từ câu hỏi "một A có mấy B?".
2. Đi theo quan hệ từ cả hai phía bằng `related_name`.
3. Chọn `on_delete` theo hậu quả mong muốn khi xóa.
4. Lưu thêm thông tin vào quan hệ n-n bằng model trung gian.

# Giải thích

`database/core#016` đã dạy đặt khóa ngoại và bảng nối. Django viết các quyết định đó thành trường:

| Quan hệ | Trường | Đặt ở |
|---|---|---|
| 1-n: một tác giả, nhiều sách | `ForeignKey` | phía "nhiều" (`Book`) |
| n-n: sách và nhãn | `ManyToManyField` | một trong hai phía; Django tự tạo bảng nối |
| 1-1: tài khoản và hồ sơ | `OneToOneField` | phía phụ thuộc (`Profile`) |

`related_name="books"` đặt tên cho đường đi ngược: `author.books.all()`. Hai khóa ngoại cùng trỏ tới một model thì bắt buộc phải có hai `related_name` khác nhau.

## `on_delete`: xóa cha thì con ra sao?

Django bắt bạn trả lời câu này cho mọi khóa ngoại:

| Giá trị | Khi xóa cha | Dùng cho |
|---|---|---|
| `PROTECT` | từ chối xóa | dữ liệu quan trọng: tác giả còn sách, khách còn đơn hàng |
| `CASCADE` | xóa luôn con | con vô nghĩa khi không có cha: bình luận của bài viết |
| `SET_NULL` | để trống, cần `null=True` | con vẫn có nghĩa: sách mất người biên tập |

Không chắc thì chọn `PROTECT`. Bị từ chối còn sửa được; bị xóa dây chuyền thì không.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): thư viện

`library/models.py`:

```python
from django.conf import settings
from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=80)


class Tag(models.Model):
    name = models.CharField(max_length=30, unique=True)


class Book(models.Model):
    title = models.CharField(max_length=120)
    author = models.ForeignKey(Author, on_delete=models.PROTECT, related_name="books")
    editor = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True, related_name="edited_books")
    tags = models.ManyToManyField(Tag, blank=True, related_name="books")
    readers = models.ManyToManyField(settings.AUTH_USER_MODEL, through="Loan", related_name="borrowed_books")


class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="loans")
    reader = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="loans")
    borrowed_on = models.DateField()
    returned_on = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["book"], condition=models.Q(returned_on=None), name="one_open_loan_per_book"
            ),
        ]


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    phone = models.CharField(max_length=20)
```

- `Loan` là **model trung gian** (`through`): quan hệ n-n giữa sách và người đọc, kèm ngày mượn và ngày trả.
- `UniqueConstraint` có `condition`: mỗi cuốn sách chỉ có một lượt mượn **chưa trả**. Quy tắc nằm trong cơ sở dữ liệu, nên hai người bấm cùng lúc cũng không lách được.
- Trỏ tới người dùng bằng `settings.AUTH_USER_MODEL`, không nhập `User` trực tiếp trong model.

`demo.py`:

```python
import setup_demo  # noqa: F401
from datetime import date

from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError

from library.models import Author, Book, Loan, Profile, Tag

lan, editor = Author.objects.create(name="Lan"), Author.objects.create(name="Hoa")
sql = Book.objects.create(title="Học SQL", author=lan, editor=editor)
git = Book.objects.create(title="Học Git", author=lan)
beginner = Tag.objects.create(name="beginner")

sql.tags.add(beginner, Tag.objects.create(name="database"))
beginner.books.add(git)
print("books of Lan:", list(lan.books.values_list("title", flat=True)))
print("books tagged beginner:", beginner.books.count(), "| tags of SQL:", sql.tags.count())

minh = User.objects.create_user("minh")
Profile.objects.create(user=minh, phone="0901")
Loan.objects.create(book=sql, reader=minh, borrowed_on=date(2026, 3, 1))
print("one to one:", minh.profile.phone, "| through:", minh.borrowed_books.get().title, minh.loans.get().borrowed_on)
try:
    with transaction.atomic():
        Loan.objects.create(book=sql, reader=minh, borrowed_on=date(2026, 3, 2))
except IntegrityError as error:
    print("IntegrityError:", error)

try:
    lan.delete()
except ProtectedError as error:
    print("PROTECT:", len(error.protected_objects), "books keep the author")
editor.delete()
sql.refresh_from_db()
print("SET_NULL:", sql.editor)
print("CASCADE:", sql.delete())
```

```
books of Lan: ['Học SQL', 'Học Git']
books tagged beginner: 2 | tags of SQL: 2
one to one: 0901 | through: Học SQL 2026-03-01
IntegrityError: UNIQUE constraint failed: library_loan.book_id
PROTECT: 2 books keep the author
SET_NULL: None
CASCADE: (4, {'library.Book_tags': 2, 'library.Loan': 1, 'library.Book': 1})
```

Dòng cuối cho biết `CASCADE` đã xóa những gì: cuốn sách, lượt mượn, và các dòng trong bảng nối nhãn.

### Lấy trước quan hệ nhiều

`select_related` (bài 008) dùng `JOIN`, chỉ hợp với quan hệ tới **một** đối tượng. Với quan hệ tới **nhiều**, dùng `prefetch_related`:

```python
import setup_demo  # noqa: F401
from django.db import connection
from django.db.models import Prefetch
from django.test.utils import CaptureQueriesContext

from library.models import Author, Book, Tag

author = Author.objects.create(name="Lan")
tags = [Tag.objects.create(name=f"t{n}") for n in range(3)]
for n in range(10):
    Book.objects.create(title=f"b{n}", author=author).tags.set(tags)


def show(label, books, read):
    with CaptureQueriesContext(connection) as queries:
        for book in books:
            read(book)
    print(f"{label}: {len(queries)} queries")


show("tags, nothing prepared", Book.objects.all(), lambda book: [tag.name for tag in book.tags.all()])
show("prefetch_related", Book.objects.prefetch_related("tags"), lambda book: [tag.name for tag in book.tags.all()])
show("filter after prefetch", Book.objects.prefetch_related("tags"), lambda book: list(book.tags.filter(name="t1")))
only_t1 = Prefetch("tags", queryset=Tag.objects.filter(name="t1"), to_attr="t1_tags")
show("Prefetch object", Book.objects.prefetch_related(only_t1), lambda book: book.t1_tags)
```

Kết quả của `prefetch.py`:

```
tags, nothing prepared: 11 queries
prefetch_related: 2 queries
filter after prefetch: 12 queries
Prefetch object: 2 queries
```

Dòng thứ ba là cái bẫy: gọi `.filter()` trên quan hệ đã lấy trước sẽ tạo câu truy vấn **mới** cho từng cuốn sách. Lọc ngay trong đối tượng `Prefetch`.

## Cùng làm (We Do): chọn `on_delete`

| Quan hệ | `on_delete` |
|---|---|
| `Comment.post`: bình luận thuộc bài viết | ____ |
| `Invoice.customer`: hóa đơn của khách | ____ |
| `Task.assignee`: người được giao việc | ____ |

Gợi ý: với mỗi dòng, hỏi "xóa cha rồi, con còn ý nghĩa gì không? Có ai cần nó không, kể cả kế toán?".

Đáp án: `CASCADE`; `PROTECT`; `SET_NULL`.

## Tự làm (You Do)

Lời giải nằm trong `library/services.py`.

1. `borrow(book, reader, today)`: cho mượn, và ném `AlreadyBorrowed` khi sách đang được mượn. Đừng hỏi trước bằng `exists()`; vì sao?
2. `available_books()`: sách không có lượt mượn nào chưa trả.
3. `books_with_all_tags("easy", "new")`: sách có **đủ** mọi nhãn, không phải có một trong các nhãn.

```python
from datetime import date

from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.db.models import QuerySet

from library.models import Book, Loan


class AlreadyBorrowed(Exception):
    pass


def borrow(book: Book, reader: User, today: date) -> Loan:
    try:
        with transaction.atomic():
            return Loan.objects.create(book=book, reader=reader, borrowed_on=today)
    except IntegrityError as error:
        raise AlreadyBorrowed(book.title) from error


def available_books() -> QuerySet[Book]:
    return Book.objects.exclude(loans__in=Loan.objects.filter(returned_on=None))


def books_with_all_tags(*names: str) -> QuerySet[Book]:
    books = Book.objects.all()
    for name in names:
        books = books.filter(tags__name=name)
    return books
```

Bài 1: giữa `exists()` và `create()`, người khác có thể chen vào. Bài 3: `filter(tags__name="easy", tags__name="new")` là không thể, vì một nhãn không thể có hai tên; mỗi `filter` riêng tạo một `JOIN` riêng.

# Lỗi hay gặp

1. **`CASCADE` theo thói quen.** Xóa một khách hàng làm bay luôn mọi hóa đơn.
2. **`Reverse accessor ... clashes`.** Hai khóa ngoại tới cùng một model mà không có `related_name`. Đặt tên cho cả hai.
3. **Bắt `IntegrityError` mà không có `transaction.atomic()`.** Trong một giao dịch lớn hơn, như trong test, mọi truy vấn sau đó báo `TransactionManagementError`. Bọc phần có thể lỗi trong `atomic()`.
4. **`user.profile` khi chưa có hồ sơ.** Ném `RelatedObjectDoesNotExist`, không phải trả về `None`.
5. **`book.tags.add(...)` khi `book` chưa lưu.** Bảng nối cần `id`, nên phải `save()` trước.

# Tóm tắt

- 1-n là `ForeignKey` ở phía nhiều; n-n là `ManyToManyField`; 1-1 là `OneToOneField`.
- `on_delete` là quyết định nghiệp vụ; mặc định nên nghĩ tới `PROTECT`.
- Quan hệ có thêm thông tin thì dùng model trung gian.
- `select_related` cho quan hệ tới một, `prefetch_related` cho quan hệ tới nhiều.

Bài tiếp theo: `010-forms`, nhận dữ liệu từ người dùng một cách an toàn.
