---
title: "Dataclass: lớp dữ liệu không cần viết lặp"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/038-type-hints
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/dataclasses.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi một lớp chỉ chứa dữ liệu sang `@dataclass` và nói được nó tự viết giúp những phương thức nào.
2. Đặt giá trị mặc định đúng cách cho `list` và `dict` bằng `default_factory`.
3. Tạo lớp bất biến với `frozen=True` và kiểm tra dữ liệu trong `__post_init__`.
4. Chọn giữa dataclass, `dict`, tuple và lớp thường.

# Giải thích

Bài 034 viết `__init__`, `__repr__`, `__eq__` bằng tay. Với lớp chỉ chứa dữ liệu, ba phương thức đó luôn theo một khuôn, và thêm một trường là phải sửa ba chỗ. Quên một chỗ thì `==` cho kết quả
sai mà không có lỗi nào.

Bài 038 đã dùng type hint cho tham số. **Dataclass** đọc type hint đặt trong thân lớp, coi mỗi dòng `tên: kiểu` là một **trường**, rồi tự viết các phương thức đó.

| Tùy chọn | Tác dụng |
|---|---|
| `@dataclass` | có `__init__`, `__repr__`, `__eq__` |
| `order=True` | thêm `<`, `<=`, `>`, `>=`, so các trường từ trên xuống |
| `frozen=True` | không cho gán lại trường; băm được, nên dùng làm khóa `dict` được |
| `kw_only=True` | bắt buộc gọi bằng tên tham số |
| `slots=True` | tốn ít bộ nhớ hơn, và chặn gán nhầm tên trường |

Python **không kiểm tra** type hint khi chạy. Đó là việc của công cụ như mypy.

# Ví dụ

## Ví dụ mẫu (I Do): viết tay và dataclass

```python
from dataclasses import asdict, dataclass, field, replace


class ProductByHand:
    def __init__(self, name, price, tags=None):
        self.name = name
        self.price = price
        self.tags = tags if tags is not None else []

    def __repr__(self):
        return f"ProductByHand(name={self.name!r}, price={self.price!r}, tags={self.tags!r})"

    def __eq__(self, other):
        if not isinstance(other, ProductByHand):
            return NotImplemented
        return (self.name, self.price, self.tags) == (other.name, other.price, other.tags)


@dataclass
class Product:
    name: str
    price: int
    tags: list[str] = field(default_factory=list)


print(ProductByHand("Vở", 10_000))
notebook = Product("Vở", 10_000)
print(notebook)
print("equal:", notebook == Product("Vở", 10_000))
print("copy with a change:", replace(notebook, price=12_000))
print("as dict:", asdict(notebook))
```

Kết quả của `demo.py`:

```
ProductByHand(name='Vở', price=10000, tags=[])
Product(name='Vở', price=10000, tags=[])
equal: True
copy with a change: Product(name='Vở', price=12000, tags=[])
as dict: {'name': 'Vở', 'price': 10000, 'tags': []}
```

- 15 dòng viết tay thành 4 dòng, và không thể quên cập nhật `__eq__` khi thêm trường.
- `field(default_factory=list)` gọi `list()` cho **mỗi** đối tượng mới, nên các sản phẩm không dùng chung một danh sách.
- `replace` tạo bản sao có sửa vài trường, còn bản gốc giữ nguyên.

## Bất biến và kiểm tra dữ liệu

```python
from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int = 0

    def __post_init__(self):
        if self.major < 0 or self.minor < 0:
            raise ValueError("version numbers cannot be negative")

    @property
    def is_stable(self):
        return self.major >= 1


release = Version(1, 2)
print("newest:", max(Version(1, 2), Version(1, 10), Version(0, 9)))
print("in a set:", len({release, Version(1, 2)}), "| stable:", release.is_stable)

for action in (lambda: setattr(release, "minor", 3), lambda: Version(-1)):
    try:
        action()
    except (FrozenInstanceError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
```

Kết quả của `frozen.py`:

```
newest: Version(major=1, minor=10)
in a set: 1 | stable: True
FrozenInstanceError: cannot assign to field 'minor'
ValueError: version numbers cannot be negative
```

- `1.10` mới hơn `1.2`: các trường được so như số, không phải như chuỗi.
- `__post_init__` chạy ngay sau `__init__`. Kiểm tra ở đây thì không thể tồn tại một `Version` sai.
- Lớp dataclass vẫn là lớp thường, nên thêm phương thức và `property` thoải mái.

`frozen` chỉ chặn việc gán lại trường. Nếu trường là một `list`, vẫn thêm phần tử vào danh sách đó được. Muốn bất biến thật thì dùng `tuple`.

## Cùng làm (We Do): đơn hàng

`note` chỉ là ghi chú, nên hai đơn khác nhau ở `note` vẫn được coi là bằng nhau. Mỗi đơn có `dict` số lượng riêng:

```python
@dataclass
class Order:
    customer: str
    quantities: dict[str, int] = ____
    note: str = field(default="", ____)

    def add(self, product, quantity=1):
        self.quantities[product] = ____ + quantity
```

Gợi ý: `field` có tham số quyết định trường nào tham gia vào `==`. Sản phẩm chưa có trong đơn thì số lượng cũ là bao nhiêu?

Đáp án (`we_do.py`):

```python
from dataclasses import dataclass, field


@dataclass
class Order:
    customer: str
    quantities: dict[str, int] = field(default_factory=dict)
    note: str = field(default="", compare=False)

    def add(self, product, quantity=1):
        self.quantities[product] = self.quantities.get(product, 0) + quantity


first, second = Order("Lan"), Order("Lan", note="giao buổi sáng")
print("equal while empty:", first == second)
first.add("tea", 2)
print(first)
print(second)
```

```
equal while empty: True
Order(customer='Lan', quantities={'tea': 2}, note='')
Order(customer='Lan', quantities={}, note='giao buổi sáng')
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `Point`: bất biến, dùng làm khóa `dict` được, có `distance_to`.
2. `Rectangle`: `area` được tính tự động và không truyền vào được; cạnh không dương thì báo lỗi.
3. `Settings`: chỉ gọi bằng tên tham số, không để lộ `password` khi in, và tạo được từ một `dict` có thể thừa khóa.

```python
"""Solutions for the exercises."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Point:
    x: float
    y: float

    def distance_to(self, other):
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("sides must be positive")
        self.area = self.width * self.height


@dataclass(kw_only=True, slots=True)
class Settings:
    host: str
    port: int = 5432
    password: str = field(repr=False)

    @classmethod
    def from_dict(cls, data):
        known = {name: data[name] for name in cls.__dataclass_fields__ if name in data}
        return cls(**known)
```

`repr=False` ở bài 3 giữ mật khẩu không lọt vào log khi ai đó in đối tượng.

## Chọn kiểu nào?

- Dữ liệu có hình dạng cố định, dùng ở nhiều nơi: dataclass.
- Khóa không biết trước (đếm từ, bảng tra): `dict`.
- Hai, ba giá trị trả về từ một hàm, dùng ngay: tuple.
- Đối tượng chủ yếu là hành vi, giấu trạng thái bên trong: lớp thường.

# Lỗi hay gặp

```python
from dataclasses import dataclass

try:
    @dataclass
    class Cart:
        items: list = []
except ValueError as error:
    print("ValueError:", error)

try:
    @dataclass
    class User:
        name: str = "guest"
        email: str
except TypeError as error:
    print("TypeError:", error)


@dataclass
class Price:
    amount: int


print("types are not checked:", Price("ten"))


@dataclass
class Forgot:
    amount = 0


print("no annotation, no field:", Forgot() == Forgot(), Forgot())
```

Kết quả của `misconceptions.py`:

```
ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory
TypeError: non-default argument 'email' follows default argument 'name'
types are not checked: Price(amount='ten')
no annotation, no field: True Forgot()
```

1. **Mặc định là `[]`.** Dataclass từ chối ngay, vì mọi đối tượng sẽ dùng chung một danh sách. Dùng `field(default_factory=list)`.
2. **Trường bắt buộc đứng sau trường có mặc định.** Giống quy tắc của tham số hàm. Đổi thứ tự, hoặc dùng `kw_only=True`.
3. **Tưởng kiểu được kiểm tra.** `Price("ten")` tạo được bình thường. Kiểm tra trong `__post_init__`, hoặc dùng thư viện như Pydantic ở nơi nhận dữ liệu từ ngoài.
4. **Quên ghi kiểu.** `amount = 0` không có `: int` thì không phải là trường: nó không xuất hiện trong `__init__`, `repr` hay `==`.

# Tóm tắt

- `@dataclass` sinh `__init__`, `__repr__`, `__eq__` từ các dòng `tên: kiểu`.
- Giá trị mặc định thay đổi được thì dùng `default_factory`.
- `frozen=True` cho giá trị bất biến và băm được; `__post_init__` để kiểm tra.
- Type hint không được kiểm tra lúc chạy.

Bài tiếp theo: `040-pytest-basics`, viết test tự động cho các hàm và lớp của bạn.
