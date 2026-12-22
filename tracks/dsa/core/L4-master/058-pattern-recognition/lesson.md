---
title: ""Nhận diện dạng bài: từ đề lạ tới pattern đúng""
track: dsa/core
level: L4
prereqs:
  - tracks/dsa/core/L4-master/055-amortized-analysis
  - tracks/dsa/core/L4-master/056-correctness-proofs
  - tracks/dsa/core/L4-master/057-dp-design-trade-offs
status: verified
scene3d: null
sources:
  - https://neetcode.io/roadmap
  - https://leetcode.com/problems/subarray-sum-equals-k/
  - https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
  - https://leetcode.com/problems/rotting-oranges/
  - https://leetcode.com/problems/k-closest-points-to-origin/
  - https://leetcode.com/problems/partition-labels/
  - https://leetcode.com/problems/coin-change/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc giới hạn của đề để biết độ phức tạp nào chấp nhận được.
2. Nêu dấu hiệu trong đề dẫn tới từng pattern, và điều kiện khiến pattern đó hỏng.
3. Kiểm tra giả thuyết bằng ví dụ nhỏ trước khi viết code.
4. Giải được các bài trộn dạng mà không được báo trước dạng nào.

# Giải thích

Từ bài 018 tới 054, tên bài học đã cho bạn biết nên dùng gì. Phỏng vấn và công việc thật thì không. Bài này luyện đúng phần còn thiếu: **chọn**.

## Bước 1: giới hạn của đề

Máy làm được cỡ 10⁷ đến 10⁸ phép tính đơn giản mỗi giây (Python gần mức dưới).

| n tối đa | Độ phức tạp vừa sức | Thường là |
|---|---|---|
| 20 | O(2ⁿ) | quay lui, tập con |
| 500 | O(n³) | DP trên khoảng |
| 5000 | O(n²) | DP hai chiều |
| 10⁵ | O(n log n) | sắp xếp, heap, tìm nhị phân |
| 10⁶ | O(n) | hai con trỏ, cửa sổ, bảng băm |

Bảng này loại được nhiều hướng trước khi bạn nghĩ tới thuật toán.

## Bước 2: dấu hiệu và điều kiện

| Đề hỏi | Thử | Chỉ đúng khi |
|---|---|---|
| đoạn con liên tiếp dài/ngắn nhất | cửa sổ trượt | thu cửa sổ làm điều kiện đổi theo một chiều |
| đếm đoạn con có tổng bằng k | tổng tiền tố + map | luôn dùng được |
| nhỏ nhất sao cho đủ... | tìm nhị phân trên đáp án | x đủ thì x + 1 cũng đủ |
| ít bước nhất | BFS | mỗi bước giá như nhau |
| k phần tử lớn/nhỏ nhất | heap cỡ k | |
| mọi cách chọn | quay lui | n nhỏ |
| tối ưu, đếm số cách | DP | bài con lặp lại |
| tối ưu, chọn từng món | tham lam | có lập luận hoán đổi |
| thứ tự phụ thuộc | topo | đồ thị có hướng |

Cột thứ ba quan trọng nhất. Người mới nhớ cột hai và quên cột ba.

## Bước 3: thử phá giả thuyết

Tự hỏi: đầu vào nào làm điều kiện hỏng? Số âm, số 0, phần tử trùng, mảng một phần tử, đồ thị có vòng. Tìm được thì đổi hướng, chưa mất dòng code nào.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): 560. Subarray Sum Equals K

Đề (tóm tắt): đếm số đoạn con liên tiếp có tổng bằng k. Mảng dài tới 20 000, số có thể âm. Đề gốc: https://leetcode.com/problems/subarray-sum-equals-k/

1. **Giới hạn**: O(n²) là 4 × 10⁸, quá chậm. Cần O(n) hoặc O(n log n).
2. **Dấu hiệu**: "đoạn con liên tiếp", nghĩ ngay tới cửa sổ trượt.
3. **Phá giả thuyết**: cửa sổ dựa vào việc thêm số thì tổng tăng, bớt số thì tổng giảm. Đề cho số âm. Điều kiện hỏng.
4. **Đổi hướng**: tổng đoạn `i..j` là `prefix[j] - prefix[i]`. Vậy tại mỗi `j`, đếm số `prefix[i]` trước đó bằng `prefix[j] - k`. Đếm giá trị đã gặp là việc của map.

```python
def subarray_sum(numbers, target):
    seen, prefix, found = {0: 1}, 0, 0
    for number in numbers:
        prefix += number
        found += seen.get(prefix - target, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return found
```

`seen = {0: 1}` là đoạn rỗng ở đầu, cần cho các đoạn bắt đầu từ chỉ số 0.

Thử cả hai cách (`misconceptions.py`):

```python
from solutions import subarray_sum


def window_sum(numbers, target):
    """Wrong when numbers may be negative: shrinking the window no longer lowers the sum."""
    start = total = found = 0
    for end, number in enumerate(numbers):
        total += number
        while total > target and start <= end:
            total -= numbers[start]
            start += 1
        found += total == target
    return found


for numbers in ([1, 2, 3], [3, -1, 1, 2]):
    print(numbers, "window:", window_sum(numbers, 3), "prefix + map:", subarray_sum(numbers, 3))
```

```
[1, 2, 3] window: 2 prefix + map: 2
[3, -1, 1, 2] window: 2 prefix + map: 3
```

Với số dương, cả hai đều đúng. Đó là lý do lỗi này hay lọt qua ví dụ trong đề.

## Cùng làm (We Do): 1011. Capacity To Ship Packages Within D Days

Đề (tóm tắt): các kiện hàng phải đi theo đúng thứ tự, mỗi ngày một chuyến. Tìm tải trọng tàu nhỏ nhất để chở hết trong D ngày. Tối đa 50 000 kiện. Đề gốc: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Trả lời trước khi xem đáp án:

```
1. Giới hạn cho phép độ phức tạp nào?              ____
2. Cụm từ nào trong đề là dấu hiệu?                ____
3. Điều kiện của pattern đó, và nó có đúng không?  ____
4. Đoạn tìm kiếm bắt đầu và kết thúc ở đâu?        low = ____, high = ____
```

Đáp án: (1) O(n log n) trở xuống. (2) "nhỏ nhất để đủ": tìm nhị phân trên đáp án. (3) Tàu tải trọng x chở kịp thì x + 1 cũng kịp, nên đúng. (4) `low = max(weights)` vì phải chở được kiện nặng nhất; `high = sum(weights)` là chở hết trong một ngày.

```python
def ship_within_days(weights, days):
    def days_needed(capacity):
        used, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                used, load = used + 1, 0
            load += weight
        return used

    low, high = max(weights), sum(weights)
    while low < high:
        middle = (low + high) // 2
        if days_needed(middle) <= days:
            high = middle
        else:
            low = middle + 1
    return low
```

## Tự làm (You Do): bốn bài trộn

Với mỗi bài, viết ra giấy bốn dòng như trên **trước** khi viết code. Tên dạng không được cho biết.

1. **994. Rotting Oranges** (https://leetcode.com/problems/rotting-oranges/): lưới cam, mỗi phút cam hỏng lây sang bốn ô kề. Sau bao nhiêu phút không còn cam tươi?
2. **973. K Closest Points to Origin** (https://leetcode.com/problems/k-closest-points-to-origin/): k điểm gần gốc tọa độ nhất.
3. **763. Partition Labels** (https://leetcode.com/problems/partition-labels/): chia chuỗi thành nhiều phần nhất sao cho mỗi chữ cái chỉ nằm trong một phần.
4. **322. Coin Change** (https://leetcode.com/problems/coin-change/): ít đồng xu nhất để đủ số tiền.

Lời giải:

```python
def oranges_rotting(grid):
    rows, columns = len(grid), len(grid[0])
    rotten = {(r, c) for r in range(rows) for c in range(columns) if grid[r][c] == 2}
    fresh = {(r, c) for r in range(rows) for c in range(columns) if grid[r][c] == 1}
    queue, minutes = deque((cell, 0) for cell in rotten), 0
    while queue:
        (r, c), minutes = queue.popleft()
        for near in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if near in fresh:
                fresh.remove(near)
                queue.append((near, minutes + 1))
    return -1 if fresh else minutes


def k_closest(points, k):
    kept = []
    for x, y in points:
        heapq.heappush(kept, (-(x * x + y * y), x, y))
        if len(kept) > k:
            heapq.heappop(kept)
    return [[x, y] for _, x, y in kept]


def partition_labels(text):
    last = {letter: index for index, letter in enumerate(text)}
    sizes, start, end = [], 0, 0
    for index, letter in enumerate(text):
        end = max(end, last[letter])
        if index == end:
            sizes.append(end - start + 1)
            start = index + 1
    return sizes


def coin_change(coins, amount):
    fewest = [0] + [amount + 1] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                fewest[total] = min(fewest[total], fewest[total - coin] + 1)
    return fewest[amount] if fewest[amount] <= amount else -1
```

| Bài | Pattern | Dấu hiệu | Hướng sai dễ chọn |
|---|---|---|---|
| 994 | BFS nhiều nguồn | mỗi phút lan một bước | DFS: không cho số phút nhỏ nhất |
| 973 | heap cỡ k | k phần tử gần nhất | sắp hết: đúng, nhưng tốn O(n log n) |
| 763 | tham lam | phải kéo tới lần xuất hiện cuối | DP: đúng nhưng thừa |
| 322 | DP | ít nhất, dùng lại được | tham lam: sai với đồng 1, 3, 4 (bài 056) |

# Khác ở Java và Node.js

**Java**: giới hạn thời gian thường rộng hơn Python cho cùng thuật toán. Cẩn thận tràn `int`: tổng tiền tố của 10⁵ số cỡ 10⁹ cần `long`.

**Node.js**: không có heap trong thư viện chuẩn. Bài 973 có thể sắp hết bằng `sort((a, b) => ...)` nếu n vừa phải. Số nguyên chính xác tới 2⁵³ − 1.

# Lỗi hay gặp

1. **Thấy "đoạn con" là dùng cửa sổ trượt**: phải kiểm tra tính một chiều. Có số âm mà đếm tổng thì không dùng được, như ví dụ mẫu.
2. **Nhảy vào code sau khi đọc tên đề**: viết bốn dòng phân tích tốn hai phút. Viết lại từ đầu tốn hai mươi phút.
3. **Tìm nhị phân trên đáp án khi điều kiện không một chiều**: nếu x đủ mà x + 1 lại không đủ thì phép loại một nửa vô nghĩa.
4. **Học thuộc lời giải**: đề đổi một chữ (được lấy lại, có số âm, có hướng) là sai. Hãy học điều kiện của pattern, không học code.
5. **Luyện 10 bài cùng dạng liền nhau**: thấy trơn tru vì đã biết trước dạng. Hãy trộn dạng khi ôn; cảm giác khó hơn, nhưng đó là lúc luyện khả năng chọn.

# Tóm tắt

- Giới hạn của đề loại hướng đi trước khi dấu hiệu gợi hướng đi.
- Mỗi pattern có một điều kiện. Kiểm tra điều kiện đó trước khi viết code.
- Cố phá giả thuyết bằng số âm, số trùng, trường hợp rỗng.
- Ôn bằng bài trộn dạng.

Bài tiếp theo: `059-course-review`, gom cả khóa vào một bảng tra và một kế hoạch ôn.
