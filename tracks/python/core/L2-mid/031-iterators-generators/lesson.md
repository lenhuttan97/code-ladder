---
title: "Iterator và generator: làm từng phần tử một"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/030-comprehensions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/howto/functional.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vòng `for` làm gì bên trong, dùng `iter` và `next`.
2. Viết một lớp iterator với `__iter__` và `__next__`.
3. Viết hàm generator bằng `yield` và generator expression.
4. Dùng generator để xử lý dữ liệu lớn mà không nạp hết vào RAM.

# Giải thích

Bài 030 tạo ra cả danh sách rồi mới dùng. Với một file 10 GB, cách đó hết RAM. Bài này xử lý từng phần tử: lấy một cái, dùng, rồi lấy cái kế tiếp.

## Vòng `for` thật ra làm gì

- **Iterable** là thứ lặp được: `list`, `str`, `dict`, file. Gọi `iter(...)` lên nó thì có một iterator.
- **Iterator** là thứ nhớ đang ở đâu. Gọi `next(...)` thì nó trả phần tử kế tiếp, hoặc ném `StopIteration` khi hết.

`protocol.py` làm bằng tay điều mà `for` làm tự động:

```python
numbers = [10, 20]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
try:
    next(iterator)
except StopIteration:
    print("StopIteration: nothing left")
```

```
10
20
StopIteration: nothing left
```

Danh sách giống cuốn sách, còn iterator giống cái đánh dấu trang. Nhiều đánh dấu trang có thể cùng nằm trong một cuốn sách, và mỗi cái chỉ đi tới.

## Generator: để Python viết iterator giúp bạn

Hàm có `yield` là **hàm generator**. Gọi nó **không** chạy thân hàm; nó trả về một generator. Mỗi lần `next`, thân hàm chạy tới `yield` kế tiếp, đưa ra
giá trị rồi **dừng lại tại đó**, giữ nguyên các biến.

**Generator expression** là comprehension trong ngoặc tròn: `(n * n for n in nums)`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cùng một iterator, hai cách viết

```python
class Countdown:
    """Iterate from start down to 1."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current == 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def countdown(start):
    while start > 0:
        yield start
        start -= 1


print(list(Countdown(3)))
print(list(countdown(3)))
```

Kết quả của `countdown.py`:

```
[3, 2, 1]
[3, 2, 1]
```

Lớp phải tự nhớ trạng thái và tự ném `StopIteration`. Hàm generator chỉ cần viết như vòng lặp bình thường; hết hàm là hết phần tử. Khi không cần thêm phương
thức nào khác, hãy chọn generator.

### Thấy sự "lười"

```python
def read_lines():
    for number in range(1, 4):
        print(f"  reading line {number}")
        yield f"line {number}"


print("call the function")
lines = read_lines()
print("ask for one line")
print("got", next(lines))
print("ask for the rest")
for line in lines:
    print("got", line)
```

Kết quả của `lazy.py`:

```
call the function
ask for one line
  reading line 1
got line 1
ask for the rest
  reading line 2
got line 2
  reading line 3
got line 3
```

Dòng `reading line 1` chỉ xuất hiện **sau** "ask for one line". Nếu ngừng hỏi, các dòng sau không bao giờ được đọc.

### Khác biệt về bộ nhớ

```python
import sys

as_list = [n * n for n in range(1_000_000)]
as_generator = (n * n for n in range(1_000_000))

print("list is over 8 MB:", sys.getsizeof(as_list) > 8_000_000)
print("generator is under 1 KB:", sys.getsizeof(as_generator) < 1_000)
print("same sum:", sum(as_list) == sum(as_generator))
```

Kết quả của `memory.py`:

```
list is over 8 MB: True
generator is under 1 KB: True
same sum: True
```

Generator chỉ nhớ công thức và vị trí hiện tại, nên nhỏ như nhau dù có một triệu hay một tỷ phần tử.

## Cùng làm (We Do): chia thành lô

Gửi dữ liệu lên server theo lô `size` phần tử. `items` có thể rất lớn nên không được đổi thành `list`:

```python
def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if ____:
            ____ batch
            batch = ____
    if ____:
        yield batch
```

Gợi ý: với 7 phần tử và lô 3, phần tử thứ 7 được trả ra ở dòng nào?

Đáp án (`we_do.py`):

```python
def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


print(list(batches(range(1, 8), 3)))
```

```
[[1, 2, 3], [4, 5, 6], [7]]
```

`batch = []` tạo danh sách **mới**. Nếu viết `batch.clear()`, các lô đã trả ra cũng bị xóa theo, vì chúng là cùng một đối tượng. Từ Python 3.12, `itertools.batched`
có sẵn việc này và trả về các tuple.

## Tự làm (You Do)

1. `evens()`: sinh số chẵn từ 0, không bao giờ dừng. Lấy 4 số đầu bằng cách nào mà chương trình không treo?
2. `flatten(items)`: trải phẳng danh sách lồng nhau sâu bất kỳ. Gợi ý: `yield from` trả ra mọi phần tử của một iterable khác.
3. Lớp `Playlist` lặp được **nhiều lần**. Vì sao `__iter__` không nên trả về `self`?

Lời giải (`you_do.py`, kiểm tra bằng `test_you_do.py`):

```python
"""Solutions for the exercises."""
from itertools import islice


def evens():
    number = 0
    while True:
        yield number
        number += 2


def first(count, items):
    return list(islice(items, count))


def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


class Playlist:
    """A class that can be looped over many times."""

    def __init__(self, songs):
        self._songs = list(songs)

    def __iter__(self):
        yield from self._songs
```

Bài 3: mỗi lần gọi, `__iter__` có `yield` tạo ra một generator **mới**, nên lần lặp nào cũng bắt đầu từ đầu.

# Lỗi hay gặp

```python
squares = (n * n for n in range(4))
print("first sum:", sum(squares), "| second sum:", sum(squares))

try:
    (n for n in range(4))[0]
except TypeError as error:
    print("TypeError:", error)


def load(path):
    if not path:
        raise ValueError("path is empty")
    yield path


lines = load("")
print("no error yet")
try:
    next(lines)
except ValueError as error:
    print("ValueError:", error)
```

Kết quả của `misconceptions.py`:

```
first sum: 14 | second sum: 0
TypeError: 'generator' object is not subscriptable
no error yet
ValueError: path is empty
```

1. **Dùng generator hai lần.** Lần thứ hai nó đã cạn, và `sum` trả về 0 mà không báo lỗi. Cần dùng lại thì đổi sang `list`, hoặc gọi hàm generator lần nữa.
2. **Truy cập theo chỉ số.** Generator không biết trước phần tử thứ `i`. Dùng `itertools.islice` hoặc đổi sang `list`.
3. **Tưởng lỗi xảy ra lúc gọi hàm.** Thân hàm chưa chạy khi gọi, nên việc kiểm tra tham số bị trì hoãn tới lần `next` đầu tiên. Cần báo lỗi ngay thì kiểm tra trong một
   hàm thường, rồi hàm đó trả về generator.

# Tóm tắt

- `for` gọi `iter` một lần, rồi `next` tới khi gặp `StopIteration`.
- Hàm có `yield` trả về generator; thân hàm chạy từng đoạn khi được hỏi.
- Generator dùng ít bộ nhớ, và xử lý được dãy vô hạn.
- Generator chỉ đi một lượt, không có chỉ số, không có `len`.

Bài tiếp theo: `032-decorators`, thêm hành vi cho hàm mà không sửa thân hàm.
