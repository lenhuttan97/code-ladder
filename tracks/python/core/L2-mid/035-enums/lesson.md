---
title: "Enum: tập giá trị cố định, có tên"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/028-inheritance
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/enum.html
  - https://docs.python.org/3/howto/enum.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thay các chuỗi hoặc số rời rạc bằng một lớp `Enum`.
2. Đổi qua lại giữa thành viên enum và dữ liệu thô (JSON, cơ sở dữ liệu).
3. Đặt hành vi liên quan vào trong enum.
4. Chọn giữa `Enum`, `IntEnum` và `StrEnum`.

# Giải thích

Bài 028 dùng lớp để mô hình hóa đối tượng. Có những thứ đơn giản hơn: trạng thái đơn hàng chỉ có thể là một trong ba giá trị. Nhiều chương trình lưu nó bằng chuỗi
`"paid"`. Gõ nhầm thành `"piad"` thì Python không phản đối gì, và điều kiện âm thầm sai.

**Enum** (enumeration) là một kiểu mà bạn liệt kê hết các giá trị hợp lệ. Mỗi giá trị là một **thành viên**, có `name` (tên trong code) và `value` (dữ liệu đi kèm).

- Gõ nhầm tên thì có `AttributeError` ngay.
- Dữ liệu lạ từ bên ngoài thì có `ValueError` ngay tại chỗ đọc vào.
- Đọc chữ ký hàm là biết có những lựa chọn nào.

Mỗi thành viên chỉ tồn tại **một lần**, nên so sánh bằng `is` hay `==` đều được.

# Ví dụ

## Ví dụ mẫu (I Do): trạng thái đơn hàng

```python
from enum import Enum


class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    CANCELLED = "cancelled"


status = OrderStatus.PAID
print(status, "|", repr(status))
print(status.name, "|", status.value)
print("compare:", status is OrderStatus.PAID, status == "paid")
print("from data:", OrderStatus("cancelled"))
print("all:", [member.value for member in OrderStatus])

try:
    OrderStatus("shipped")
except ValueError as error:
    print("ValueError:", error)
```

Kết quả của `demo.py`:

```
OrderStatus.PAID | <OrderStatus.PAID: 'paid'>
PAID | paid
compare: True False
from data: OrderStatus.CANCELLED
all: ['pending', 'paid', 'cancelled']
ValueError: 'shipped' is not a valid OrderStatus
```

- `OrderStatus("cancelled")` đổi dữ liệu thô thành enum. Làm việc này ở **ranh giới**, tức lúc đọc JSON hay đọc từ cơ sở dữ liệu, rồi bên trong chỉ dùng enum.
- `.value` đi chiều ngược lại, khi ghi ra ngoài.
- `status == "paid"` là `False`: thành viên enum không phải là chuỗi.

## Hành vi đi cùng dữ liệu

`behaviour.py` thêm quy tắc chuyển trạng thái:

```python
from enum import Enum, auto


class OrderStatus(Enum):
    PENDING = auto()
    PAID = auto()
    CANCELLED = auto()

    def can_become(self, other):
        return other in _NEXT[self]


_NEXT = {
    OrderStatus.PENDING: {OrderStatus.PAID, OrderStatus.CANCELLED},
    OrderStatus.PAID: {OrderStatus.CANCELLED},
    OrderStatus.CANCELLED: set(),
}


def label(status):
    match status:
        case OrderStatus.PENDING:
            return "Chờ thanh toán"
        case OrderStatus.PAID:
            return "Đã thanh toán"
        case OrderStatus.CANCELLED:
            return "Đã hủy"


print(OrderStatus.PENDING.can_become(OrderStatus.PAID))
print(OrderStatus.CANCELLED.can_become(OrderStatus.PAID))
print([label(status) for status in OrderStatus])
```

```
True
False
['Chờ thanh toán', 'Đã thanh toán', 'Đã hủy']
```

`auto()` tự đánh số khi giá trị không quan trọng. Đừng dùng `auto()` cho enum được lưu ra ngoài: chèn thêm một thành viên vào giữa sẽ đổi số của các thành viên sau.

## `IntEnum` và `StrEnum`

```python
import json
from enum import Enum, IntEnum, StrEnum


class Priority(IntEnum):
    LOW = 1
    HIGH = 3


class Role(StrEnum):
    ADMIN = "admin"
    GUEST = "guest"


class Color(Enum):
    RED = "red"


print("sorts:", sorted([Priority.HIGH, Priority.LOW]))
print("is an int:", Priority.HIGH > 2, "| is a str:", Role.ADMIN == "admin")
print("json:", json.dumps({"role": Role.ADMIN, "priority": Priority.HIGH}))
try:
    json.dumps({"color": Color.RED})
except TypeError as error:
    print("TypeError:", error)
```

Kết quả của `number_and_text.py`:

```
sorts: [<Priority.LOW: 1>, <Priority.HIGH: 3>]
is an int: True | is a str: True
json: {"role": "admin", "priority": 3}
TypeError: Object of type Color is not JSON serializable
```

Thành viên `IntEnum` **là** một số, `StrEnum` (từ Python 3.11) **là** một chuỗi. Chúng tiện khi ghi JSON hoặc khi code cũ đang so với số hay chuỗi. Đổi lại, chúng so được với mọi số và
chuỗi khác, nên mất bớt sự an toàn. Mặc định hãy chọn `Enum`.

## Cùng làm (We Do): cỡ ly

Mỗi cỡ có mã và phụ thu. Giá trị của thành viên có thể là tuple, và `__init__` tách nó ra thành thuộc tính:

```python
class Size(Enum):
    SMALL = ("S", 0)
    LARGE = ____

    def __init__(self, ____, ____):
        self.code = code
        self.extra_price = extra_price


def drink_price(base, size):
    return base + ____
```

Gợi ý: hàm `drink_price` không cần câu `if` nào.

Đáp án (`we_do.py`):

```python
from enum import Enum


class Size(Enum):
    SMALL = ("S", 0)
    LARGE = ("L", 15_000)

    def __init__(self, code, extra_price):
        self.code = code
        self.extra_price = extra_price


def drink_price(base, size):
    return base + size.extra_price


print(drink_price(30_000, Size.LARGE), Size.LARGE.code)
```

```
45000 L
```

Thêm cỡ mới chỉ là thêm một dòng trong enum. So với chuỗi `if size == "S": ... elif ...` rải rác nhiều nơi, không có chỗ nào để sót.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `Weekday` với thuộc tính `is_weekend` và phương thức `next()`; sau `SUN` là `MON`.
2. `Channel.parse(text)`: nhận cả `" SMS "`, và khi sai thì báo lỗi có liệt kê giá trị hợp lệ.
3. `Permission`: một người có thể có **nhiều** quyền cùng lúc. Tìm hiểu `Flag` và toán tử `|`.

```python
"""Solutions for the exercises."""
from enum import Enum, Flag, auto


class Weekday(Enum):
    MON = 1
    TUE = 2
    WED = 3
    THU = 4
    FRI = 5
    SAT = 6
    SUN = 7

    @property
    def is_weekend(self):
        return self in (Weekday.SAT, Weekday.SUN)

    def next(self):
        return Weekday(self.value % 7 + 1)


class Channel(Enum):
    EMAIL = "email"
    SMS = "sms"

    @classmethod
    def parse(cls, text):
        """Accept any letter case and list the valid values in the error."""
        try:
            return cls(text.strip().lower())
        except ValueError:
            allowed = ", ".join(member.value for member in cls)
            raise ValueError(f"unknown channel {text!r}, use one of: {allowed}") from None


class Permission(Flag):
    READ = auto()
    WRITE = auto()
    DELETE = auto()


def can_edit(permission):
    return Permission.READ | Permission.WRITE in permission
```

# Lỗi hay gặp

```python
from enum import Enum


def ship(status):
    if status == "piad":
        return "shipped"
    return "waiting"


print("typo in a string:", ship("paid"))


class Status(Enum):
    PAID = "paid"
    DONE = "paid"


print("same value makes an alias:", list(Status), Status.DONE is Status.PAID)
print("enum == raw value:", Status.PAID == "paid")

try:
    Status.PIAD
except AttributeError as error:
    print("typo in an enum:", error)
```

Kết quả của `misconceptions.py`:

```
typo in a string: waiting
same value makes an alias: [<Status.PAID: 'paid'>] True
enum == raw value: False
typo in an enum: type object 'Status' has no attribute 'PIAD'
```

1. **Dùng chuỗi rời rạc.** Đơn đã trả tiền mà vẫn `waiting`, vì trong hàm gõ nhầm `"piad"`. Với enum, gõ nhầm tên thành viên là lỗi ngay.
2. **Hai thành viên cùng giá trị.** `DONE` chỉ là tên khác của `PAID`, và không xuất hiện khi lặp. Thêm `@enum.unique` để bị báo lỗi khi vô tình trùng.
3. **So enum với giá trị thô.** `Status.PAID == "paid"` là `False` và không có cảnh báo. Đổi dữ liệu sang enum trước khi so.

# Tóm tắt

- Enum liệt kê mọi giá trị hợp lệ và báo lỗi sớm khi gõ nhầm.
- `Lớp(value)` để đọc vào, `.value` để ghi ra.
- Quy tắc liên quan tới các giá trị đặt trong enum.
- `IntEnum`, `StrEnum` khi cần hoạt động như số hoặc chuỗi; còn lại dùng `Enum`.
- `Flag` khi có thể chọn nhiều giá trị cùng lúc.

Bài tiếp theo: `036-regex`, tìm và trích dữ liệu trong chuỗi theo mẫu.
