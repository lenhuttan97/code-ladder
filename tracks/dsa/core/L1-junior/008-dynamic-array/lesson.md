---
title: "Tự cài mảng động"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/001-array-vs-linked-list
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # sequence, dynamic array, amortized
  - https://docs.python.org/3/faq/design.html#how-are-lists-implemented-in-cpython  # list là mảng động
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayList.html  # add chạy khấu hao O(1)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tự cài mảng động có `append`, `get`, `insert`, `pop` trên một mảng cố định.
- Đếm số lần chép để giải thích vì sao tăng gấp đôi tốt hơn tăng thêm từng ô.
- Giải thích "khấu hao O(1)" bằng lời của mình.
- Nêu độ phức tạp từng thao tác và so với `list`, `ArrayList`.

# Giải thích

Bài 001 nói mảng có chỗ cố định, đầy thì phải "dọn nhà" sang chỗ rộng hơn. `list` của Python thêm bao nhiêu
cũng được, vậy bên trong nó dọn nhà lúc nào, và vì sao vẫn nhanh? Ta tự cài một cái để thấy.

## 1. Hai con số: `size` và `capacity`

**Mảng động** giữ một mảng thường lớn hơn số phần tử đang có:

- `size`: số phần tử thật.
- `capacity`: số ô đã xin.

`append` ghi vào ô `size` rồi tăng `size`: O(1). Chỉ khi `size == capacity` mới phải dọn nhà.

## 2. Dọn nhà: rộng thêm bao nhiêu?

Dọn nhà là xin mảng mới và chép hết phần tử sang: O(n). Thêm `n` phần tử vào mảng trống:

- Mỗi lần rộng thêm **1 ô**: lần nào cũng dọn. Tổng số lần chép là 1 + 2 + ... + (n−1), khoảng n²/2.
- Mỗi lần rộng **gấp đôi**: chép 1, 2, 4, 8, ... Tổng nhỏ hơn 2n.

Với một triệu phần tử: khoảng 500 tỷ lần chép so với khoảng 1 triệu.

## 3. Khấu hao O(1)

Một lần `append` có thể tốn O(n) khi trúng lúc dọn nhà. Nhưng dọn xong, có `n` ô trống mới, nên `n` lần sau
đều rẻ. Chia đều tổng chi phí cho mọi lần gọi, mỗi lần chỉ tốn một hằng số. Cách tính này gọi là **khấu hao**
(amortized).

Khấu hao khác trung bình theo may rủi: ở đây không có gì ngẫu nhiên, `n` lần `append` **chắc chắn** tốn không
quá khoảng 3n bước.

## 4. Chèn và xóa ở giữa

`insert(i, x)` phải dời mọi phần tử từ `i` về sau sang phải một ô, và phải dời **từ cuối lên** để không ghi đè.
Tốn O(n). Xóa cuối là O(1), xóa đầu là O(n).

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `dynamic_array.py`

Python không có mảng cố định thuần, nên ta dùng `[None] * capacity` và tự cấm mình gọi `append` hay `insert` trên
nó.

```python
class DynamicArray:
    def __init__(self):
        self._items = [None]
        self._size = 0
        self.copies = 0

    def __len__(self):
        return self._size

    def get(self, index):
        self._check(index, self._size)
        return self._items[index]

    def append(self, value):
        self.insert(self._size, value)

    def insert(self, index, value):
        self._check(index, self._size + 1)
        if self._size == len(self._items):
            self._grow()
        for i in range(self._size, index, -1):
            self._items[i] = self._items[i - 1]
        self._items[index] = value
        self._size += 1

    def _grow(self):
        bigger = [None] * (2 * len(self._items))
        for i in range(self._size):
            bigger[i] = self._items[i]
            self.copies += 1
        self._items = bigger

    def _check(self, index, limit):
        if index < 0 or index >= limit:
            raise IndexError(f"vị trí {index} ngoài khoảng")


if __name__ == "__main__":
    array = DynamicArray()
    for value in "abcde":
        array.append(value)
    array.insert(1, "X")
    print([array.get(i) for i in range(len(array))])
    for n in [1_000, 10_000, 100_000]:
        array = DynamicArray()
        for i in range(n):
            array.append(i)
        print(f"n = {n}: chép {array.copies} lần")
```

Kết quả:

```text
['a', 'X', 'b', 'c', 'd', 'e']
n = 1000: chép 1023 lần
n = 10000: chép 16383 lần
n = 100000: chép 131071 lần
```

Vì sao viết thế này?

- `n` gấp 10 thì số lần chép cũng chỉ tăng cỡ 10 lần: tổng là O(n), chia cho `n` lần thêm được hằng số.
- `append` gọi `insert` ở cuối; vòng `for` dời phần tử khi đó chạy 0 lần nên vẫn rẻ.
- `range(self._size, index, -1)` đi từ cuối về. Đi xuôi thì ô đầu tiên bị chép đè lên cả dãy.
- `_check` nhận giới hạn khác nhau: đọc thì vị trí phải nhỏ hơn `size`, chèn thì được bằng `size`.
- `__len__` để `len(array)` dùng được.

| Thao tác | Thời gian |
|---|---|
| `get(i)` | O(1) |
| `append` | khấu hao O(1), xấu nhất O(n) |
| `insert(0, x)` | O(n) |
| bộ nhớ | O(n), tối đa khoảng gấp đôi số phần tử |

## Cùng làm (We Do): `we_do_pop.py`

Yêu cầu: thêm `pop()` xóa và trả về phần tử cuối. Khi chỉ còn dùng **một phần tư** số ô thì thu nhỏ còn một nửa.

Điền các chỗ trống. Gợi ý: xóa khỏi mảng trống thì sao?

```python
from dynamic_array import DynamicArray


class ShrinkingArray(DynamicArray):
    def capacity(self):
        return len(self._items)

    def pop(self):
        if ____:
            raise IndexError("mảng trống")
        self._size -= 1
        value = self._items[____]
        self._items[self._size] = None
        if 0 < self._size <= ____:
            self._items = self._items[: self.capacity() // 2]
        return value
```

Đáp án (`we_do_pop.py`):

```python
from dynamic_array import DynamicArray


class ShrinkingArray(DynamicArray):
    def capacity(self):
        return len(self._items)

    def pop(self):
        if self._size == 0:
            raise IndexError("mảng trống")
        self._size -= 1
        value = self._items[self._size]
        self._items[self._size] = None
        if 0 < self._size <= self.capacity() // 4:
            self._items = self._items[: self.capacity() // 2]
        return value


if __name__ == "__main__":
    array = ShrinkingArray()
    for i in range(9):
        array.append(i)
    print("9 phần tử, sức chứa", array.capacity())
    for _ in range(5):
        array.pop()
    print("4 phần tử, sức chứa", array.capacity())
```

Kết quả:

```text
9 phần tử, sức chứa 16
4 phần tử, sức chứa 8
```

Vì sao đợi tới một phần tư mà không thu nhỏ ngay khi còn một nửa? Nếu thu ở một nửa, mảng vừa đầy lại; `append`,
`pop`, `append`, `pop`... ở đúng ranh giới sẽ dọn nhà mỗi lần. Gán `None` vào ô bỏ đi để Python thu hồi được đối
tượng cũ.

## Tự làm (You Do)

1. **`you_do_1_growth.py`** — đếm số lần chép khi thêm 1000 phần tử nếu mỗi lần chỉ rộng thêm 1 ô (bắt đầu từ sức chứa
   1), không cần cài cả lớp. Kết quả: `499500`.
2. **`you_do_2_remove.py`** — kế thừa `DynamicArray`, viết `remove_at(index)` xóa một vị trí và dồn các phần tử sau lên.
   Từ `a b c d`, xóa vị trí 1. Kết quả: `b`, `['a', 'c', 'd']`.
3. **`you_do_3_find.py`** — kế thừa `DynamicArray`, viết `index_of(value)` trả về vị trí đầu tiên hoặc `-1`. Độ phức tạp?
   Với `[5, 3, 5]`, tìm 5 và 9. Kết quả: `0`, `-1`.

# Khác ở Java và Node.js

**Java**: `ArrayList` là mảng động; `add` cuối cũng khấu hao O(1). Mảng thường `int[]` có kích thước cố định thật, nên tự cài
bằng Java không cần tự cấm mình. `new ArrayList<>(1_000_000)` đặt trước sức chứa để khỏi dọn nhà nhiều lần:

```java
List<Integer> list = new ArrayList<>(1_000_000);
```

**Node.js**: `Array` của JavaScript tự co giãn. Ghi vượt cuối không báo lỗi mà tạo "lỗ":

```javascript
const a = [1, 2];
a[5] = 9;
console.log(a.length); // 6
```

# Lỗi hay gặp

## 1. Dời phần tử sai chiều

Đoạn này không báo lỗi mà làm mất dữ liệu (`wrong_shift.py`):

```python
items = ["a", "b", "c", None]
for i in range(1, 4):
    items[i] = items[i - 1]
print(items)
```

Kết quả:

```text
['a', 'a', 'a', 'a']
```

Vì sao: ô 1 nhận `a`, rồi ô 2 nhận giá trị **mới** của ô 1. Cách sửa: đi từ cuối về, `range(3, 0, -1)`.

## 2. Nhầm `size` với `capacity`

Đoạn này trả về ô rác (`wrong_capacity.py`):

```python
items = ["a", "b", "c", None]
size = 3
print("Phần tử cuối:", items[len(items) - 1])
print("Đúng ra:", items[size - 1])
```

Kết quả:

```text
Phần tử cuối: None
Đúng ra: c
```

Vì sao: `len(items)` là sức chứa. Cách sửa: mọi phép tính vị trí dùng `size`.

## 3. Dùng `insert(0, x)` trong vòng lặp

Không sai kết quả, nhưng mỗi lần dời cả mảng, `n` lần là O(n²). Cách sửa: `append` rồi đảo ngược một lần, hoặc dùng `deque`
(bài 010).

# Tóm tắt

- Mảng động = mảng cố định + `size`; đầy thì chép sang mảng gấp đôi.
- Gấp đôi thì tổng số lần chép dưới 2n, nên `append` khấu hao O(1); tăng từng ô thì O(n²).
- Đọc O(1); chèn hay xóa ở đầu và giữa O(n).
- Thu nhỏ ở một phần tư, không phải một nửa.

Bài tiếp theo: `009-linked-list-impl` — cấu trúc không cần dời phần tử khi chèn.
