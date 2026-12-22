---
title: "Decorator: bọc thêm hành vi quanh một hàm"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/014-scope-and-lambda
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/functools.html
  - https://docs.python.org/3/glossary.html#term-decorator
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích `@ten_decorator` tương đương với câu lệnh gán nào.
2. Viết decorator dùng được cho hàm có tham số bất kỳ và giữ nguyên giá trị trả về.
3. Dùng `functools.wraps` và nói rõ nó giữ lại điều gì.
4. Viết decorator nhận tham số, như `@retry(times=3)`.

# Giải thích

Bài 014 cho thấy hàm bên trong nhớ được biến của hàm bên ngoài (closure). Decorator chính là closure dùng cho một mục đích cụ thể.

Vấn đề: bạn muốn ghi log mỗi khi mười hàm được gọi. Chép hai dòng `print` vào cả mười hàm thì phải sửa mười chỗ, và trộn việc ghi log với việc chính của hàm.

## Hàm cũng là một giá trị

Hàm có thể truyền vào hàm khác và được trả về như số hay chuỗi (`function_as_value.py`):

```python
def shout(text):
    return text.upper() + "!"


def twice(function):
    def wrapper(text):
        return function(function(text))

    return wrapper


very_loud = twice(shout)
print(very_loud("xin chào"))
```

```
XIN CHÀO!!
```

`twice` nhận một hàm và trả về **một hàm mới** bọc quanh nó. Đó đã là decorator.

## Cú pháp `@`

```python
@logged
def add_tax(price): ...
```

giống hệt:

```python
def add_tax(price): ...
add_tax = logged(add_tax)
```

Từ lúc đó, tên `add_tax` trỏ tới hàm bọc. Mọi nơi gọi `add_tax` tự động có thêm hành vi mới mà không phải sửa gì.

# Ví dụ

## Ví dụ mẫu (I Do): ghi log

```python
import functools


def logged(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(f"-> {function.__name__} {args} {kwargs}")
        result = function(*args, **kwargs)
        print(f"<- {result!r}")
        return result

    return wrapper


@logged
def add_tax(price, rate=0.1):
    """Return price including tax."""
    return round(price * (1 + rate), 2)


add_tax(100)
add_tax(100, rate=0.08)
print(add_tax.__name__, "|", add_tax.__doc__)
```

Kết quả của `demo.py`:

```
-> add_tax (100,) {}
<- 110.0
-> add_tax (100,) {'rate': 0.08}
<- 108.0
add_tax | Return price including tax.
```

Lý do của từng phần:

- `*args, **kwargs` nhận mọi kiểu gọi và chuyển nguyên vẹn sang hàm gốc, nên một decorator dùng được cho mọi hàm.
- `return result` ở cuối: quên dòng này thì hàm nào được bọc cũng trả về `None`.
- `functools.wraps` chép tên, docstring và các thông tin khác của hàm gốc sang `wrapper`. Thiếu nó, traceback và công cụ tài liệu chỉ thấy tên `wrapper`.

## Decorator có tham số

`@retry(times=3)` có thêm một lớp hàm (`with_argument.py`):

```python
import functools


def retry(times):
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except ConnectionError as error:
                    print(f"attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise

        return wrapper

    return decorator


answers = iter([ConnectionError("timeout"), ConnectionError("reset"), "ok"])


@retry(times=3)
def fetch():
    answer = next(answers)
    if isinstance(answer, Exception):
        raise answer
    return answer


print(fetch())
```

```
attempt 1 failed: timeout
attempt 2 failed: reset
ok
```

Đọc từ ngoài vào trong: `retry(times=3)` chạy trước và trả về `decorator`; `decorator` nhận hàm `fetch`; `wrapper` chạy mỗi lần gọi. Lần cuối vẫn lỗi thì `raise` lại,
để nơi gọi biết là đã thất bại. Chỉ bắt `ConnectionError`: thử lại một lỗi lập trình thì không ích gì.

## Cùng làm (We Do): đo thời gian

Điền chỗ trống sao cho thời gian được ghi **kể cả khi** hàm ném lỗi:

```python
def timed(function):
    @____
    def wrapper(____):
        start = time.perf_counter()
        try:
            ____ function(*args, **kwargs)
        ____:
            wrapper.last_seconds = time.perf_counter() - start
    return ____
```

Gợi ý: khối nào của `try` luôn chạy, dù có `return` hay có lỗi? Dòng cuối trả về hàm, hay kết quả của hàm?

Đáp án (`we_do.py`):

```python
import functools
import time


def timed(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            wrapper.last_seconds = time.perf_counter() - start

    return wrapper


@timed
def slow_add(a, b):
    time.sleep(0.05)
    return a + b


print(slow_add(2, b=3))
print("took at least 0.05s:", slow_add.last_seconds >= 0.05)
```

```
5
took at least 0.05s: True
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `count_calls`: đếm số lần hàm được gọi, đọc qua `ham.calls`.
2. `require_positive`: ném `ValueError` nếu có tham số nào không dương.
3. `default_on_error(error_type, default)`: trả về `default` khi hàm ném đúng loại lỗi đó. Có mấy lớp hàm?
4. Tính `fibonacci(80)` bằng đệ quy. Decorator nào trong `functools` làm nó chạy tức thì?

```python
"""Solutions for the exercises."""
import functools


def count_calls(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def require_positive(function):
    @functools.wraps(function)
    def wrapper(*args):
        for value in args:
            if value <= 0:
                raise ValueError(f"{function.__name__} needs positive numbers, got {value}")
        return function(*args)

    return wrapper


def default_on_error(error_type, default):
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            try:
                return function(*args, **kwargs)
            except error_type:
                return default

        return wrapper

    return decorator


@functools.cache
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)
```

`functools.cache` nhớ kết quả theo tham số. Chỉ dùng nó cho hàm mà cùng đầu vào luôn cho cùng kết quả, và tham số phải băm được.

# Lỗi hay gặp

```python
def no_return(function):
    def wrapper(*args):
        function(*args)

    return wrapper


@no_return
def add(a, b):
    return a + b


print("missing return:", add(2, 3))
print("missing wraps:", add.__name__)


def loud(function):
    print("decorating", function.__name__)
    return function


@loud
def never_called():
    pass


def retry(times):
    def decorator(function):
        def wrapper(*args):
            return function(*args)

        return wrapper

    return decorator


@retry
def fetch(url):
    return url


print("missing parentheses:", type(fetch("https://example.com")).__name__)
```

Kết quả của `misconceptions.py`:

```
missing return: None
missing wraps: wrapper
decorating never_called
missing parentheses: function
```

1. **Quên trả về kết quả**: `add(2, 3)` thành `None`.
2. **Quên `functools.wraps`**: tên hàm thành `wrapper`.
3. **Tưởng decorator chạy khi gọi hàm.** Dòng `decorating never_called` được in dù hàm đó không bao giờ được gọi: thân decorator chạy ngay lúc **định nghĩa** hàm. Chỉ
   `wrapper` mới chạy khi gọi.
4. **Quên ngoặc ở decorator có tham số**: viết `@retry` thay vì `@retry(times=3)`. Khi đó `times` nhận chính hàm `fetch`, và gọi `fetch(...)` trả về một hàm chứ không phải
   kết quả.

# Tóm tắt

- Decorator nhận một hàm và trả về hàm mới; `@d` là cách viết gọn của `f = d(f)`.
- Khuôn chuẩn: `functools.wraps`, `*args, **kwargs`, và `return` kết quả.
- Có tham số thì thêm một lớp hàm bên ngoài.
- Thân decorator chạy lúc định nghĩa, `wrapper` chạy lúc gọi.

Bài tiếp theo: `033-context-managers`, bọc một **khối lệnh** thay vì một hàm.
