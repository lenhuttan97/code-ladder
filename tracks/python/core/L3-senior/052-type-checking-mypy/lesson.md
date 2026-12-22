---
title: "mypy trên cả project: siết dần từng bước"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L2-mid/038-type-hints
  - tracks/python/core/L3-senior/051-project-layout
status: verified
scene3d: null
sources:
  - https://mypy.readthedocs.io/en/stable/getting_started.html
  - https://mypy.readthedocs.io/en/stable/existing_code.html
  - https://mypy.readthedocs.io/en/stable/common_issues.html
  - https://typing.python.org/en/latest/spec/protocol.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nói được mypy bỏ qua những gì khi chưa bật chế độ chặt.
2. Đưa mypy vào code cũ theo từng module, không phải sửa hết một lần.
3. Xử lý giá trị có thể là `None` mà không tắt cảnh báo.
4. Viết hàm generic và mô tả đối tượng cần dùng bằng `Protocol`.

# Giải thích

Bài 038 chú thích kiểu cho từng hàm. Trên một project lớn, câu hỏi khó hơn: bật kiểm tra thế nào để vừa có ích, vừa không ngập trong lỗi?

## Hàm không chú thích thì không được kiểm tra

Mặc định, mypy bỏ qua thân của hàm **không có** chú thích kiểu, và coi kết quả của nó là `Any`. `Any` nghĩa là "gì cũng được", nên mọi phép tính với nó đều qua. Dòng chữ
`Success` lúc này chỉ có nghĩa là chưa tìm thấy gì.

## Siết theo module

`--strict` bật nhiều kiểm tra cùng lúc. Với code cũ, hãy:

1. chạy mypy mặc định trên cả project, sửa lỗi;
2. bật kiểm tra chặt cho module mới hoặc module quan trọng;
3. mở rộng dần danh sách đó.

## Protocol: cần làm được gì, không cần là ai

Hàm gửi thông báo chỉ cần một thứ có phương thức `send`. `Protocol` ghi ra yêu cầu đó. Lớp nào có `send` đúng kiểu là dùng được, không phải kế thừa.

# Ví dụ

`check.sh` gọi mypy qua `uv`, nên không cần cài sẵn:

```bash
# Type-check the files given as arguments, or the finished examples.
uv run -q --no-project --with mypy==2.5.0 mypy --cache-dir=/dev/null "${@:-finished}"
```

## Ví dụ mẫu (I Do): từ `Success` giả tới `Success` thật

`samples/prices.py` có một lỗi thật: sản phẩm không có trong bảng giá thì `find_price` trả `None`.

```python
PRICES = {"pen": 5, "book": 30}


def find_price(product):
    return PRICES.get(product)


def total(product: str, quantity: int) -> int:
    return find_price(product) * quantity
```

**Bước 1**, mypy mặc định (`step1_untyped.sh`):

```
Success: no issues found in 1 source file
```

**Bước 2**, thêm `--strict` (`step2_strict.sh`):

```
samples/prices.py:4: error: Function is missing a type annotation  [no-untyped-def]
samples/prices.py:9: error: Returning Any from function declared to return "int"  [no-any-return]
samples/prices.py:9: error: Call to untyped function "find_price" in typed context  [no-untyped-call]
Found 3 errors in 1 file (checked 1 source file)
```

mypy chưa thấy lỗi `None`, nhưng đã nói đúng chỗ nó bị mù: `find_price` không có chú thích.

**Bước 3**, chú thích `find_price(product: str) -> int | None` trong `samples/prices_typed.py` (`step3_typed.sh`):

```
samples/prices_typed.py:9: error: Unsupported operand types for * ("None" and "int")  [operator]
samples/prices_typed.py:9: note: Left operand is of type "int | None"
Found 1 error in 1 file (checked 1 source file)
```

Lỗi thật hiện ra, chưa cần chạy chương trình.

**Bước 4**, quyết định phải làm gì khi không có giá (`finished/prices.py`):

```python
def total(product: str, quantity: int) -> int:
    price = find_price(product)
    if price is None:
        raise KeyError(product)
    return price * quantity
```

Sau `if price is None: raise`, mypy hiểu `price` chắc chắn là `int`. Việc này gọi là **thu hẹp kiểu** (narrowing). Chạy `step4_finished.sh` trên cả thư mục `finished`:

```
Success: no issues found in 3 source files
```

Cấu hình siết theo module, `pyproject.toml`:

```toml
[tool.mypy]
python_version = "3.12"
warn_unused_ignores = true

# New code is checked strictly.
[[tool.mypy.overrides]]
module = "finished.*"
disallow_untyped_defs = true
disallow_any_generics = true
no_implicit_reexport = true
```

Khối đầu áp dụng cho cả project, khối sau chỉ cho `finished`.

## Generic và Protocol

`finished/tools.py`:

```python
from collections.abc import Callable, Iterable
from typing import Protocol


def first_match[T](items: Iterable[T], accept: Callable[[T], bool]) -> T | None:
    for item in items:
        if accept(item):
            return item
    return None


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


class ConsoleNotifier:
    def send(self, message: str) -> None:
        print(message)


class MemoryNotifier:
    def __init__(self) -> None:
        self.sent: list[str] = []

    def send(self, message: str) -> None:
        self.sent.append(message)


def confirm_order(order_id: int, notifier: Notifier) -> None:
    notifier.send(f"order {order_id} confirmed")


confirm_order(7, ConsoleNotifier())
memory = MemoryNotifier()
confirm_order(8, memory)
```

- `first_match[T]`: kiểu trả về đi theo kiểu phần tử. Tìm trong `list[str]` thì được `str | None`. Cú pháp này cần Python 3.12 trở lên.
- `MemoryNotifier` dùng trong test, `ConsoleNotifier` dùng khi chạy. Cả hai không kế thừa gì.

`samples/wrong_notifier.py` đưa vào một lớp có `send` đòi thêm số điện thoại (`protocol_error.sh`):

```
samples/wrong_notifier.py:9: error: Argument 2 to "confirm_order" has incompatible type "SmsNotifier"; expected "Notifier"  [arg-type]
samples/wrong_notifier.py:9: note: Following member(s) of "SmsNotifier" have conflicts:
samples/wrong_notifier.py:9: note:     Expected:
samples/wrong_notifier.py:9: note:         def send(self, message: str) -> None
samples/wrong_notifier.py:9: note:     Got:
samples/wrong_notifier.py:9: note:         def send(self, message: str, phone: str) -> None
Found 1 error in 1 file (checked 1 source file)
```

Thông báo ghi cả hai chữ ký cạnh nhau, nên thấy ngay thừa tham số `phone`.

## Cùng làm (We Do): email có thể thiếu

```python
class User(TypedDict):
    name: str
    email: ____


def email_domain(user: User) -> str:
    if user["email"] is ____:
        return ""
    return user["email"].partition("@")[2]
```

Gợi ý: nếu bỏ khối `if`, mypy sẽ báo gì ở dòng cuối? Kiểu của `email` phải nói ra khả năng nào?

Đáp án nằm trong `finished/you_do.py`:

```python
class User(TypedDict):
    name: str
    email: str | None


def email_domain(user: User) -> str:
    """Exercise 1: handle the missing email."""
    if user["email"] is None:
        return ""
    return user["email"].partition("@")[2]
```

## Tự làm (You Do)

Mỗi lời giải phải qua `bash check.sh --strict <file>`.

1. `group_by_first_letter(items, names)`: gom phần tử theo chữ đầu của tên, và kết quả giữ nguyên kiểu phần tử.
2. `cheapest(items)`: nhận mọi đối tượng có thuộc tính `price`. Viết `Protocol` cho nó.
3. Chọn một module trong project của bạn, thêm khối `[[tool.mypy.overrides]]` cho riêng module đó.

Lời giải bài 1 và 2:

```python
def group_by_first_letter[T](items: Iterable[T], names: Iterable[str]) -> dict[str, list[T]]:
    """Exercise 2: the lists keep the type of the items."""
    groups: dict[str, list[T]] = {}
    for item, name in zip(items, names):
        groups.setdefault(name[:1], []).append(item)
    return groups


class Priced(Protocol):
    """Exercise 3: anything with a price, no inheritance needed."""

    @property
    def price(self) -> int: ...


def cheapest(items: Iterable[Priced]) -> int:
    return min(item.price for item in items)
```

Bài 2 khai báo `price` bằng `@property`, tức chỉ cần đọc được. Nhờ vậy một `dataclass(frozen=True)` cũng phù hợp.

# Lỗi hay gặp

## 1. Tin rằng mypy kiểm tra dữ liệu lúc chạy

`samples/lying.py` đọc JSON từ bên ngoài:

```python
import json


def load_age(text: str) -> int:
    return json.loads(text)["age"]


print(load_age('{"age": "12"}') + 1)
```

```
Success: no issues found in 1 source file
TypeError: can only concatenate str (not "int") to str
```

Vì sao: `json.loads` trả về `Any`, nên mypy tin lời khai `-> int`. Chú thích kiểu không đổi và không kiểm tra giá trị khi chương trình chạy.

Sửa: dữ liệu từ ngoài vào phải được kiểm tra bằng code, như bài 058 sẽ làm.

## 2. Truyền `list[int]` vào chỗ cần `list[float]`

`samples/wrong_list.py`, chạy bằng `invariant_list.sh`:

```
samples/wrong_list.py:6: error: Argument 1 to "add_all" has incompatible type "list[int]"; expected "list[float]"  [arg-type]
samples/wrong_list.py:6: note: "list" is invariant -- see https://mypy.readthedocs.io/en/stable/common_issues.html#variance
samples/wrong_list.py:6: note: Consider using "Sequence" instead, which is covariant
Found 1 error in 1 file (checked 1 source file)
```

Vì sao: hàm nhận `list[float]` được phép thêm `0.5` vào danh sách. Nếu cho qua, `list[int]` của bạn sẽ chứa số thực.

Sửa: hàm chỉ đọc thì khai báo `Sequence[float]` hoặc `Iterable[float]`.

## 3. Dập lỗi bằng `# type: ignore` hoặc `cast`

`cast(int, value)` không đổi gì lúc chạy; nó chỉ bảo mypy im lặng. Lỗi `None` ở ví dụ mẫu sẽ quay lại thành `TypeError` trên máy khách.

Sửa: thu hẹp kiểu bằng `if`. Khi buộc phải bỏ qua, ghi rõ mã lỗi và lý do: `# type: ignore[arg-type]  # thư viện X khai báo sai kiểu`. Tùy chọn `warn_unused_ignores` báo khi dòng đó không còn cần.

# Tóm tắt

- Hàm không chú thích thì mypy không nhìn vào; `Success` chưa chắc là tốt.
- Siết dần theo module bằng `overrides`.
- `X | None` buộc bạn quyết định phải làm gì khi thiếu giá trị.
- `Protocol` mô tả thứ hàm cần, không cần kế thừa.
- mypy không kiểm tra dữ liệu lúc chạy.

Bài tiếp theo: `053-app-config`, đọc và kiểm tra cấu hình từ biến môi trường.
