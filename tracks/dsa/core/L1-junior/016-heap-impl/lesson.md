---
title: "Tự cài heap và hàng đợi ưu tiên"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/015-binary-tree-and-bst-impl
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # binary heap, build heap O(n)
  - https://docs.python.org/3/library/heapq.html  # heappush, heappop, heapify, mẹo dùng tuple
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/PriorityQueue.html  # min-heap
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài min-heap trong một mảng, có `push` và `pop`.
- Tính vị trí cha và con bằng công thức chỉ số.
- Dựng heap từ mảng có sẵn trong O(n).
- Dùng `heapq` làm hàng đợi ưu tiên, kể cả khi cần lấy lớn nhất.

# Giải thích

Phòng cấp cứu không khám theo thứ tự đến mà theo mức nặng. Cần cấu trúc trả lời nhanh một câu: "ai gấp nhất?", trong khi người mới vẫn liên tục vào. Mảng đã sắp thì
thêm O(n); mảng chưa sắp thì tìm O(n). **Heap** cho cả hai là O(log n).

## 1. Luật heap

**Min-heap** là cây nhị phân thỏa hai điều:

- **Hình dạng**: các tầng đầy từ trên xuống, tầng cuối đầy từ trái sang. Nhờ vậy cao đúng cỡ log n.
- **Thứ tự**: cha không lớn hơn con. Vì thế nhỏ nhất nằm ở gốc.

Luật này lỏng hơn BST: hai con không có thứ tự với nhau. Heap không giúp tìm một giá trị bất kỳ.

## 2. Cây trong mảng

Hình dạng đầy đặn cho phép ghi cây theo từng tầng vào mảng, không cần con trỏ. Nút ở vị trí `i`:

- con trái `2i + 1`, con phải `2i + 2`
- cha `(i - 1) // 2`

```
      2                 vị trí: 0  1  2  3  4
    /   \               mảng : [2, 5, 3, 9, 6]
   5     3
  / \
 9   6
```

## 3. Hai thao tác sửa

- `push`: đặt vào cuối mảng (giữ hình dạng), rồi **nổi lên**: còn nhỏ hơn cha thì đổi chỗ.
- `pop`: lấy gốc ra, đưa phần tử **cuối** lên gốc, rồi **chìm xuống**: đổi chỗ với con **nhỏ hơn** cho tới khi đúng luật.

Mỗi lần đi một đường từ gốc tới lá: O(log n).

## 4. Dựng heap O(n)

Có sẵn `n` phần tử: cho chìm xuống lần lượt từ nút cha cuối cùng về gốc. Nhìn như O(n log n), nhưng một nửa số nút là lá (không làm gì), một phần tư chỉ chìm tối đa
1 tầng, ... Tổng lại là O(n). Thao tác này tên là **heapify**.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `min_heap.py`

```python
class MinHeap:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def push(self, value):
        self.items.append(value)
        self._sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            raise IndexError("heap trống")
        smallest = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self._sift_down(0)
        return smallest

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.items[parent] <= self.items[i]:
                return
            self._swap(i, parent)
            i = parent

    def _sift_down(self, i):
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < len(self.items) and self.items[child] < self.items[smallest]:
                    smallest = child
            if smallest == i:
                return
            self._swap(i, smallest)
            i = smallest

    def _swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]


if __name__ == "__main__":
    heap = MinHeap()
    for value in [9, 5, 3, 6, 2]:
        heap.push(value)
        print("thêm", value, heap.items)
    print("lấy", heap.pop(), heap.items)
    print("lấy hết:", [heap.pop() for _ in range(len(heap))])
```

Kết quả:

```text
thêm 9 [9]
thêm 5 [5, 9]
thêm 3 [3, 9, 5]
thêm 6 [3, 6, 5, 9]
thêm 2 [2, 3, 5, 9, 6]
lấy 2 [3, 6, 5, 9]
lấy hết: [3, 5, 6, 9]
```

Vì sao viết thế này?

- Theo dõi "thêm 2": vào vị trí 4, cha là vị trí 1 (6) nên đổi; lên vị trí 1, cha là 3 nên đổi tiếp; tới gốc.
- `pop` đưa phần tử **cuối** lên, không đưa con lên. Lấy cuối thì hình dạng cây không thủng.
- `if self.items` xử lý trường hợp vừa lấy phần tử duy nhất.
- `_sift_down` chọn con nhỏ hơn trong hai con. Đổi với con lớn hơn thì con nhỏ kia thành con của số lớn hơn nó, sai luật.
- Lấy ra lần lượt cho dãy tăng dần: đó là **heap sort**, O(n log n).

## Cùng làm (We Do): `we_do_heapify.py`

Yêu cầu: dựng heap từ một mảng có sẵn, và lấy `k` số nhỏ nhất mà không sắp xếp cả mảng.

Điền các chỗ trống. Gợi ý: nút cha cuối cùng là cha của phần tử cuối.

```python
def heapify(values):
    heap = MinHeap()
    heap.items = list(values)
    for i in range(____, -1, -1):
        heap.____(i)
    return heap


def k_smallest(values, k):
    heap = heapify(values)
    return [____ for _ in range(k)]
```

Đáp án (`we_do_heapify.py`):

```python
from min_heap import MinHeap


def heapify(values):
    heap = MinHeap()
    heap.items = list(values)
    for i in range(len(heap.items) // 2 - 1, -1, -1):
        heap._sift_down(i)
    return heap


def k_smallest(values, k):
    heap = heapify(values)
    return [heap.pop() for _ in range(k)]


if __name__ == "__main__":
    prices = [40, 10, 30, 50, 20, 60]
    print(heapify(prices).items)
    print(k_smallest(prices, 3))
```

Kết quả:

```text
[10, 20, 30, 50, 40, 60]
[10, 20, 30]
```

Phải đi từ dưới lên: khi cho nút `i` chìm, hai nhánh con của nó đã là heap đúng. `k_smallest` tốn O(n + k log n), rẻ hơn sắp xếp khi `k` nhỏ.

## Tự làm (You Do)

1. **`you_do_1_is_heap.py`** — viết `is_min_heap(items)`. Thử `[2, 5, 3, 9, 6]` và `[2, 5, 3, 4]`. Kết quả: `True`, `False`.
2. **`you_do_2_triage.py`** — dùng `heapq` với tuple `(mức, thứ tự đến, tên)`: mức nhỏ là gấp hơn, cùng mức thì ai đến trước khám trước. Đến lần lượt: `Lan` mức 3,
   `Minh` mức 1, `Hoa` mức 3, `Tú` mức 2. Kết quả: `Minh Tú Lan Hoa`.
3. **`you_do_3_max.py`** — `heapq` cho nhỏ nhất. Lấy số lớn nhất của `[4, 9, 7]` bằng cách đẩy số **âm**. Kết quả: `9`.

# Khác ở Java và Node.js

**Python**: `heapq` là các hàm làm việc trên list thường: `heapq.heapify(a)`, `heappush(a, x)`, `heappop(a)`. `a[0]` là nhỏ nhất.

**Java**: `PriorityQueue` là min-heap; muốn lớn nhất thì đưa bộ so sánh:

```java
PriorityQueue<Integer> smallest = new PriorityQueue<>();
PriorityQueue<Integer> largest = new PriorityQueue<>(Comparator.reverseOrder());
```

In hay duyệt `PriorityQueue` **không** theo thứ tự; chỉ `poll()` mới lần lượt đúng thứ tự.

**Node.js**: không có heap trong thư viện chuẩn. Tự cài như trên, hoặc sắp lại mảng nếu dữ liệu nhỏ.

# Lỗi hay gặp

## 1. Tưởng mảng heap đã được sắp xếp

Đoạn này lấy sai ba số nhỏ nhất (`wrong_slice.py`):

```python
import heapq

items = [1, 9, 2, 10, 11, 3]
heapq.heapify(items)
print(items[:3])
print(heapq.nsmallest(3, items))
```

Kết quả:

```text
[1, 9, 2]
[1, 2, 3]
```

Vì sao: chỉ `items[0]` được bảo đảm. Cách sửa: `heappop` nhiều lần hoặc `heapq.nsmallest`.

## 2. Đẩy những thứ không so sánh được

Sai (`broken_compare.py`):

```python
import heapq

heap = []
heapq.heappush(heap, (1, {"name": "Lan"}))
heapq.heappush(heap, (1, {"name": "Minh"}))
```

Lỗi thật:

```text
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

Vì sao: mức bằng nhau thì tuple so tiếp phần tử sau, là hai dict. Cách sửa: chèn một số thứ tự ở giữa, `(1, order, data)`, không bao giờ trùng.

## 3. Sửa giá trị bên trong heap

Gán `heap[2] = 0` làm sai luật mà không báo gì; lần `heappop` sau trả về kết quả sai. Cách sửa: đẩy bản mới vào và bỏ qua bản cũ khi lấy ra, hoặc gọi lại `heapify`.

# Tóm tắt

- Min-heap: cây đầy đặn, cha không lớn hơn con, nhỏ nhất ở gốc.
- Trong mảng: con `2i+1`, `2i+2`; cha `(i-1)//2`.
- `push` nổi lên, `pop` đưa phần tử cuối lên rồi chìm xuống: O(log n).
- `heapify` từ dưới lên: O(n).

Bài tiếp theo: `017-graph-representation-bfs-dfs` — lưu và đi khắp một đồ thị.
