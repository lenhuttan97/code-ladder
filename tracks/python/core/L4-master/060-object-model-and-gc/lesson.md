---
title: ""Object model và bộ nhớ: khi nào một đối tượng chết""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L4-master/059-cpython-bytecode
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/gc.html
  - https://docs.python.org/3/reference/datamodel.html  # objects, __del__, __slots__
  - https://docs.python.org/3/library/weakref.html
  - https://docs.python.org/3/library/tracemalloc.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ tên và đối tượng, phân biệt `del` tên với việc đối tượng bị hủy.
2. Giải thích đếm tham chiếu và vì sao cần thêm bộ dọn vòng.
3. Tìm nguyên nhân bộ nhớ tăng mãi trong một chương trình Python.
4. Dùng `weakref` khi muốn trỏ tới mà không giữ sống.

# Giải thích

Ở bài 059, lệnh `LOAD_FAST_BORROW` đọc biến mà "không tăng số đếm tham chiếu". Bài này nói về số đếm đó.

## Biến là nhãn, đối tượng là vật

Mọi giá trị trong Python là một đối tượng có danh tính, kiểu và nội dung. Tên biến chỉ là nhãn dán lên đối tượng. Gán `b = a` dán thêm một nhãn, không chép gì. Phần tử của list, khóa của dict cũng là các nhãn kiểu này; gọi chung là **tham chiếu**.

## Đếm tham chiếu

CPython ghi trong mỗi đối tượng số tham chiếu đang trỏ tới nó. Số này về 0 là đối tượng bị hủy ngay lập tức. Vì thế file mở trong hàm thường đóng khi hàm kết thúc. Dù vậy, đó là hành vi của CPython, không phải cam kết của ngôn ngữ.

## Vòng tham chiếu

`left.other = right` và `right.other = left`: xóa hai tên đi, mỗi bên vẫn còn một tham chiếu từ bên kia. Số đếm không bao giờ về 0. **Bộ dọn vòng** (module `gc`) thỉnh thoảng đi tìm các nhóm chỉ trỏ lẫn nhau và dọn chúng.

# Ví dụ

## Ví dụ mẫu (I Do): đối tượng chết lúc nào?

`lifetime.py`:

```python
import gc


class Connection:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("  closed", self.name)


gc.disable()

print("del one name")
first = Connection("A")
second = first
del first
print("  still open:", second.name)
del second

print("a cycle")
left, right = Connection("B"), Connection("C")
left.other, right.other = right, left
del left, right
print("  names are gone, nothing closed yet")
print("  collected:", gc.collect() >= 2)
```

```
del one name
  still open: A
  closed A
a cycle
  names are gone, nothing closed yet
  closed B
  closed C
  collected: True
```

1. `del first` gỡ một nhãn. Đối tượng A vẫn sống vì `second` còn trỏ tới. `del` không hủy đối tượng.
2. Gỡ nhãn cuối cùng thì A chết ngay, trước khi dòng kế tiếp chạy.
3. B và C không còn tên nào, nhưng vẫn giữ nhau. Chúng chỉ chết khi `gc.collect()` chạy.

Ví dụ tắt `gc` tự động để thấy rõ thời điểm. Trong chương trình thật, đừng tắt nó và cũng hiếm khi cần gọi bằng tay.

## Nhìn số đếm

`names.py`:

```python
import sys

a = ["tea"]
b = a
b.append("milk")
print(a, a is b)

alone = object()
start = sys.getrefcount(alone)
box = [alone, alone]
print("references added by the list:", sys.getrefcount(alone) - start)
box.clear()
print("after clear:", sys.getrefcount(alone) - start)
```

```
['tea', 'milk'] True
references added by the list: 2
after clear: 0
```

Script in **chênh lệch**, vì bản thân số tuyệt đối gồm cả tham chiếu tạm của lần gọi hàm. List chứa cùng đối tượng hai lần thì cộng hai.

## Trỏ tới mà không giữ sống

`weak_cache.py`:

```python
import weakref


class Image:
    def __init__(self, name):
        self.name = name


strong, weak = {}, weakref.WeakValueDictionary()
image = Image("logo")
strong["logo"] = weak["logo"] = image

del image
print("strong cache keeps it:", "logo" in weak)
strong.clear()
print("weak cache lets it go:", "logo" in weak)
```

```
strong cache keeps it: True
weak cache lets it go: False
```

Dict thường giữ ảnh sống mãi. `WeakValueDictionary` nhìn được ảnh chừng nào còn người khác dùng, rồi tự bỏ mục đó.

## Đối tượng tốn bao nhiêu?

`sizes.py`:

```python
import sys


class Plain:
    def __init__(self):
        self.x, self.y = 1, 2


class Slotted:
    __slots__ = ("x", "y")

    def __init__(self):
        self.x, self.y = 1, 2


print("list of 1000 ints, the list only:", sys.getsizeof(list(range(1000))))
print("slotted is smaller:", sys.getsizeof(Slotted()) < sys.getsizeof(Plain()) + sys.getsizeof(Plain().__dict__))
try:
    Slotted().z = 3
except AttributeError as error:
    print("AttributeError:", error)
```

```
list of 1000 ints, the list only: 8056
slotted is smaller: True
AttributeError: 'Slotted' object has no attribute 'z' and no __dict__ for setting new attributes
```

`getsizeof` chỉ đo cái vỏ: list 1000 phần tử là 8056 byte cho các con trỏ, chưa kể 1000 số nguyên. `__slots__` bỏ `dict` của từng đối tượng, có ích khi bạn tạo hàng triệu đối tượng nhỏ. Đổi lại không gắn thêm thuộc tính mới được.

## Cùng làm (We Do): tìm chỗ rò rỉ

Một dịch vụ chạy vài ngày thì hết bộ nhớ. Đây là phần nghi ngờ (`misconception_leak.py`):

```python
import tracemalloc
from functools import cache


@cache
def report(order_id):
    return "x" * 10_000


tracemalloc.start()
for order_id in range(1000):
    report(order_id)
print("kept after the loop:", tracemalloc.get_traced_memory()[0] // 1_000_000, "MB or more")
print("entries:", report.cache_info().currsize)
report.cache_clear()
print("after cache_clear:", tracemalloc.get_traced_memory()[0] // 1_000_000, "MB")
```

Trả lời trước khi xem kết quả:

```
Python có bộ dọn rác, vậy vì sao vẫn rò rỉ?        ____
Ai đang giữ các chuỗi?                             ____
Sửa một dòng để giới hạn:                          ____
```

```
kept after the loop: 10 MB or more
entries: 1000
after cache_clear: 0 MB
```

Đáp án: bộ dọn chỉ dọn thứ **không ai giữ**; bảng nhớ của `@cache` giữ mọi kết quả từng tính; thay bằng `@lru_cache(maxsize=128)`. Hầu hết "rò rỉ" trong Python có dạng này: một dict, list hoặc cache ở mức module chỉ thêm mà không bớt.

## Tự làm (You Do)

1. Dự đoán: `a = []; a.append(a); del a`. Đếm tham chiếu có dọn được không?
2. Viết `Node` có `parent` và `children` sao cho bỏ gốc thì cả cây chết ngay, không cần `gc`.
3. Dùng `tracemalloc` so hai snapshot trong chương trình của bạn: dòng nào giữ thêm nhiều bộ nhớ nhất sau 1000 vòng lặp?

Lời giải bài 2:

`you_do.py`:

```python
import weakref


class Node:
    """Exercise 2: the child points back to its parent without keeping it alive."""

    def __init__(self, name, parent=None):
        self.name = name
        self._parent = weakref.ref(parent) if parent else None
        self.children = []
        if parent:
            parent.children.append(self)

    @property
    def parent(self):
        return self._parent() if self._parent else None


if __name__ == "__main__":
    root = Node("root")
    leaf = Node("leaf", root)
    print(leaf.parent.name)
    del root
    print(leaf.parent)
```

```
root
None
```

Bài 1: không, list tự trỏ vào chính nó là vòng một phần tử; phải chờ `gc`.

# Lỗi hay gặp

## 1. So sánh giá trị bằng `is`

`misconception_is.py`:

```python
small, also_small = int("256"), int("256")
big, also_big = int("257"), int("257")
print("256:", small == also_small, small is also_small)
print("257:", big == also_big, big is also_big)
```

```
256: True True
257: True False
```

Vì sao: CPython tạo sẵn các số nguyên nhỏ (từ −5 tới 256) và dùng chung. `is` hỏi "có phải cùng một đối tượng", nên kết quả phụ thuộc chi tiết cài đặt. Sửa: dùng `==` cho giá trị. Chỉ dùng `is` cho `None` và những đối tượng duy nhất.

## 2. Dựa vào `__del__` để đóng tài nguyên

`__del__` có thể chạy rất muộn khi đối tượng nằm trong vòng, hoặc không chạy khi chương trình tắt. Sửa: dùng `with` (bài 033).

## 3. "`del x` giải phóng bộ nhớ của x"

`del` gỡ một nhãn. Còn nhãn khác thì đối tượng còn. Và khi đối tượng đã chết, bộ nhớ thường được Python giữ lại để dùng tiếp, nên con số của hệ điều hành có thể không giảm.

## 4. Giữ exception làm sống cả frame

Lưu `error` vào một list toàn cục thì traceback của nó giữ mọi frame, và mỗi frame giữ mọi biến cục bộ. Sửa: lưu chuỗi mô tả thay cho đối tượng lỗi.

# Tóm tắt

- Tên là nhãn; `del` gỡ nhãn.
- Số tham chiếu về 0 thì đối tượng chết ngay trong CPython.
- Vòng tham chiếu cần bộ dọn vòng.
- Rò rỉ trong Python thường là một cấu trúc sống lâu chỉ thêm mà không bớt.
- `weakref` trỏ tới mà không giữ sống.

Bài tiếp theo: `061-gil-internals`, ai bảo vệ các số đếm này khi có nhiều thread.
