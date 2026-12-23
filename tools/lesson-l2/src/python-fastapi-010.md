title: SQLAlchemy 2.0: bảng thành lớp, hàng thành đối tượng
+ https://docs.sqlalchemy.org/en/21/orm/quickstart.html
+ https://docs.sqlalchemy.org/en/21/orm/queryguide/relationships.html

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

## Ví dụ mẫu (I Do): tác giả và sách

`models.py`:

@@code models.py

`relationship` không tạo cột nào. Nó cho phép viết `book.author` và `author.books`; cột thật là `author_id`. `cascade="all, delete-orphan"`: xóa tác giả thì xóa luôn sách.

`demo.py`:

@@code demo.py

@@out demo.py

- Thêm `Author` kèm `books` thì cả hai bảng được ghi, đúng thứ tự khóa ngoại.
- `id` chỉ có sau khi ghi.
- `select(Book)` với `session.scalars` cho **đối tượng**. Chọn nhiều cột thì dùng `session.execute` và nhận từng hàng.
- Sửa thuộc tính là đủ; `Session` tự biết để sinh `UPDATE`.

## N+1

`author.books` chưa được lấy sẵn. Chạm vào nó là thêm một câu truy vấn (*lazy loading*). `n_plus_one.py` đếm:

@@code n_plus_one.py

@@out n_plus_one.py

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

@@code repository.py

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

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
=====QUIZ
# Quiz: SQLAlchemy ORM

Trả lời mà không mở lại bài.

1. Engine, model và session, mỗi thứ sống bao lâu trong một ứng dụng web?
2. Viết `Mapped` cho cột `phone` cho phép trống, và cột `age` bắt buộc.
3. `flush` và `commit` khác nhau thế nào?
4. Viết câu lệnh lấy 5 cuốn sách đắt nhất.
5. Trang danh sách 50 đơn hàng chạy 51 câu SQL. Chuyện gì đang xảy ra? Sửa ra sao?
6. `DetachedInstanceError` nghĩa là gì?
7. Sau khi bắt `IntegrityError`, câu truy vấn kế tiếp lại lỗi. Thiếu gì?
8. Vì sao `where(not Book.author_id)` sai?

<details><summary>Đáp án gợi ý</summary>

1. Engine: suốt đời ứng dụng. Model: là định nghĩa. Session: một request.
2. `phone: Mapped[str | None]`, `age: Mapped[int]`.
3. `flush` gửi SQL nhưng còn hủy được; `commit` chốt.
4. `session.scalars(select(Book).order_by(Book.price.desc()).limit(5)).all()`.
5. N+1: mỗi đơn thêm một câu lấy dữ liệu liên quan. `selectinload`.
6. Đọc dữ liệu chưa nạp của một đối tượng đã rời session.
7. `session.rollback()`.
8. `not` được Python tính ngay, không thành SQL. Dùng `~` hoặc `is_(None)`.

</details>
