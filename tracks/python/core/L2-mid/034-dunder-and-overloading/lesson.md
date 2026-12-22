---
title: "Dunder method: đối tượng dùng được như kiểu có sẵn"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/028-inheritance
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/reference/datamodel.html
  - https://docs.python.org/3/library/functools.html#functools.total_ordering
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nối mỗi cú pháp (`+`, `==`, `len()`, `[...]`) với dunder method tương ứng.
2. Viết `__repr__` hữu ích cho việc gỡ lỗi, và phân biệt với `__str__`.
3. Nạp chồng toán tử mà không thay đổi các toán hạng.
4. Trả về `NotImplemented` đúng lúc, và giữ `__eq__` khớp với `__hash__`.

# Giải thích

Bài 028 ghi đè phương thức của lớp cha. Bài 031 và 033 đã dùng `__iter__`, `__enter__`. Các tên có hai gạch dưới ở mỗi đầu gọi là **dunder method**
(double underscore). Bạn hiếm khi gọi chúng trực tiếp; **Python gọi chúng** khi gặp một cú pháp nhất định.

| Bạn viết | Python gọi |
|---|---|
| `a + b` | `a.__add__(b)` |
| `a == b`, `a < b` | `a.__eq__(b)`, `a.__lt__(b)` |
| `print(a)`, `repr(a)` | `a.__str__()`, `a.__repr__()` |
| `len(a)`, `x in a` | `a.__len__()`, `a.__contains__(x)` |
| `a[i]`, `a[i] = v` | `a.__getitem__(i)`, `a.__setitem__(i, v)` |
| `a(x)` | `a.__call__(x)` |

Nhờ vậy, một kiểu do bạn viết hoạt động với `sorted`, `max`, `sum`, `in` và mọi thứ có sẵn.

## `__repr__` cho lập trình viên, `__str__` cho người dùng

`__repr__` nên trông giống đoạn code tạo ra đối tượng, vì nó hiện trong traceback, trong debugger và khi in một danh sách. `__str__` là dạng đẹp để hiển thị. Chỉ viết
được một thì viết `__repr__`: thiếu `__str__`, Python dùng `__repr__` thay.

## `NotImplemented`

Khi không biết cách cộng với kiểu kia, **trả về** `NotImplemented` (không `raise`). Python sẽ thử hỏi phía bên kia, qua `__radd__`. Cả hai bên đều không biết thì Python tự ném
`TypeError` với thông báo rõ ràng.

# Ví dụ

## Ví dụ mẫu (I Do): kiểu tiền tệ

`money.py`:

```python
# module used by demo.py and the tests
import functools


@functools.total_ordering
class Money:
    def __init__(self, amount, currency="VND"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self):
        return f"{self.amount:,} {self.currency}"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return self.amount < other.amount

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def __mul__(self, quantity):
        if not isinstance(quantity, int):
            return NotImplemented
        return Money(self.amount * quantity, self.currency)

    __rmul__ = __mul__

    def _check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError(f"cannot mix {self.currency} and {other.currency}")
```

Lý do của từng quyết định:

- `__add__` tạo `Money` **mới**. Không ai muốn `a + b` làm đổi `a`.
- Cộng VND với USD là vô nghĩa, nên báo lỗi ngay thay vì cho ra con số sai.
- `__rmul__` phục vụ `2 * tea`: `int` không biết nhân với `Money`, nên Python hỏi bên phải.
- `total_ordering` suy ra `<=`, `>`, `>=` từ `__eq__` và `__lt__`.
- Hai đối tượng bằng nhau phải có cùng hash. Vì vậy `__hash__` dùng đúng các trường mà `__eq__` so sánh.

Dùng thử (`demo.py`):

```python
from money import Money

tea, cake = Money(30_000), Money(45_000)
print(tea + cake)
print(2 * tea, "|", tea * 2)
print([tea, cake])
print("equal:", tea == Money(30_000), "| cheaper:", tea < cake, "| max:", max(tea, cake))
print("in a set:", len({tea, Money(30_000), cake}))

for action in (lambda: tea + 5, lambda: tea + Money(1, "USD")):
    try:
        action()
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
```

```
75,000 VND
60,000 VND | 60,000 VND
[Money(30000, 'VND'), Money(45000, 'VND')]
equal: True | cheaper: True | max: 45,000 VND
in a set: 2
TypeError: unsupported operand type(s) for +: 'Money' and 'int'
ValueError: cannot mix VND and USD
```

Danh sách in bằng `__repr__`, còn `print(tea + cake)` dùng `__str__`.

## Đối tượng như một dãy

```python
class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, position):
        return self._songs[position]

    def __contains__(self, song):
        return song.lower() in (saved.lower() for saved in self._songs)


playlist = Playlist("Mưa", "Nắng", "Gió")
print(len(playlist), playlist[0], playlist[-1], playlist[:2])
print("nắng" in playlist, [song for song in playlist])
print("empty is falsy:", bool(Playlist()))
```

Kết quả của `container.py`:

```
3 Mưa Gió ['Mưa', 'Nắng']
True ['Mưa', 'Nắng', 'Gió']
empty is falsy: False
```

Lớp không có `__iter__` nhưng vẫn lặp được, vì Python thử `__getitem__(0)`, `__getitem__(1)`, ... cho tới khi gặp `IndexError`. Có `__len__` thì đối tượng rỗng được coi là sai trong `if`.

## Cùng làm (We Do): vectơ hai chiều

```python
class Vector:
    ...
    def ____(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return ____
        return ____ == ____

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return ____
```

Gợi ý: so hai tuple gọn hơn so từng trường. `__add__` có được sửa `self.x` không?

Đáp án (`we_do.py`):

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)


print(Vector(1, 2) + Vector(3, 4))
print(Vector(1, 2) == Vector(1, 2), Vector(1, 2) == "Vector(1, 2)")
```

```
Vector(4, 6)
True False
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_money.py`.

1. `Temperature`: sắp xếp được bằng `sorted`. Chỉ cần thêm phương thức so sánh nào?
2. `Cart`: dùng `cart["tea"] = 2`, `cart["tea"]`, `del cart["tea"]`, `len(cart)`. Sản phẩm chưa có thì trả về 0; số lượng không dương thì báo lỗi.
3. `Multiplier(3)` dùng được như hàm: `Multiplier(3)(5) == 15`.

```python
"""Solutions for the exercises."""


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __repr__(self):
        return f"Temperature({self.celsius})"

    def __eq__(self, other):
        return self.celsius == other.celsius if isinstance(other, Temperature) else NotImplemented

    def __lt__(self, other):
        return self.celsius < other.celsius if isinstance(other, Temperature) else NotImplemented


class Cart:
    def __init__(self):
        self._quantities = {}

    def __setitem__(self, product, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self._quantities[product] = quantity

    def __getitem__(self, product):
        return self._quantities.get(product, 0)

    def __delitem__(self, product):
        del self._quantities[product]

    def __iter__(self):
        return iter(self._quantities)

    def __len__(self):
        return len(self._quantities)


class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        return value * self.factor
```

# Lỗi hay gặp

```python
class Point:
    def __init__(self, x):
        self.x = x

    def __eq__(self, other):
        return self.x == other.x


try:
    {Point(1)}
except TypeError as error:
    print("no __hash__:", error)

try:
    print(Point(1) == None)
except AttributeError as error:
    print("no isinstance check:", error)


class Bag:
    def __init__(self, items):
        self.items = items

    def __add__(self, other):
        self.items += other.items
        return self


a, b = Bag([1]), Bag([2])
total = a + b
print("a was changed:", a.items)
```

Kết quả của `misconceptions.py`:

```
no __hash__: cannot use 'Point' as a set element (unhashable type: 'Point')
no isinstance check: 'NoneType' object has no attribute 'x'
a was changed: [1, 2]
```

1. **Viết `__eq__` mà quên `__hash__`.** Python tự tắt hash của lớp, nên đối tượng không vào được `set` hay làm khóa `dict`. Đó là hành vi cố ý: hash cũ không còn khớp với cách so sánh mới.
2. **Không kiểm tra kiểu trong `__eq__`.** So với `None` hay kiểu khác sẽ lỗi thay vì trả về `False`. Trả về `NotImplemented` thì Python tự cho ra `False`.
3. **Sửa toán hạng trong `__add__`.** `a + b` làm `a` thay đổi. Chỉ `+=` (`__iadd__`) mới được phép làm vậy.
4. **Nạp chồng cho vui.** `user1 + user2` nghĩa là gì? Nếu người đọc phải mở code ra xem, hãy dùng một phương thức có tên.

# Tóm tắt

- Cú pháp có sẵn gọi dunder method tương ứng của đối tượng.
- Luôn viết `__repr__`; thêm `__str__` khi cần dạng hiển thị khác.
- Toán tử tạo đối tượng mới, không sửa toán hạng.
- Kiểu lạ thì trả về `NotImplemented`.
- `__eq__` và `__hash__` phải dùng cùng các trường.

Bài tiếp theo: `035-enums`, một kiểu có số giá trị cố định.
