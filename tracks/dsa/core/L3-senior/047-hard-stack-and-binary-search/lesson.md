---
title: "Stack và tìm nhị phân (Hard): diện tích lớn nhất, chỗ cắt đúng"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/032-monotonic-stack
  - tracks/dsa/core/L2-mid/033-binary-search-ii
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/largest-rectangle-in-histogram/
  - https://leetcode.com/problems/median-of-two-sorted-arrays/
  - https://leetcode.com/problems/maximal-rectangle/
  - https://leetcode.com/problems/split-array-largest-sum/
  - https://leetcode.com/problems/number-of-visible-people-in-a-queue/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng stack tăng dần để tìm biên trái và phải của mỗi cột trong một lượt duyệt.
2. Giải thích vì sao cần một cột cao 0 ở cuối.
3. Tìm median của hai mảng đã sắp bằng cách tìm nhị phân **chỗ cắt**.
4. Đưa một bài 2 chiều về bài 1 chiều đã biết.

# Giải thích

Bài 032 tìm phần tử nhỏ hơn gần nhất về một phía. Bài 033 tìm nhị phân trên miền đáp án. Hai bài Hard ở đây dùng đúng hai ý đó, chỉ khó ở chỗ nhận
ra chúng.

## Hình chữ nhật bị giới hạn bởi cột thấp nhất

Lấy một cột làm cột **thấp nhất** của hình chữ nhật. Hình đó kéo được sang hai bên tới khi gặp cột thấp hơn. Vậy mỗi cột cần hai thứ: vị trí nhỏ hơn
gần nhất bên trái và bên phải. Stack tăng dần cho cả hai cùng lúc:

- cột mới thấp hơn đỉnh: cột mới là **biên phải** của đỉnh;
- lấy đỉnh ra, đỉnh mới bên dưới là **biên trái**.

## Median là một chỗ cắt

Median chia dữ liệu thành nửa nhỏ và nửa lớn. Với hai mảng đã sắp, chỉ cần chọn lấy bao nhiêu phần tử từ mảng `a` cho nửa nhỏ; số lấy từ `b` suy ra
được. Chỗ cắt đúng khi phần tử cuối bên trái của mỗi mảng không lớn hơn phần tử đầu bên phải của mảng **kia**.

Nếu phần lấy từ `a` có số quá lớn thì lấy bớt; ngược lại thì lấy thêm. Có hướng đi rõ ràng, nên tìm nhị phân được.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 84. Largest Rectangle in Histogram

Đề (tóm tắt): các cột rộng 1 đứng sát nhau, tìm hình chữ nhật lớn nhất nằm gọn trong chúng. Đề gốc:
https://leetcode.com/problems/largest-rectangle-in-histogram/

Vét cạn thử mọi cặp biên, O(n²). Stack cho O(n):

```python
def largest_rectangle(heights: list[int]) -> int:
    best = 0
    waiting: list[int] = []
    for right in range(len(heights) + 1):
        height = heights[right] if right < len(heights) else 0
        while waiting and heights[waiting[-1]] >= height:
            shortest = heights[waiting.pop()]
            left = waiting[-1] if waiting else -1
            best = max(best, shortest * (right - left - 1))
        waiting.append(right)
    return best
```

Theo dõi với `[2, 1, 2]`:

| `right` | Cao | Lấy ra | Bề rộng | Diện tích |
|---|---|---|---|---|
| 0 | 2 | | | |
| 1 | 1 | cột 0, cao 2 | 1 − (−1) − 1 = 1 | 2 |
| 2 | 2 | | | |
| 3 | 0 (thêm vào) | cột 2, cao 2 | 3 − 1 − 1 = 1 | 2 |
| 3 | 0 | cột 1, cao 1 | 3 − (−1) − 1 = 3 | 3 |

- Bề rộng là `right - left - 1`, với `left` là đỉnh **sau khi** lấy ra. Cột 1 kéo ngược về tận đầu mảng, vì cột 0 cao hơn đã bị lấy ra trước đó.
- Lượt cuối có `height = 0`, thấp hơn mọi cột, để đẩy hết stack ra.

### 4. Median of Two Sorted Arrays

Đề (tóm tắt): tìm median của hai mảng đã sắp, trong O(log(m + n)). Đề gốc: https://leetcode.com/problems/median-of-two-sorted-arrays/

```python
def find_median(a: list[int], b: list[int]) -> float:
    if len(a) > len(b):
        a, b = b, a
    total = len(a) + len(b)
    if total == 0:
        raise ValueError("both arrays are empty")
    half = (total + 1) // 2
    low, high = 0, len(a)
    while True:
        from_a = (low + high) // 2
        from_b = half - from_a
        a_left = a[from_a - 1] if from_a > 0 else -inf
        a_right = a[from_a] if from_a < len(a) else inf
        b_left = b[from_b - 1] if from_b > 0 else -inf
        b_right = b[from_b] if from_b < len(b) else inf
        if a_left > b_right:
            high = from_a - 1
        elif b_left > a_right:
            low = from_a + 1
        elif total % 2:
            return max(a_left, b_left)
        else:
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
```

- Luôn tìm trên mảng **ngắn hơn**. Nhờ vậy `from_b` không bao giờ âm, và chỉ tốn O(log(min(m, n))).
- Khi lấy hết hoặc không lấy gì từ một mảng, thay bằng `-inf` hoặc `inf`. Hai giá trị này luôn thỏa phép so sánh, nên không cần nhánh riêng.
- `half` làm tròn lên, nên khi tổng lẻ thì median nằm ở nửa trái.

Ví dụ `a = [1, 8]`, `b = [2, 3, 9]`: nửa trái cần 3 phần tử. Lấy 1 từ `a` và 2 từ `b`: trái là 1 và 2, 3; phải là 8 và 9. `1 <= 9` và `3 <= 8`, chỗ cắt
đúng, median là 3.

## Cùng làm (We Do): 85. Maximal Rectangle

Đề (tóm tắt): lưới gồm `0` và `1`, tìm hình chữ nhật toàn `1` lớn nhất. Đề gốc: https://leetcode.com/problems/maximal-rectangle/

Coi mỗi hàng là mặt đất. Điền chỗ trống:

```python
heights = [0] * len(matrix[0])
for row in matrix:
    heights = [____ if cell == "1" else ____ for height, cell in zip(heights, row)]
    best = max(best, ____(heights))
```

Gợi ý: ở mỗi cột, có bao nhiêu số `1` liên tiếp tính từ hàng hiện tại đi lên? Gặp `0` thì sao?

Đáp án:

```python
def maximal_rectangle(matrix: list[str]) -> int:
    if not matrix:
        return 0
    best = 0
    heights = [0] * len(matrix[0])
    for row in matrix:
        heights = [height + 1 if cell == "1" else 0 for height, cell in zip(heights, row)]
        best = max(best, largest_rectangle(heights))
    return best
```

Một bài 2 chiều thành `rows` lần bài 84: O(rows × columns).

## Tự làm (You Do)

1. **410. Split Array Largest Sum** (https://leetcode.com/problems/split-array-largest-sum/): chia mảng thành `parts` đoạn liên tiếp sao cho tổng lớn
   nhất của một đoạn là nhỏ nhất. Tìm nhị phân trên cái gì?
2. **1944. Number of Visible People in a Queue** (https://leetcode.com/problems/number-of-visible-people-in-a-queue/): mỗi người trong hàng thấy được
   bao nhiêu người bên phải, nếu người đứng giữa thấp hơn cả hai? Chiều cao khác nhau hết.

Lời giải:

```python
def min_largest_sum(nums: list[int], parts: int) -> int:
    def parts_needed(limit: int) -> int:
        count, current = 1, 0
        for value in nums:
            if current + value > limit:
                count += 1
                current = 0
            current += value
        return count

    low, high = max(nums), sum(nums)
    while low < high:
        middle = (low + high) // 2
        if parts_needed(middle) <= parts:
            high = middle
        else:
            low = middle + 1
    return low


def count_visible(heights: list[int]) -> list[int]:
    result = [0] * len(heights)
    stack: list[int] = []
    for i in range(len(heights) - 1, -1, -1):
        while stack and stack[-1] < heights[i]:
            stack.pop()
            result[i] += 1
        if stack:
            result[i] += 1
        stack.append(heights[i])
    return result
```

Bài 1 tìm nhị phân trên **đáp án** như bài 033: giới hạn càng lớn thì cần càng ít đoạn. Bài 2 đếm số người bị lấy khỏi stack, cộng thêm người cao hơn đầu
tiên chặn tầm nhìn.

# Khác ở Java và Node.js

**Java**: bài 4 dùng `Integer.MIN_VALUE` và `Integer.MAX_VALUE` thay `-inf` và `inf`. Khi tính trung bình, `(x + y) / 2` là chia nguyên và có thể tràn; viết
`((long) x + y) / 2.0`. Ở bài 84, diện tích có thể vượt `int` nếu đề cho cột rất cao.

**Node.js**: `/` luôn cho số thực, nên phải viết `Math.floor((low + high) / 2)`. Quên `Math.floor` thì chỉ số thành `1.5`, `a[1.5]` là `undefined`, và mọi phép so
sánh sau đó đều sai mà không báo lỗi.

# Lỗi hay gặp

```
no final bar: 0 expected 4
width from popped bar: 2 expected 3
median of medians: 6.0 expected 2.5
```

1. **Quên cột cao 0 ở cuối** (`rectangle_without_final_bar`): mảng tăng dần không lấy ai ra khỏi stack, nên không diện tích nào được tính.
2. **Tính bề rộng từ vị trí của cột vừa lấy ra** (`rectangle_width_from_popped`): bỏ sót phần bên trái, nơi các cột cao hơn đã bị lấy ra từ trước.
3. **Lấy trung bình hai median** (`median_of_medians`): mảng 1 phần tử và mảng 3 phần tử không thể có sức nặng như nhau.

# Tóm tắt

- Mỗi cột là cột thấp nhất của một hình chữ nhật; stack tăng dần cho cả hai biên.
- Biên trái là đỉnh stack **sau khi** lấy ra.
- Median của hai mảng là bài tìm chỗ cắt, tìm trên mảng ngắn hơn.
- Bài lưới có thể thành nhiều bài một chiều, mỗi hàng một lần.

Bài tiếp theo: `048-hard-lists-and-heaps`, nối lại con trỏ theo nhóm và giữ median của luồng dữ liệu.
