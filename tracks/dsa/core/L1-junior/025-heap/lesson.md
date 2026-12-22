---
title: "Heap: luôn có sẵn phần tử lớn nhất hoặc nhỏ nhất"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/016-heap-impl
  - tracks/dsa/core/L1-junior/024-trees-dfs
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/kth-largest-element-in-a-stream/
  - https://leetcode.com/problems/last-stone-weight/
  - https://docs.python.org/3/library/heapq.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra bài cần lấy lớn nhất hoặc nhỏ nhất **nhiều lần** trong khi dữ liệu thay đổi.
- Giữ `k` phần tử lớn nhất bằng một **min**-heap cỡ `k`.
- Dùng số âm để có max-heap trong Python.
- Giải LeetCode 703 và 1046.

# Giải thích

Bài 016 tự cài heap; từ đây dùng `heapq`. Cần lớn nhất **một lần** thì duyệt O(n) là xong. Cần theo thứ tự đầy đủ thì sắp xếp. Heap dành cho trường hợp ở giữa: lấy ra, thêm vào, lại lấy ra.

## 1. Chọn công cụ

| Cần | Dùng |
|---|---|
| lớn nhất một lần | `max`, O(n) |
| toàn bộ thứ tự | sắp xếp, O(n log n) |
| lấy và thêm xen kẽ | heap, O(log n) mỗi lần |
| `k` phần tử lớn nhất | min-heap cỡ `k`, O(n log k) |

## 2. Vì sao k lớn nhất lại dùng min-heap

Giữ một nhóm `k` người giỏi nhất. Có người mới: chỉ cần so với người **yếu nhất** trong nhóm. Yếu nhất phải lấy ra nhanh, nên nhóm là min-heap. Gốc của nó chính là phần tử lớn thứ `k`.

## 3. Max-heap bằng số âm

`heapq` lấy nhỏ nhất. Đẩy `-x` vào thì nhỏ nhất của các số âm là lớn nhất của số gốc. Lấy ra nhớ đổi dấu lại.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 703. Kth Largest Element in a Stream

Đề (tóm tắt): các số đến dần; sau mỗi số, trả về phần tử lớn thứ `k` tính tới lúc đó (đếm cả số trùng). Đề gốc: https://leetcode.com/problems/kth-largest-element-in-a-stream/

- Sắp lại mỗi lần: O(n log n) cho mỗi số mới.
- Min-heap cỡ `k`: O(log k) cho mỗi số, bộ nhớ O(k) dù có bao nhiêu số đi qua.

File `kth_largest.py`:

```python
import heapq


class KthLargest:
    def __init__(self, k, numbers):
        self._k = k
        self._top = []
        for number in numbers:
            self.add(number)

    def add(self, number):
        heapq.heappush(self._top, number)
        if len(self._top) > self._k:
            heapq.heappop(self._top)
        return self._top[0]


if __name__ == "__main__":
    third = KthLargest(3, [4, 5, 8, 2])
    print([third.add(number) for number in [3, 5, 10, 9, 4]])
```

Kết quả:

```text
[4, 5, 5, 8, 8]
```

Theo dõi: sau `[4, 5, 8, 2]`, heap giữ 4, 5, 8. Thêm 3: bốn phần tử, bỏ 3, gốc là 4. Thêm 5: bỏ 4, còn 5, 5, 8, gốc là 5.

- Thêm rồi mới bỏ: không cần `if` so với gốc, và lúc heap chưa đủ `k` cũng chạy đúng.
- Constructor gọi lại `add`, không viết lại quy tắc.

## Cùng làm (We Do): 1046. Last Stone Weight

Đề (tóm tắt): mỗi lượt lấy hai viên đá nặng nhất đập vào nhau; bằng nhau thì cả hai vỡ, khác nhau thì còn lại phần chênh. Trả về trọng lượng viên cuối, hết thì 0. Đề gốc: https://leetcode.com/problems/last-stone-weight/

Điền các chỗ trống. Gợi ý: mọi số trong heap là số âm; phần chênh đẩy vào cũng phải âm.

```python
def last_stone(stones):
    heap = [____ for stone in stones]
    ____
    while len(heap) > 1:
        heaviest = -heapq.heappop(heap)
        second = ____
        if heaviest > second:
            heapq.heappush(heap, ____)
    return ____ if heap else 0
```

Đáp án (`we_do_stones.py`):

```python
import heapq


def last_stone(stones):
    heap = [-stone for stone in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        heaviest = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if heaviest > second:
            heapq.heappush(heap, -(heaviest - second))
    return -heap[0] if heap else 0


if __name__ == "__main__":
    print(last_stone([2, 7, 4, 1, 8, 1]), last_stone([3, 3]))
```

Kết quả:

```text
1 0
```

Mỗi lượt mất ít nhất một viên nên tối đa `n` lượt, tổng O(n log n). Sắp một lần rồi thôi là không đủ, vì phần chênh mới sinh ra phải chen vào đúng chỗ.

## Tự làm (You Do)

1. **`you_do_1_k_closest.py`** — `k` số gần `target` nhất, xếp tăng dần. Dùng `heapq.nsmallest` với `key`. Với `[1, 9, 4, 6]`, `target = 5`, `k = 2`. Kết quả: `[4, 6]`.
2. **`you_do_2_ropes.py`** — nối các sợi dây thành một; mỗi lần nối tốn bằng tổng độ dài hai sợi. Chi phí nhỏ nhất? Gợi ý: luôn nối hai sợi ngắn nhất. Với `[4, 3, 2, 6]`. Kết quả: `29`.
3. **`you_do_3_merge_streams.py`** — trộn nhiều dãy đã sắp bằng một heap giữ phần tử đầu của mỗi dãy. Với `[1, 5]`, `[2, 6]`, `[3]`. Kết quả: `[1, 2, 3, 5, 6]`.

# Khác ở Java và Node.js

**Java**: `new PriorityQueue<>(Comparator.reverseOrder())` cho max-heap, không cần số âm. Tránh bộ so sánh `(a, b) -> b - a`: hiệu có thể tràn `int`. Dùng `Integer.compare(b, a)`.

**Node.js**: không có heap sẵn trong thư viện chuẩn. Với `n` nhỏ có thể sắp lại mảng mỗi lượt; `n` lớn thì tự cài như bài 016.

# Lỗi hay gặp

## 1. Dùng max-heap cỡ k

Đoạn này bỏ nhầm phần tử giỏi (`wrong_max_heap.py`):

```python
import heapq

k = 2
heap = []
for number in [5, 9, 7]:
    heapq.heappush(heap, -number)
    if len(heap) > k:
        heapq.heappop(heap)
print(sorted(-x for x in heap))
```

Kết quả:

```text
[5, 7]
```

Vì sao: max-heap lấy ra số **lớn nhất** (9) để bỏ. Hai số lớn nhất phải là 7 và 9. Cách sửa: `k` lớn nhất dùng min-heap, `k` nhỏ nhất dùng max-heap.

## 2. Quên đổi dấu

Trả về `heap[0]` thay vì `-heap[0]` cho ra số âm. Cách sửa: đổi dấu ngay ở dòng lấy ra, để phần còn lại của code chỉ thấy số thật.

## 3. Quên `heapify`

Đoạn này lấy sai phần tử nhỏ nhất (`wrong_no_heapify.py`):

```python
import heapq

items = [5, 1, 4]
print(heapq.heappop(items))
```

Kết quả:

```text
5
```

Vì sao: `heappop` tin rằng list đã là heap nên trả về ô 0. Không có lỗi nào được báo. Cách sửa: `heapq.heapify(items)` trước.

# Tóm tắt

- Lấy và thêm xen kẽ: heap.
- `k` lớn nhất: min-heap cỡ `k`, gốc là lớn thứ `k`.
- Python: số âm cho max-heap, `heapify` trước khi dùng.

Bài tiếp theo: `026-dp-intro` — khi bài con lặp lại.
