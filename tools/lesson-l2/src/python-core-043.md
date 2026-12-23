title: SQLite từ Python: kết nối, giao dịch và một lớp giữ SQL
+ https://docs.python.org/3/library/sqlite3.html#sqlite3-controlling-transactions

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

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

- `row_factory = sqlite3.Row` cho phép đọc `row["title"]`. Mặc định mỗi hàng là tuple, và `row[1]` dễ sai khi đổi thứ tự cột.
- `executemany` chạy một câu lệnh với nhiều bộ tham số, nhanh hơn gọi `execute` trong vòng lặp.
- Lặp trực tiếp trên con trỏ sẽ đọc từng hàng (bài 031). `fetchall()` nạp hết vào danh sách.
- `fetchone()` trả về `None` khi không có hàng nào. Phải kiểm tra trước khi viết `[0]`.

### Giao dịch

@@code transactions.py

Kết quả của `transactions.py`:

@@out transactions.py

Trà đã bị trừ trước khi bánh báo lỗi, nhưng cả hai lệnh nằm chung khối `with conn:` nên trà trở về 5.

### Repository

`repository.py`:

@@code repository.py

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

@@code test_repository.py

## Tự làm (You Do)

Che `repository.py` lại và tự viết các phương thức sau; chạy `test_repository.py` để kiểm tra.

1. `cheaper_than(price)`: trả về danh sách `Book`, rẻ nhất trước.
2. `import_all(books)`: thêm tất cả hoặc không thêm cuốn nào.
3. Thêm `delete(book_id)` trả về `True` hoặc `False`, và viết test cho cả hai trường hợp.
4. `change_price` nên nằm chung hay riêng giao dịch với việc ghi lịch sử giá? Viết phương thức làm cả hai.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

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
=====QUIZ
# Quiz: SQLite từ Python

Trả lời mà không mở lại bài.

1. `with conn:` và `with closing(conn):` khác nhau thế nào?
2. Chương trình thêm 100 hàng, không báo lỗi, nhưng lần chạy sau bảng trống. Nguyên nhân?
3. `conn.execute("SELECT name FROM users WHERE id = ?", (5,)).fetchone()[0]` có thể lỗi khi nào? Sửa ra sao?
4. Vì sao `import_all` đặt `executemany` trong `with conn:`?
5. Repository nhận kết nối qua constructor thay vì tự mở. Nêu hai lợi ích.
6. Vì sao đổi `sqlite3.IntegrityError` thành `DuplicateTitle`? Vì sao không đổi **mọi** `IntegrityError`?
7. Test tạo bảng bằng một kết nối `:memory:` rồi đọc bằng kết nối `:memory:` khác. Kết quả?
8. `update_price(99, ...)` cho id không tồn tại. SQLite có báo lỗi không? Làm sao biết?

<details><summary>Đáp án gợi ý</summary>

1. Cái đầu chốt hoặc hủy giao dịch và để kết nối mở; cái sau chỉ đóng.
2. Quên chốt: đóng kết nối làm mất thay đổi chưa chốt.
3. Khi không có hàng nào: `None[0]` báo `TypeError`. Lưu kết quả, kiểm tra `is None`.
4. Một hàng lỗi thì hủy cả nhóm, không để lại dữ liệu nửa vời.
5. Test dùng được `:memory:`; nhiều repository dùng chung được một kết nối và một giao dịch.
6. Nơi gọi không phải biết về SQLite. Các vi phạm khác (`CHECK`, `NOT NULL`) có nguyên nhân khác, đổi hết là báo sai.
7. `no such table`: mỗi kết nối có cơ sở dữ liệu riêng.
8. Không lỗi. Xem `cursor.rowcount`.

</details>
