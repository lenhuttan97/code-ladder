---
title: "Tự cài bảng băm"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/003-hash-table
  - tracks/dsa/core/L1-junior/009-linked-list-impl
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # hashing, chaining, load factor
  - https://docs.python.org/3/reference/datamodel.html#object.__hash__  # quan hệ giữa __eq__ và __hash__
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html  # load factor 0.75
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài bảng băm có `put`, `get`, `remove` bằng cách nối danh sách trong mỗi ngăn.
- Tính load factor và chia lại ngăn khi bảng quá đầy.
- Đo độ dài ngăn để giải thích vì sao tra cứu trung bình O(1), xấu nhất O(n).
- Nêu hai điều một khóa phải thỏa.

# Giải thích

Bài 003 giải thích ý tưởng: hàm băm đổi khóa thành số, số đó chọn ngăn. Bài này biến ý tưởng thành code, và trả lời câu hỏi còn
lại: khi dữ liệu nhiều lên thì sao vẫn nhanh?

## 1. Từ khóa tới ngăn

Hai bước: `hash(key)` cho một số nguyên, rồi `% số_ngăn` đưa nó về khoảng ngăn có thật. Có hữu hạn ngăn mà vô số khóa, nên hai khóa
rơi vào cùng ngăn là chuyện không tránh được. Đó là **va chạm** (collision).

## 2. Nối trong ngăn

**Chaining**: mỗi ngăn giữ một danh sách các cặp (khóa, giá trị). Tìm khóa là tới đúng ngăn rồi so từng cặp bằng `==`. Vì vậy phải lưu
cả khóa, không chỉ giá trị.

## 3. Load factor và chia lại ngăn

**Load factor** = số cặp / số ngăn, tức là độ dài trung bình của một ngăn. Giữ nó dưới một ngưỡng (ở đây 0,75) thì mỗi lần tìm chỉ so
khoảng một lần, bất kể có bao nhiêu cặp.

Vượt ngưỡng thì xin gấp đôi số ngăn và **xếp lại mọi cặp**. Không chép nguyên ngăn cũ sang được, vì `% số_ngăn` đã đổi. Việc này O(n),
nhưng hiếm, nên `put` khấu hao O(1), giống mảng động ở bài 008.

## 4. Khóa phải thế nào

- Hai khóa bằng nhau (`==`) phải có cùng `hash`. Nếu không, ta tìm nhầm ngăn.
- `hash` của khóa không được đổi khi nó đang ở trong bảng. Vì thế khóa nên là giá trị bất biến.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `hash_map.py`

```python
class HashMap:
    MAX_LOAD = 0.75

    def __init__(self, bucket_count=8):
        self._buckets = [[] for _ in range(bucket_count)]
        self._size = 0

    def __len__(self):
        return self._size

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > self.MAX_LOAD * len(self._buckets):
            self._resize(2 * len(self._buckets))

    def get(self, key, default=None):
        for existing, value in self._bucket(key):
            if existing == key:
                return value
        return default

    def _resize(self, bucket_count):
        pairs = [pair for bucket in self._buckets for pair in bucket]
        self._buckets = [[] for _ in range(bucket_count)]
        for key, value in pairs:
            self._bucket(key).append((key, value))

    def longest_bucket(self):
        return max(len(bucket) for bucket in self._buckets)


if __name__ == "__main__":
    prices = HashMap(bucket_count=4)
    prices.put(1, "bút")
    prices.put(5, "vở")
    prices.put(1, "bút chì")
    print(prices._buckets)
    print(prices.get(5), prices.get(9, "không có"), len(prices))

    big = HashMap()
    for i in range(10_000):
        big.put(i * 7, i)
    print("10000 cặp, ngăn dài nhất:", big.longest_bucket())
```

Kết quả:

```text
[[], [(1, 'bút chì'), (5, 'vở')], [], []]
vở không có 2
10000 cặp, ngăn dài nhất: 1
```

Vì sao viết thế này?

- Khóa 1 và 5 va chạm (`1 % 4 == 5 % 4`), cùng nằm trong ngăn 1. Trong Python, `hash` của số nguyên nhỏ là chính nó, nên ta tính tay được.
- `put` phải tìm khóa cũ trước. Thêm thẳng thì có hai cặp cùng khóa 1.
- `[[] for _ in range(n)]` tạo `n` list khác nhau. Lỗi số 1 cho thấy vì sao không viết `[[]] * n`.
- `_resize` xếp lại từng cặp qua `_bucket`, vốn dùng số ngăn mới.
- 10000 cặp mà không ngăn nào quá 1: mỗi lần `get` so đúng một lần.

| Thao tác | Trung bình | Xấu nhất |
|---|---|---|
| `get`, `put`, `remove` | O(1) | O(n), khi mọi khóa rơi vào một ngăn |

## Cùng làm (We Do): `we_do_remove.py`

Yêu cầu: thêm `remove(key)` trả về giá trị đã xóa, không có khóa thì báo `KeyError`; và `items()` trả về mọi cặp.

Điền các chỗ trống. Gợi ý: xóa xong phải cập nhật con số nào?

```python
class RemovableHashMap(HashMap):
    def remove(self, key):
        bucket = ____
        for i, (existing, value) in enumerate(bucket):
            if ____:
                bucket.pop(i)
                ____
                return value
        raise ____(key)

    def items(self):
        return [pair for ____ for pair in bucket]
```

Đáp án (`we_do_remove.py`):

```python
from hash_map import HashMap


class RemovableHashMap(HashMap):
    def remove(self, key):
        bucket = self._bucket(key)
        for i, (existing, value) in enumerate(bucket):
            if existing == key:
                bucket.pop(i)
                self._size -= 1
                return value
        raise KeyError(key)

    def items(self):
        return [pair for bucket in self._buckets for pair in bucket]


if __name__ == "__main__":
    ages = RemovableHashMap()
    ages.put(3, "ba")
    ages.put(11, "mười một")
    print(ages.remove(3), ages.items(), len(ages))
```

Kết quả:

```text
ba [(11, 'mười một')] 1
```

`return` ngay sau `bucket.pop(i)` nên vòng lặp không đi tiếp trên danh sách vừa bị sửa.

## Tự làm (You Do)

1. **`you_do_1_bad_hash.py`** — tạo lớp `BadKey` có `__hash__` luôn trả về 1 và `__eq__` so giá trị. Thêm 100 khóa vào `HashMap`, in độ dài
   ngăn dài nhất. Kết quả: `100`.
2. **`you_do_2_hash_set.py`** — cài `HashSet` có `add` (trả về `False` nếu đã có), `contains`, `__len__` dựa trên `HashMap`. Thêm 5, 5, 8. Kết
   quả: `True False True`, `2`.
3. **`you_do_3_text_hash.py`** — tự viết hàm băm chuỗi: bắt đầu từ 0, mỗi ký tự làm `h = (h * 31 + ord(ch)) % 2**32`. In kết quả của `"ab"` và
   `"ba"`. Kết quả: `3105`, `3135`. Vì sao không chỉ cộng `ord` lại?

# Khác ở Java và Node.js

**Java**: `HashMap` cũng nối trong ngăn và dùng load factor 0,75. Ngăn quá dài được đổi sang cây tìm kiếm, nên xấu nhất là O(log n) khi khóa so
sánh được. Khóa tự định nghĩa phải viết cả `equals` lẫn `hashCode`; `record` có sẵn cả hai. `hashCode()` có thể âm, nên tự cài thì dùng
`Math.floorMod(key.hashCode(), n)`.

**Node.js**: `Map` so khóa object theo **tham chiếu**, không có cách định nghĩa `equals`:

```javascript
const m = new Map();
m.set([1, 2], "A");
console.log(m.get([1, 2])); // undefined
```

Muốn dùng cặp số làm khóa thì đổi thành chuỗi, như `` `${x},${y}` ``.

# Lỗi hay gặp

## 1. Các ngăn dùng chung một danh sách

Đoạn này không báo lỗi mà mọi ngăn giống nhau (`wrong_shared_buckets.py`):

```python
buckets = [[]] * 4
buckets[1].append("bút")
print(buckets)
```

Kết quả:

```text
[['bút'], ['bút'], ['bút'], ['bút']]
```

Vì sao: `* 4` lặp lại tham chiếu tới **một** list. Cách sửa: `[[] for _ in range(4)]`.

## 2. Chép ngăn cũ khi tăng số ngăn

Đoạn này làm mất khóa (`wrong_resize.py`):

```python
buckets = [[], [5], [], []]
print("Trước:", 5 in buckets[5 % len(buckets)])
buckets = buckets + [[], [], [], []]
print("Sau:", 5 in buckets[5 % len(buckets)])
```

Kết quả:

```text
Trước: True
Sau: False
```

Vì sao: 8 ngăn thì khóa 5 thuộc ngăn 5, nhưng nó còn nằm ở ngăn 1. Cách sửa: xếp lại từng khóa.

## 3. Có `__eq__` mà quên `__hash__`

Sai (`broken_no_hash.py`):

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)


print({Point(1, 2): "A"})
```

Lỗi thật:

```text
TypeError: cannot use 'Point' as a dict key (unhashable type: 'Point')
```

Vì sao: định nghĩa `__eq__` thì Python bỏ `__hash__` mặc định, vì hai điểm bằng nhau mà `hash` khác nhau sẽ hỏng bảng. Cách sửa: thêm
`def __hash__(self): return hash((self.x, self.y))`.

# Tóm tắt

- Ngăn = `hash(key) % số_ngăn`; va chạm thì nối danh sách trong ngăn.
- `put` tìm khóa cũ trước để không trùng.
- Load factor vượt ngưỡng thì gấp đôi số ngăn và xếp lại mọi cặp; khấu hao O(1).
- Khóa bằng nhau phải cùng `hash`, và không đổi khi đang trong bảng.

Bài tiếp theo: `012-binary-search-impl` — tìm trong mảng đã sắp xếp.
