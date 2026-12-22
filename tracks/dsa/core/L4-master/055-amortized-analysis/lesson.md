---
title: ""Phân tích khấu hao: thao tác đôi khi chậm mà tổng vẫn nhanh""
track: dsa/core
level: L4
prereqs:
  - tracks/dsa/core/L3-senior/054-hard-intervals
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
  - https://docs.python.org/3/faq/design.html#how-are-lists-implemented-in-cpython
  - https://leetcode.com/problems/implement-queue-using-stacks/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích chi phí khấu hao và phân biệt nó với chi phí trung bình ngẫu nhiên.
2. Chứng minh `append` của mảng động là O(1) khấu hao bằng cách "trả trước".
3. Nêu vì sao union-find gần như O(1), và mỗi mẹo tối ưu đóng góp gì.
4. Dùng định lý thợ để đọc độ phức tạp của thuật toán chia để trị.

# Giải thích

Bài 008 nói mảng động tăng gấp đôi khi đầy. Bài 040 dùng union-find và nói nó "gần như hằng số". Cả hai câu cần một lời giải thích chặt hơn, vì trong cả hai có những thao tác riêng lẻ rất chậm.

## Khấu hao là chia đều cho cả dãy

**Chi phí khấu hao** của một thao tác là tổng chi phí tệ nhất của cả dãy, chia cho số thao tác. Nó không dựa vào may rủi. Dù dữ liệu xấu tới đâu, tổng vẫn nằm trong giới hạn đó.

Bảng băm thì khác: O(1) trung bình của nó dựa trên giả định hàm băm rải đều.

## Trả trước

Một cách chứng minh: tính phí cao hơn cho thao tác rẻ và gửi phần dư vào quỹ. Khi tới thao tác đắt, lấy quỹ ra trả. Nếu quỹ không bao giờ âm, mức phí đó là một chặn trên hợp lệ.

## Định lý thợ

Thuật toán chia để trị thường có dạng T(n) = a·T(n/b) + n^d: gọi lại `a` lần trên phần nhỏ đi `b` lần, cộng việc chia và ghép. **Định lý thợ** (master theorem) so `d` với log_b(a):

| So sánh | Việc nặng nằm ở | Kết quả |
|---|---|---|
| d > log_b(a) | tầng trên cùng | n^d |
| d = log_b(a) | chia đều mọi tầng | n^d · log n |
| d < log_b(a) | tầng dưới cùng | n^(log_b a) |

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): `append` trên mảng động

`growth.py` đếm số lần ghi phần tử, gồm cả sao chép khi mở rộng:

```python
def append_costs(count, grow):
    """Cost of each append, counted in element writes (copies included)."""
    capacity, size, costs = 1, 0, []
    for _ in range(count):
        cost = 1
        if size == capacity:
            cost += size
            capacity = grow(capacity)
        size += 1
        costs.append(cost)
    return costs


if __name__ == "__main__":
    print("first 17 costs:", append_costs(17, lambda c: c * 2))
    for count in [1_000, 10_000, 100_000]:
        doubled = sum(append_costs(count, lambda c: c * 2))
        plus_ten = sum(append_costs(count, lambda c: c + 10))
        print(f"{count:>7} appends: doubling {doubled / count:.2f} each, +10 slots {plus_ten / count:.2f} each")
```

```
first 17 costs: [1, 2, 3, 1, 5, 1, 1, 1, 9, 1, 1, 1, 1, 1, 1, 1, 17]
   1000 appends: doubling 2.02 each, +10 slots 50.60 each
  10000 appends: doubling 2.64 each, +10 slots 500.60 each
 100000 appends: doubling 2.31 each, +10 slots 5000.60 each
```

Các lần thứ 2, 3, 5, 9, 17 rất đắt. Nhưng khoảng cách giữa hai lần đắt cũng tăng gấp đôi. Cộng lại, mỗi `append` tốn chưa tới 3 lần ghi, dù dài bao nhiêu.

Mở rộng thêm 10 ô mỗi lần thì khác hẳn: chi phí trung bình tăng theo n, nên cả dãy là O(n²).

Vì sao đúng là 3? Mỗi phần tử trả 3 đồng khi được thêm:

- 1 đồng để ghi chính nó.
- 1 đồng để dành cho lần nó bị sao chép.
- 1 đồng để dành cho một phần tử cũ ở nửa đầu, vì phần tử đó đã tiêu hết tiền từ lần trước.

`potential.py` theo dõi quỹ:

```python
from growth import append_costs


def bank_balance(count):
    """Pay 3 per append. Return the lowest balance ever reached."""
    balance = lowest = 0
    for cost in append_costs(count, lambda c: c * 2):
        balance += 3 - cost
        lowest = min(lowest, balance)
    return lowest


if __name__ == "__main__":
    balance = 0
    for number, cost in enumerate(append_costs(9, lambda c: c * 2), start=1):
        balance += 3 - cost
        print(f"append {number}: cost {cost}, balance {balance}")
    print("lowest balance in 1,000,000 appends:", bank_balance(1_000_000))
```

```
append 1: cost 1, balance 2
append 2: cost 2, balance 3
append 3: cost 3, balance 3
append 4: cost 1, balance 5
append 5: cost 5, balance 3
append 6: cost 1, balance 5
append 7: cost 1, balance 7
append 8: cost 1, balance 9
append 9: cost 9, balance 3
lowest balance in 1,000,000 appends: 0
```

Quỹ xuống thấp sau mỗi lần mở rộng nhưng không bao giờ âm.

## Union-find: hai mẹo

`union_find.py` cho bật tắt riêng hai mẹo: nối cây nhỏ vào cây lớn (by size) và nén đường khi tìm (compress).

```python
class UnionFind:
    def __init__(self, size, by_size=True, compress=True):
        self.parent = list(range(size))
        self.size = [1] * size
        self.by_size, self.compress = by_size, compress
        self.steps = 0

    def find(self, item):
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
            self.steps += 1
        if self.compress:
            while self.parent[item] != root:
                self.parent[item], item = root, self.parent[item]
        return root

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.by_size and self.size[a] > self.size[b]:
            a, b = b, a
        self.parent[a] = b
        self.size[b] += self.size[a]


def chain(size):
    return [(0, item) for item in range(1, size)]


def tournament(size):
    """Merge equal groups: pairs, then fours, then eights."""
    pairs, width = [], 1
    while width < size:
        pairs += [(start, start + width) for start in range(0, size, 2 * width)]
        width *= 2
    return pairs
```

Hai cách nối: `chain` gộp từng phần tử một, `tournament` luôn gộp hai nhóm bằng nhau. Số bước trung bình cho mỗi lần `find`:

```
chain n=1024: plain 507.66, by size 1.00, compress 1.20, both 1.00
chain n=4096: plain 2047.55, by size 1.00, compress 1.20, both 1.00
tournament n=1024: plain 5.03, by size 5.03, compress 1.19, both 1.19
tournament n=4096: plain 6.01, by size 6.01, compress 1.20, both 1.20
```

- **plain** trên `chain` tạo thành một sợi dây dài, mỗi lần tìm đi nửa sợi.
- **by size** chặn chiều cao ở log₂ n: một phần tử chỉ xuống sâu thêm một bậc khi nhóm của nó lớn ít nhất gấp đôi. `tournament` là trường hợp gần chạm mức đó.
- **compress** cho mọi nút trên đường đi trỏ thẳng về gốc. Lần tìm đầu trả giá, các lần sau hưởng lợi. Đây là khấu hao.

Có cả hai mẹo, chi phí khấu hao là O(α(n)), với α là hàm Ackermann ngược. α(n) không quá 4 với mọi n gặp trong thực tế, nên thường nói "gần như hằng số".

## Kiểm tra định lý thợ bằng cách đếm

`master_theorem.py`:

```python
from math import log


def solve(a, b, d):
    """T(n) = a T(n/b) + n^d"""
    critical = log(a, b)
    if abs(critical - d) < 1e-9:
        power = "" if d == 0 else "n " if d == 1 else f"n^{d:g} "
        return power + "log n"
    return f"n^{max(critical, d):.3g}"


def count_work(n, a, b, d):
    if n < 1:
        return 0
    return n**d + a * count_work(n // b, a, b, d)


if __name__ == "__main__":
    for name, a, b, d in [("merge sort", 2, 2, 1), ("binary search", 1, 2, 0),
                          ("Karatsuba", 3, 2, 1), ("two halves, n^2 merge", 2, 2, 2)]:
        ratio = count_work(4096, a, b, d) / count_work(2048, a, b, d)
        print(f"{name}: {solve(a, b, d)}, doubling n multiplies the work by {ratio:.2f}")
```

```
merge sort: n log n, doubling n multiplies the work by 2.17
binary search: log n, doubling n multiplies the work by 1.08
Karatsuba: n^1.58, doubling n multiplies the work by 3.01
two halves, n^2 merge: n^2, doubling n multiplies the work by 4.00
```

Nhân đôi n thì `merge sort` tăng hơn 2 lần một chút (phần dôi là log n), Karatsuba tăng khoảng 3 lần, còn dạng cuối tăng 4 lần. Khớp với công thức.

## Cùng làm (We Do): bộ đếm nhị phân

Tăng bộ đếm từ 0 lên n. Mỗi lần tăng, tính số bit bị lật: từ `0111` lên `1000` lật 4 bit. Chứng minh trung bình mỗi lần tăng lật chưa tới 2 bit. Điền chỗ trống:

```
Bit cuối (hàng đơn vị) lật mỗi    1  lần tăng  → n lần
Bit kế tiếp lật mỗi              ____ lần tăng → ____ lần
Bit thứ k lật mỗi                ____ lần tăng → ____ lần
Tổng: n + ____ + ____ + ...  <  ____
```

Đáp án: 2 và n/2; 2^k và n/2^k; tổng n + n/2 + n/4 + ... < 2n. Hàm `binary_counter_flips` đếm được 1994 lần lật cho 1000 lần tăng.

## Tự làm (You Do)

1. **232. Implement Queue using Stacks** (https://leetcode.com/problems/implement-queue-using-stacks/): dựng queue từ hai stack. Lần `pop` đầu có thể chuyển n phần tử. Vì sao vẫn là O(1) khấu hao?
2. Stack đơn điệu ở bài 032 có vòng `while` nằm trong vòng `for`. Vì sao không phải O(n²)? Đếm số lần `pop` để chứng minh.
3. Dùng định lý thợ cho T(n) = 4·T(n/2) + n và T(n) = 2·T(n/4) + n.

Lời giải:

```python
class TwoStackQueue:
    """Exercise 1 (LeetCode 232): every item moves between the stacks once."""

    def __init__(self):
        self.incoming, self.outgoing, self.moves = [], [], 0

    def push(self, item):
        self.incoming.append(item)

    def pop(self):
        if not self.outgoing:
            while self.incoming:
                self.outgoing.append(self.incoming.pop())
                self.moves += 1
        return self.outgoing.pop()


def next_greater(numbers):
    """Exercise 2: also count how often an index is popped."""
    answer, waiting, pops = [-1] * len(numbers), [], 0
    for index, number in enumerate(numbers):
        while waiting and numbers[waiting[-1]] < number:
            answer[waiting.pop()] = number
            pops += 1
        waiting.append(index)
    return answer, pops


def binary_counter_flips(count):
    """Completion problem: bits flipped while counting from 0 to `count`."""
    return sum((number ^ (number + 1)).bit_count() for number in range(count))


if __name__ == "__main__":
    print("flips for 1,000 increments:", binary_counter_flips(1000))
    queue = TwoStackQueue()
    for item in range(1000):
        queue.push(item)
    print("first out:", queue.pop(), "moves:", queue.moves)
    print(next_greater([2, 1, 5, 3, 4]))
```

```
flips for 1,000 increments: 1994
first out: 0 moves: 1000
([5, 5, -1, 4, -1], 3)
```

Bài 1: mỗi phần tử được chuyển đúng một lần trong đời. Bài 2: mỗi chỉ số vào stack một lần nên ra nhiều nhất một lần, tổng số `pop` không quá n. Bài 3: n² (log₂4 = 2 > 1) và n (log₄2 = 0,5 < 1).

# Khác ở Java và Node.js

**Java**: `ArrayList` tăng khoảng 1,5 lần, không phải 2. Vẫn là O(1) khấu hao, vì hệ số nào lớn hơn 1 cũng được; chỉ hằng số thay đổi. Biết trước số phần tử thì gọi `new ArrayList<>(n)` để khỏi sao chép.

**Node.js**: V8 cũng mở rộng mảng theo tỷ lệ. Còn `array.shift()` có thể phải dời cả mảng, nên đừng dùng mảng làm queue lớn; dùng hai stack như bài 1 hoặc giữ một chỉ số đầu.

# Lỗi hay gặp

```python
def thrashing(operations):
    """Shrink as soon as the array is half empty: push and pop at the border copy every time."""
    capacity, size, copies = 1024, 1024, 0
    for step in range(operations):
        if step % 2 == 0:
            if size == capacity:
                copies += size
                capacity *= 2
            size += 1
        else:
            size -= 1
            if size <= capacity // 2:
                copies += size
                capacity //= 2
    return copies / operations


def one_slow_request(count):
    """Amortized O(1) says nothing about a single append."""
    from growth import append_costs
    return max(append_costs(count, lambda c: c * 2))


print("copies per operation when shrinking at 1/2:", thrashing(1000))
print("slowest of 1,000,000 appends:", one_slow_request(1_000_000))
```

```
copies per operation when shrinking at 1/2: 1024.0
slowest of 1,000,000 appends: 524289
```

1. **Thu nhỏ quá sớm** (`thrashing`): thu mảng ngay khi còn một nửa. Thêm rồi xóa liên tục ở đúng ranh giới thì lần nào cũng sao chép cả mảng. Sửa: chỉ thu khi còn một phần tư, để hai lần đổi cỡ luôn cách xa nhau.
2. **"O(1) khấu hao nghĩa là lần nào cũng nhanh"** (`one_slow_request`): trong một triệu lần thêm, có một lần tốn hơn 500 000 lần ghi. Hệ thống thời gian thực phải quan tâm tới lần đó, không chỉ tới tổng.
3. **Nhầm khấu hao với trung bình**: khấu hao là lời hứa cho mọi dãy thao tác. Trung bình của bảng băm phụ thuộc vào dữ liệu và hàm băm.
4. **Dùng định lý thợ khi các phần không đều nhau**: T(n) = T(n−1) + n không có dạng n/b. Cộng thẳng ra n².

# Tóm tắt

- Khấu hao: tổng chi phí tệ nhất của cả dãy chia cho số thao tác.
- Tăng theo tỷ lệ thì O(1) khấu hao; tăng thêm một lượng cố định thì cả dãy O(n²).
- Cách trả trước: tìm mức phí để quỹ không bao giờ âm.
- Vòng lặp lồng nhau vẫn có thể O(n) nếu mỗi phần tử chỉ vào ra một lần.
- Định lý thợ so việc ở tầng trên với số nhánh ở tầng dưới.

Bài tiếp theo: `056-correctness-proofs`, thuật toán nhanh rồi, làm sao biết nó đúng?
