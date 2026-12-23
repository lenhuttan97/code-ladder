title: Context manager: dọn dẹp luôn được chạy
+ https://docs.python.org/3/reference/datamodel.html#context-managers

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích `with` bảo đảm điều gì mà `close()` viết tay không bảo đảm.
2. Viết context manager bằng lớp có `__enter__` và `__exit__`.
3. Viết cùng thứ đó ngắn hơn bằng `@contextmanager` với `try ... finally`.
4. Quyết định khi nào `__exit__` được phép nuốt lỗi.

# Giải thích

Bài 019 dùng `with open(...)` mà chưa nói vì sao. Bài 016 cho thấy `finally` luôn chạy. Context manager gói `try ... finally` lại thành thứ dùng được nhiều lần.

Nhiều việc có dạng cặp: mở rồi đóng, khóa rồi mở khóa, bắt đầu giao dịch rồi chốt hoặc hủy. Quên nửa sau là rò rỉ tài nguyên. Nhớ viết nửa sau mà ở giữa có lỗi thì
nó cũng không chạy.

## Hai phương thức

```python
with Door("kitchen") as door:
    ...
```

1. Python gọi `__enter__()`. Giá trị trả về được gán vào biến sau `as`.
2. Khối lệnh chạy.
3. Python gọi `__exit__(...)`, **dù khối kết thúc bình thường, có `return`, hay có lỗi**.

`__exit__` nhận ba tham số mô tả lỗi, hoặc ba giá trị `None` nếu không có lỗi. Trả về giá trị đúng (truthy) nghĩa là "lỗi này đã xử lý, đừng ném tiếp".

# Ví dụ

## Ví dụ mẫu (I Do)

### Bằng lớp

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

Cửa gara vẫn được đóng dù có lỗi, và lỗi vẫn được ném tiếp vì `__exit__` trả về `False`. Không có `return` thì hàm trả về `None`, cũng có tác dụng như vậy.

### Bằng `@contextmanager`

Khi chỉ cần một cặp mở và đóng, viết generator (bài 031) với decorator (bài 032) gọn hơn:

@@code with_contextlib.py

Kết quả của `with_contextlib.py`:

@@out with_contextlib.py

- Phần trước `yield` đóng vai `__enter__`, giá trị sau `yield` là giá trị của `as`.
- Lỗi trong khối `with` được ném ra **tại dòng `yield`**. Vì vậy phần dọn dẹp phải nằm trong `finally`.

## Cùng làm (We Do): tạm đổi cấu hình

Đổi vài giá trị trong một `dict`, rồi trả lại như cũ kể cả khi có lỗi:

```python
@contextmanager
def override(settings, **changes):
    original = ____
    settings.update(changes)
    ____:
        yield settings
    ____:
        settings.clear()
        settings.update(____)
```

Gợi ý: `original = settings` có giữ được giá trị cũ không?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

Khóa `level` mới thêm cũng biến mất, vì ta xóa hết rồi mới chép lại. Test của nhiều dự án dùng đúng cách này để không ảnh hưởng lẫn nhau.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. Lớp `Timer`: sau khối `with Timer() as timer`, đọc được `timer.seconds`, kể cả khi khối có lỗi.
2. `transaction(connection)`: `COMMIT` khi khối chạy xong, `ROLLBACK` khi có lỗi (xem `database/core#019`).
3. `atomic_write(path)`: ghi vào file tạm, chỉ thay file thật khi khối thành công. Người đọc không bao giờ thấy file viết dở.

@@code you_do.py

Bài 2 dùng `except` và `raise` thay cho `finally`, vì hai kết cục cần hai việc **khác nhau**. Bài 3 dựa vào `os.replace`, thay file trong một bước khi hai file nằm cùng ổ đĩa.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Quên `try ... finally` quanh `yield`**: có lỗi thì dòng `cleanup` không bao giờ được in.
2. **Vô tình nuốt lỗi**: `__exit__` trả về `True` làm mọi lỗi biến mất, kể cả lỗi bạn không ngờ tới. Chỉ trả về `True` cho đúng loại lỗi định bỏ qua; `contextlib.suppress(FileNotFoundError)`
   có sẵn cho việc đó.
3. **`__enter__` quên trả về gì đó**: biến sau `as` là `None`.

# Tóm tắt

- `with` bảo đảm phần dọn dẹp chạy trong mọi trường hợp.
- Lớp: `__enter__` trả về giá trị cho `as`; `__exit__` dọn dẹp và quyết định có nuốt lỗi không.
- `@contextmanager`: mở, `try: yield`, `finally: đóng`.
- Mặc định đừng nuốt lỗi.

Bài tiếp theo: `034-dunder-and-overloading`, thêm nhiều phương thức `__...__` khác để đối tượng dùng được như kiểu có sẵn.
=====QUIZ
# Quiz: Context manager

Trả lời mà không mở lại bài.

1. Đoạn sau có thể để file mở mãi. Khi nào? Viết lại cho đúng.

   ```python
   file = open("a.txt")
   data = parse(file.read())
   file.close()
   ```

2. Thứ tự chạy của `__enter__`, khối lệnh, `__exit__` khi khối có lỗi là gì? Lỗi đi đâu sau đó?
3. Giá trị sau `as` đến từ đâu?
4. Trong `@contextmanager`, lỗi của khối `with` xuất hiện ở dòng nào của generator?
5. Viết context manager `banner(text)` in `text` trước khối, và in `end` sau khối dù có lỗi.
6. `__exit__` trả về `True` thì sao? Vì sao làm vậy mặc định là nguy hiểm?
7. Vì sao `transaction` không chỉ dùng `finally` được?
8. `with A() as a, B() as b:` thì cái nào được đóng trước?

<details><summary>Đáp án gợi ý</summary>

1. Khi `parse` ném lỗi, `close` không chạy. `with open("a.txt") as file: data = parse(file.read())`.
2. `__enter__`, khối lệnh tới chỗ lỗi, `__exit__`. Lỗi được ném tiếp ra ngoài trừ khi `__exit__` trả về giá trị đúng.
3. Từ giá trị trả về của `__enter__`, hoặc giá trị sau `yield`. Không phải lúc nào cũng là chính đối tượng.
4. Ở dòng `yield`.
5. `print(text)`; `try: yield`; `finally: print("end")`, có `@contextmanager`.
6. Lỗi bị nuốt, chương trình chạy tiếp như không có gì, kể cả với lỗi không ngờ tới.
7. Thành công thì phải `COMMIT`, lỗi thì phải `ROLLBACK`: hai việc khác nhau.
8. `B`, cái mở sau được đóng trước.

</details>
