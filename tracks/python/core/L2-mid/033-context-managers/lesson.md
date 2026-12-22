---
title: "Context manager: dọn dẹp luôn được chạy"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/016-exceptions
  - tracks/python/core/L2-mid/032-decorators
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/contextlib.html
  - https://docs.python.org/3/reference/datamodel.html#context-managers
video:
  youtube: null
  tiktok: null
---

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

```python
class Door:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"open {self.name}")
        return self

    def __exit__(self, error_type, error, traceback):
        print(f"close {self.name}, error: {error_type.__name__ if error_type else None}")
        return False


with Door("kitchen") as door:
    print(f"inside {door.name}")

try:
    with Door("garage"):
        raise ValueError("lights are off")
except ValueError as error:
    print("still raised:", error)
```

Kết quả của `demo.py`:

```
open kitchen
inside kitchen
close kitchen, error: None
open garage
close garage, error: ValueError
still raised: lights are off
```

Cửa gara vẫn được đóng dù có lỗi, và lỗi vẫn được ném tiếp vì `__exit__` trả về `False`. Không có `return` thì hàm trả về `None`, cũng có tác dụng như vậy.

### Bằng `@contextmanager`

Khi chỉ cần một cặp mở và đóng, viết generator (bài 031) với decorator (bài 032) gọn hơn:

```python
import os
import tempfile
from contextlib import contextmanager


@contextmanager
def working_directory(path):
    previous = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(previous)


home = os.getcwd()
with tempfile.TemporaryDirectory() as folder:
    with working_directory(folder):
        print("moved:", os.getcwd() != home)
    print("back:", os.getcwd() == home)
```

Kết quả của `with_contextlib.py`:

```
moved: True
back: True
```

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

```python
from contextlib import contextmanager


@contextmanager
def override(settings, **changes):
    original = dict(settings)
    settings.update(changes)
    try:
        yield settings
    finally:
        settings.clear()
        settings.update(original)


settings = {"debug": False}
try:
    with override(settings, debug=True, level=3):
        print("inside:", settings)
        raise RuntimeError("test failed")
except RuntimeError:
    print("after: ", settings)
```

```
inside: {'debug': True, 'level': 3}
after:  {'debug': False}
```

Khóa `level` mới thêm cũng biến mất, vì ta xóa hết rồi mới chép lại. Test của nhiều dự án dùng đúng cách này để không ảnh hưởng lẫn nhau.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. Lớp `Timer`: sau khối `with Timer() as timer`, đọc được `timer.seconds`, kể cả khi khối có lỗi.
2. `transaction(connection)`: `COMMIT` khi khối chạy xong, `ROLLBACK` khi có lỗi (xem `database/core#019`).
3. `atomic_write(path)`: ghi vào file tạm, chỉ thay file thật khi khối thành công. Người đọc không bao giờ thấy file viết dở.

```python
"""Solutions for the exercises."""
import os
import time
from contextlib import contextmanager


class Timer:
    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, *error_info):
        self.seconds = time.perf_counter() - self._start


@contextmanager
def transaction(connection):
    connection.execute("BEGIN")
    try:
        yield connection
    except BaseException:
        connection.execute("ROLLBACK")
        raise
    connection.execute("COMMIT")


@contextmanager
def atomic_write(path):
    """Write to a temporary file, and replace path only when the block succeeds."""
    temporary = f"{path}.tmp"
    try:
        with open(temporary, "w", encoding="utf-8") as file:
            yield file
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.remove(temporary)
```

Bài 2 dùng `except` và `raise` thay cho `finally`, vì hai kết cục cần hai việc **khác nhau**. Bài 3 dựa vào `os.replace`, thay file trong một bước khi hai file nằm cùng ổ đĩa.

# Lỗi hay gặp

```python
from contextlib import contextmanager


@contextmanager
def no_finally():
    print("setup")
    yield
    print("cleanup")


try:
    with no_finally():
        raise ValueError("boom")
except ValueError:
    print("cleanup was skipped")


class Swallow:
    def __enter__(self):
        return self

    def __exit__(self, *error_info):
        return True


with Swallow():
    int("not a number")
print("the error disappeared")


class NoSelf:
    def __enter__(self):
        print("connected")

    def __exit__(self, *error_info):
        pass


with NoSelf() as connection:
    print("connection is", connection)
```

Kết quả của `misconceptions.py`:

```
setup
cleanup was skipped
the error disappeared
connected
connection is None
```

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
