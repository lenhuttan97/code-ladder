---
title: "Type hint: ghi rõ kiểu và để mypy kiểm tra"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/012-functions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/typing.html
  - https://mypy.readthedocs.io/en/stable/
  - https://typing.python.org/en/latest/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết type hint cho tham số, giá trị trả về, `list`, `dict` và giá trị có thể là `None`.
2. Chạy mypy, đọc và sửa lỗi nó báo.
3. Giải thích vì sao type hint không làm Python kiểm tra lúc chạy.
4. Chọn kiểu rộng cho tham số và kiểu cụ thể cho giá trị trả về.

# Giải thích

Bài 012 viết hàm như `def total(prices, discount)`. `discount` là `0.1` hay `10`? Truyền chuỗi được không? Muốn biết phải đọc cả thân hàm, và gọi sai thì chỉ biết khi chương trình chạy tới dòng đó.

**Type hint** ghi câu trả lời ngay trên hàm:

```python
def total(prices: list[int], discount: float = 0.0) -> int: ...
```

Python đọc rồi **bỏ qua** các chú thích này. Việc kiểm tra thuộc về công cụ riêng như **mypy**: nó đọc code mà không chạy, và báo chỗ nào kiểu không khớp. Trình soạn thảo cũng dùng chúng để gợi ý.

## Các kiểu hay dùng

| Viết | Ý nghĩa |
|---|---|
| `int`, `str`, `float`, `bool` | giá trị đơn |
| `list[int]`, `dict[str, int]`, `set[str]` | hộp đựng, kèm kiểu bên trong |
| `tuple[str, int]` | đúng hai phần tử, theo thứ tự |
| `str \| None` | chuỗi, hoặc không có gì |
| `Iterable[int]`, `Sequence[int]`, `Mapping[str, int]` | bất cứ thứ gì lặp được; có chỉ số; tra được theo khóa |
| `Callable[[int], str]` | hàm nhận `int`, trả về `str` |

## Rộng khi nhận, cụ thể khi trả

Hàm chỉ lặp qua `prices` thì nhận `Iterable[int]`: người gọi đưa vào list, tuple hay generator đều được. Giá trị trả về thì ghi cụ thể (`dict[str, int]`), để người gọi biết chính xác mình có gì trong tay.

# Ví dụ

Cài mypy trong môi trường ảo của bạn: `uv add --dev mypy` (bài 023), hoặc `pip install -r requirements.txt`.

## Ví dụ mẫu (I Do)

### Code đúng, và code sai

`orders.py`:

```python
# module: typed code checked by mypy
from collections.abc import Iterable


def total(prices: Iterable[int], discount: float = 0.0) -> int:
    return round(sum(prices) * (1 - discount))


def find_name(users: dict[int, str], user_id: int) -> str | None:
    return users.get(user_id)


def greeting(users: dict[int, str], user_id: int) -> str:
    name = find_name(users, user_id)
    if name is None:
        return "Chào bạn"
    return f"Chào {name.title()}"


print(total([30_000, 45_000], discount=0.1))
print(greeting({1: "lan"}, 1), "|", greeting({}, 1))
```

`broken_types.py` gọi sai có chủ ý:

```python
# module: deliberate mistakes, shown to mypy
from orders import find_name, total

total("30000")
total([30_000], discount="10%")

name = find_name({1: "lan"}, 1)
print(name.upper())


def average(scores: list[float]) -> float:
    if scores:
        return sum(scores) / len(scores)
```

Chạy cả hai (`demo.sh`):

```
$ python3 orders.py
67500
Chào Lan | Chào bạn
$ mypy --strict orders.py
Success: no issues found in 1 source file
$ mypy --strict broken_types.py
broken_types.py:4: error: Argument 1 to "total" has incompatible type "str"; expected "Iterable[int]"  [arg-type]
broken_types.py:4: note: Following member(s) of "str" have conflicts:
broken_types.py:4: note:     Expected:
broken_types.py:4: note:         def __iter__(self) -> Iterator[int]
broken_types.py:4: note:     Got:
broken_types.py:4: note:         def __iter__(self) -> Iterator[str]
broken_types.py:5: error: Argument "discount" to "total" has incompatible type "str"; expected "float"  [arg-type]
broken_types.py:8: error: Item "None" of "str | None" has no attribute "upper"  [union-attr]
broken_types.py:11: error: Missing return statement  [return]
Found 4 errors in 1 file (checked 1 source file)
```

Đọc từng lỗi:

- `total("30000")` nguy hiểm vì chuỗi cũng lặp được, nhưng từng phần tử là `str` chứ không phải `int`.
- `name.upper()`: `find_name` có thể trả về `None`. mypy bắt bạn xử lý trường hợp đó. `greeting` trong `orders.py` cho thấy cách làm: sau `if name is None: return`, mypy hiểu `name` chắc chắn là `str`.
- `average` quên trả về khi danh sách rỗng.

Phần trong ngoặc vuông cuối dòng, như `[arg-type]`, là mã lỗi để tra cứu.

### Kiểu theo hình dạng

`shapes.py` có vài công cụ cho dự án lớn hơn:

```python
# module: structural typing, literals and generics
from collections.abc import Callable, Sequence
from typing import Literal, Protocol, TypedDict

type Channel = Literal["email", "sms"]


class Sender(Protocol):
    def send(self, to: str, text: str) -> bool: ...


class ConsoleSender:
    def send(self, to: str, text: str) -> bool:
        print(f"{to}: {text}")
        return True


class Order(TypedDict):
    id: int
    total: int


def notify(sender: Sender, channel: Channel, orders: Sequence[Order]) -> int:
    return sum(sender.send(channel, f"đơn {order['id']}") for order in orders)


def first[T](items: Sequence[T], matches: Callable[[T], bool]) -> T | None:
    for item in items:
        if matches(item):
            return item
    return None


print(notify(ConsoleSender(), "sms", [{"id": 7, "total": 100}]))
print(first([3, 8, 12], lambda n: n > 5))
```

- **`Protocol`**: "có phương thức `send` như thế này là được". `ConsoleSender` không cần kế thừa gì.
- **`Literal`**: chỉ nhận đúng vài giá trị.
- **`TypedDict`**: `dict` có các khóa cố định, hợp với dữ liệu JSON.
- **`def first[T]`**: `T` là kiểu bất kỳ, nhưng kiểu trả về đi theo kiểu đưa vào.

`misuse.py` dùng sai cả bốn, và mypy bắt được hết (`advanced.sh`):

```python
# module: mistakes against shapes.py
from shapes import ConsoleSender, first, notify

notify(ConsoleSender(), "fax", [])
notify("not a sender", "sms", [])
notify(ConsoleSender(), "sms", [{"id": 1}])
length: int = first(["a"], lambda text: text == "a")
```

```
$ python3 shapes.py
sms: đơn 7
1
8
$ mypy --strict shapes.py misuse.py
misuse.py:4: error: Argument 2 to "notify" has incompatible type "Literal['fax']"; expected "Literal['email', 'sms']"  [arg-type]
misuse.py:5: error: Argument 1 to "notify" has incompatible type "str"; expected "Sender"  [arg-type]
misuse.py:6: error: Missing key "total" for TypedDict "Order"  [typeddict-item]
misuse.py:7: error: Incompatible types in assignment (expression has type "int | None", variable has type "int")  [assignment]
misuse.py:7: error: List item 0 has incompatible type "str"; expected "int"  [list-item]
misuse.py:7: error: Non-overlapping equality check (left operand type: "int", right operand type: "Literal['a']")  [comparison-overlap]
Found 6 errors in 1 file (checked 2 source files)
```

## Cùng làm (We Do): đọc cổng từ cấu hình

Biến môi trường có thể không có, hoặc không phải là số:

```python
def parse_port(text: ____, default: int = 8000) -> ____:
    if text is None or not text.isdigit():
        return ____
    return ____
```

Gợi ý: `os.environ.get("PORT")` trả về kiểu gì? Nếu đảo hai điều kiện quanh `or` thì mypy có đồng ý không?

Đáp án: `str | None`, `int`, `default`, `int(text)`. Đảo lại thì `text.isdigit()` chạy trước khi biết `text` có phải `None`, nên mypy báo lỗi, và chương trình cũng hỏng thật.

## Tự làm (You Do)

Thêm type hint rồi chạy `mypy --strict`. Lời giải nằm trong `you_do.py`.

1. `count_words(text)`: đếm số lần xuất hiện của từng từ.
2. `merge(parts)`: cộng nhiều `dict` lại. Tham số nên có kiểu rộng tới đâu?
3. Lấy một file cũ của bạn, thêm type hint cho mọi hàm. mypy tìm ra gì?

```python
# module: solutions for the exercises
from collections.abc import Iterable, Mapping


def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def parse_port(text: str | None, default: int = 8000) -> int:
    if text is None or not text.isdigit():
        return default
    return int(text)


def merge(parts: Iterable[Mapping[str, int]]) -> dict[str, int]:
    result: dict[str, int] = {}
    for part in parts:
        for key, value in part.items():
            result[key] = result.get(key, 0) + value
    return result


print(count_words("một hai một"), parse_port(None), parse_port("9000"), merge([{"a": 1}, {"a": 2, "b": 3}]))
```

```
{'một': 2, 'hai': 1} 8000 9000 {'a': 3, 'b': 3}
Success: no issues found in 1 source file
```

`counts: dict[str, int] = {}` cần ghi kiểu, vì từ `{}` mypy không đoán được bên trong sẽ chứa gì.

# Lỗi hay gặp

1. **Tưởng Python sẽ chặn sai kiểu.** `not_checked.py`:

```python
def double(n: int) -> int:
    return n * 2


print(double("ha"))
print(double.__annotations__["n"])
```

```
haha
<class 'int'>
```

   Hàm nhận chuỗi mà không phàn nàn. Dữ liệu từ bên ngoài vẫn phải tự kiểm tra.

2. **Rải `Any` hoặc `# type: ignore` cho hết lỗi.** `Any` tắt kiểm tra cho mọi thứ nó chạm vào. Nếu thật sự phải bỏ qua, ghi rõ mã lỗi: `# type: ignore[arg-type]`, kèm lý do.
3. **Ghi `list` trống không.** `--strict` đòi kiểu bên trong: `list[int]`.
4. **Ghi `-> str` cho hàm có lúc trả về `None`.** Người gọi tin vào chữ ký và chương trình nổ ở nơi khác. Ghi `str | None`.
5. **Cú pháp cũ trong tài liệu cũ.** `List[int]`, `Optional[str]` từ module `typing` vẫn chạy; bây giờ viết `list[int]` và `str | None`.

# Tóm tắt

- Type hint mô tả hàm nhận gì, trả gì; Python không kiểm tra lúc chạy.
- `mypy --strict` tìm lỗi mà không cần chạy chương trình.
- Giá trị có thể thiếu thì ghi `| None` và xử lý nó.
- Tham số nhận kiểu rộng, kết quả trả kiểu cụ thể.
- `Protocol` cho "miễn là có phương thức này".

Bài tiếp theo: `039-dataclasses`, dùng type hint để sinh ra cả lớp dữ liệu.
