---
title: ""Thiết kế quy hoạch động: cùng công thức, ba cách viết""
track: dsa/core
level: L4
prereqs:
  - tracks/dsa/core/L3-senior/053-hard-dp
status: verified
scene3d: null
sources:
  - https://cp-algorithms.com/
  - https://docs.python.org/3/library/functools.html#functools.cache
  - https://leetcode.com/problems/longest-common-subsequence/
  - https://leetcode.com/problems/minimum-path-sum/
  - https://leetcode.com/problems/house-robber/
  - https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn top-down hay bottom-up và nêu lý do bằng số trạng thái, độ sâu, nhu cầu truy vết.
2. Nén bảng hai chiều còn một hàng, đúng thứ tự duyệt.
3. Nói rõ cái mất khi nén: không dựng lại được lời giải.
4. Thu nhỏ trạng thái bằng cách hỏi "tương lai cần biết gì về quá khứ?".

# Giải thích

Bài 052 và 053 tập trung tìm công thức truy hồi. Khi có công thức rồi, vẫn còn ba quyết định: tính theo chiều nào, giữ bao nhiêu, và trạng thái có thừa không.

## Top-down và bottom-up

- **Top-down**: đệ quy có ghi nhớ. Viết gần với công thức, chỉ tính trạng thái cần tới. Tốn stack và chi phí gọi hàm.
- **Bottom-up**: điền bảng theo thứ tự. Không lo tràn stack, dễ nén bộ nhớ. Phải tự nghĩ ra thứ tự và thường tính cả ô thừa.

Độ phức tạp trong trường hợp xấu nhất giống nhau.

## Nén bộ nhớ

Nhìn công thức: ô `(i, j)` cần những ô nào? Nếu chỉ cần hàng `i − 1` và hàng `i`, giữ một hàng là đủ. Cái khó là **thứ tự ghi đè**: ghi lên một ô trước khi mọi người cần nó đã đọc xong thì sai.

## Trạng thái là tóm tắt của quá khứ

Trạng thái tốt giữ vừa đủ thông tin để quyết định phần còn lại. Hai quá khứ khác nhau mà dẫn tới cùng lựa chọn tương lai thì nên chung một trạng thái.

# Ví dụ

## Ví dụ mẫu (I Do): dãy con chung dài nhất, ba cách

Đề (tóm tắt) **1143. Longest Common Subsequence** (https://leetcode.com/problems/longest-common-subsequence/): tìm độ dài dãy con chung dài nhất của hai chuỗi.

`lcs.py`:

```python
def lcs_top_down(a, b):
    @cache
    def best(i, j):
        if i == len(a) or j == len(b):
            return 0
        if a[i] == b[j]:
            return 1 + best(i + 1, j + 1)
        return max(best(i + 1, j), best(i, j + 1))

    return best(0, 0), best.cache_info().currsize


def lcs_table(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a, start=1):
        for j, y in enumerate(b, start=1):
            table[i][j] = table[i - 1][j - 1] + 1 if x == y else max(table[i - 1][j], table[i][j - 1])
    return table


def lcs_one_row(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        diagonal = 0
        for j, y in enumerate(b, start=1):
            above = row[j]
            row[j] = diagonal + 1 if x == y else max(above, row[j - 1])
            diagonal = above
    return row[-1]
```

So bằng số (`compare.py`):

```python
import random

from lcs import lcs_one_row, lcs_table, lcs_top_down, read_back

print("short:", lcs_top_down("database", "table"), lcs_one_row("database", "table"), read_back("database", "table"))

rng = random.Random(1)
a, b = ("".join(rng.choices("ACGT", k=300)) for _ in range(2))
length, states = lcs_top_down(a, b)
print(f"random text: {states:,} of {301 * 301:,} states visited, one row keeps 301 numbers")

length, states = lcs_top_down(a, a)
print(f"equal texts: {states:,} of {301 * 301:,} states visited")
print("same answers:", lcs_top_down(a, b)[0] == lcs_table(a, b)[-1][-1] == lcs_one_row(a, b))
```

```
short: (4, 36) 4 tabe
random text: 65,717 of 90,601 states visited, one row keeps 301 numbers
equal texts: 301 of 90,601 states visited
same answers: True
```

Đọc kết quả:

1. Hai chuỗi giống hệt nhau: top-down chỉ đi theo đường chéo, 301 trạng thái. Bottom-up luôn điền đủ 90 601 ô. Top-down lợi khi phần lớn trạng thái không tới được.
2. Hai chuỗi ngẫu nhiên: top-down thăm hơn 70% số ô. Lợi thế không còn đáng kể, trong khi mỗi lần gọi hàm và tra cache đắt hơn một phép gán vào bảng.
3. Bản một hàng giữ 301 số thay cho 90 601.

Bản một hàng cần biến `diagonal`. Khi xử lý cột `j`, ô `row[j - 1]` đã là giá trị của hàng mới, nên giá trị cũ ở góc chéo phải được cất đi trước khi bị ghi đè.

**Cái mất**: `read_back` dựng lại chuỗi `tabe` bằng cách lần ngược từ góc cuối bảng. Chỉ còn một hàng thì không lần ngược được.

`lcs.py`:

```python
def read_back(a, b):
    """Only possible because the whole table is still there."""
    table, i, j, letters = lcs_table(a, b), len(a), len(b), []
    while i and j:
        if a[i - 1] == b[j - 1]:
            letters.append(a[i - 1])
            i, j = i - 1, j - 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(letters))
```

| Tình huống | Nên chọn |
|---|---|
| Nhiều trạng thái không tới được, hoặc thứ tự điền khó nghĩ | top-down |
| Độ sâu lên tới hàng chục nghìn | bottom-up |
| Chỉ cần giá trị tối ưu, bộ nhớ chật | bottom-up nén |
| Cần chỉ ra lời giải cụ thể | giữ đủ bảng, hoặc lưu lựa chọn ở mỗi ô |

## Cùng làm (We Do): đường đi rẻ nhất trên lưới

Đề (tóm tắt) **64. Minimum Path Sum** (https://leetcode.com/problems/minimum-path-sum/): đi từ góc trên trái xuống góc dưới phải, chỉ sang phải hoặc xuống, tổng nhỏ nhất. Công thức: `best[i][j] = grid[i][j] + min(best[i-1][j], best[i][j-1])`. Nén còn một hàng:

```python
for line in grid:
    row[0] += line[0]
    for column in range(1, len(line)):
        row[column] = min(____, ____) + line[column]
```

Gợi ý: trước khi gán, `row[column]` đang giữ giá trị của hàng nào? Còn `row[column - 1]`?

Đáp án: `row[column]` là ô phía trên (hàng cũ), `row[column - 1]` là ô bên trái (hàng mới). Không cần biến tạm, vì công thức không dùng góc chéo.

`solutions.py`:

```python
def min_path_sum(grid):
    """Completion problem (LeetCode 64) with a single row."""
    row = [0] + [float("inf")] * (len(grid[0]) - 1)
    for line in grid:
        row[0] += line[0]
        for column in range(1, len(line)):
            row[column] = min(row[column], row[column - 1]) + line[column]
    return row[-1]
```

## Tự làm (You Do)

1. **198. House Robber** (https://leetcode.com/problems/house-robber/): không lấy hai nhà kề nhau. Bảng một chiều rút xuống còn mấy số?
2. **309. Best Time to Buy and Sell Stock with Cooldown** (https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/): bán xong phải nghỉ một ngày. Trạng thái `(ngày, giá đã mua)` có O(n²) ô. Tương lai có cần biết đúng giá đã mua không?

`solutions.py`:

```python
def rob(houses):
    """Exercise 1 (LeetCode 198): two numbers are the whole state."""
    skipped = taken = 0
    for money in houses:
        skipped, taken = max(skipped, taken), skipped + money
    return max(skipped, taken)


def best_time_with_cooldown(prices):
    """Exercise 2 (LeetCode 309): replace `day of last sale` by three named states."""
    holding, sold, resting = float("-inf"), 0, 0
    for price in prices:
        holding, sold, resting = max(holding, resting - price), holding + price, max(resting, sold)
    return max(sold, resting)
```

Bài 1 chỉ cần hai số. Bài 2: gộp giá mua vào tiền lãi, nên chỉ còn ba tình trạng là đang giữ, vừa bán, đang nghỉ. O(n²) trạng thái thành 3 số.

# Khác ở Java và Node.js

**Java**: không có `@cache`; dùng mảng `int[][]` điền sẵn −1 để đánh dấu "chưa tính", hoặc `Integer[][]` với `null`. `HashMap` với khóa ghép chậm hơn nhiều. Độ sâu đệ quy phụ thuộc kích thước stack của luồng (`-Xss`), và vượt quá thì gặp `StackOverflowError`.

**Node.js**: cũng dùng mảng; `Array(n).fill([])` khiến mọi hàng là **cùng một** mảng, phải viết `Array.from({ length: n }, () => Array(m).fill(0))`. Vượt độ sâu thì gặp `RangeError: Maximum call stack size exceeded`.

# Lỗi hay gặp

## 1. Top-down với độ sâu lớn

`broken_recursion.py`:

```python
from functools import cache


@cache
def ways(steps):
    if steps <= 1:
        return 1
    return ways(steps - 1) + ways(steps - 2)


ways(100_000)
```

```
Traceback (most recent call last):
  File "broken_recursion.py", line 11, in <module>
    ways(100_000)
    ~~~~^^^^^^^^^
  File "broken_recursion.py", line 8, in ways
    return ways(steps - 1) + ways(steps - 2)
           ~~~~^^^^^^^^^^^
  File "broken_recursion.py", line 8, in ways
    return ways(steps - 1) + ways(steps - 2)
           ~~~~^^^^^^^^^^^
  File "broken_recursion.py", line 8, in ways
    return ways(steps - 1) + ways(steps - 2)
           ~~~~^^^^^^^^^^^
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```

Vì sao: ghi nhớ làm giảm số lần tính, không làm giảm độ sâu. Lần gọi đầu tiên vẫn đi thẳng xuống tận đáy. Sửa: viết bottom-up. Ở đây chỉ cần hai biến.

## 2. Nén sai thứ tự

`misconceptions.py`:

```python
def knapsack_forward(weights, values, capacity):
    """Wrong for 0/1 knapsack: going up reuses the same item."""
    row = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for room in range(weight, capacity + 1):
            row[room] = max(row[room], row[room - weight] + value)
    return row[-1]


def knapsack(weights, values, capacity):
    row = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for room in range(capacity, weight - 1, -1):
            row[room] = max(row[room], row[room - weight] + value)
    return row[-1]


if __name__ == "__main__":
    print("forward:", knapsack_forward([3], [10], 9), "backward:", knapsack([3], [10], 9))
```

```
forward: 30 backward: 10
```

Một món nặng 3, giá trị 10, túi chứa 9. Đáp án đúng là 10, vì món đó chỉ có một. Duyệt xuôi đọc `row[room - weight]` **đã có** món này, nên lấy nó ba lần. Duyệt ngược thì đọc giá trị của vòng trước.

Duyệt xuôi lại đúng cho bài mỗi món được lấy không giới hạn, như bài đổi tiền.

## 3. Nén bộ nhớ ngay từ đầu

Bản một hàng khó đọc và khó gỡ lỗi. Sửa: viết bản đủ bảng, có test. Chỉ nén khi bộ nhớ là vấn đề thật, rồi so hai bản trên dữ liệu ngẫu nhiên như `test_solutions.py`.

## 4. Trạng thái thừa

Mang theo cả danh sách đã chọn trong trạng thái làm số trạng thái tăng theo hàm mũ. Hỏi lại: quyết định tiếp theo cần đúng những gì?

# Tóm tắt

- Top-down chỉ tính ô cần; bottom-up không lo stack và dễ nén.
- Nén được khi công thức chỉ nhìn lại vài hàng; thứ tự duyệt quyết định đúng sai.
- Nén xong thì không truy vết được lời giải.
- Trạng thái chỉ giữ điều tương lai cần biết.

Bài tiếp theo: `058-pattern-recognition`, gặp đề lạ thì bắt đầu từ đâu.
