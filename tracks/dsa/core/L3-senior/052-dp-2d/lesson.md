---
title: "Quy hoạch động 2 chiều: bảng có hai chỉ số"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/041-dp-1d
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/unique-paths/
  - https://leetcode.com/problems/longest-common-subsequence/
  - https://leetcode.com/problems/edit-distance/
  - https://leetcode.com/problems/coin-change-ii/
  - https://leetcode.com/problems/target-sum/
  - https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
  - https://leetcode.com/problems/interleaving-string/
  - https://leetcode.com/problems/longest-increasing-path-in-a-matrix/
  - https://leetcode.com/problems/distinct-subsequences/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô tả một ô của bảng 2 chiều bằng một câu trọn vẹn trước khi viết code.
2. Giải bài lưới và bài hai chuỗi bằng cùng một khuôn.
3. Nén bảng 2 chiều còn một hàng, và chọn đúng chiều duyệt.
4. Phân biệt đếm **tổ hợp** với đếm **thứ tự** qua thứ tự hai vòng lặp.

# Giải thích

Bài 041 có trạng thái một chỉ số: "đáp án cho `i` phần tử đầu". Khi đề có hai thứ cùng thay đổi, một chỉ số không đủ kể hết chuyện.

## Bốn câu hỏi

1. **Ô `table[i][j]` nghĩa là gì?** Viết thành câu. Viết không được thì chưa nên code.
2. **Ô này suy ra từ những ô nào?** Xét quyết định cuối cùng.
3. **Biên là gì?** Thường là chuỗi rỗng, hàng đầu, cột đầu.
4. **Duyệt theo thứ tự nào** để các ô cần dùng đã có sẵn?

## Ba họ bài hay gặp

| Họ | Hai chỉ số | Bài trong bài học này |
|---|---|---|
| Lưới | hàng, cột | 62, 329 |
| Hai chuỗi | độ dài phần đầu của mỗi chuỗi | 1143, 72, 115, 97 |
| Lựa chọn và sức chứa | số món đã xét, tổng hiện tại | 518, 494 |

Bài 309 có chỉ số thứ hai là một **trạng thái** nhỏ: đang giữ cổ phiếu, vừa bán, hay đang nghỉ.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 62. Unique Paths

Đề (tóm tắt): từ góc trên trái tới góc dưới phải, chỉ đi phải hoặc xuống; có mấy đường? Đề gốc: https://leetcode.com/problems/unique-paths/

1. Ô (r, c): số đường tới ô đó.
2. Bước cuối tới từ trên hoặc từ trái: cộng hai ô đó.
3. Biên: hàng đầu và cột đầu đều là 1.
4. Duyệt từ trên xuống, trái sang phải.

Mỗi hàng chỉ cần hàng ngay trên, nên giữ một hàng là đủ:

```python
def unique_paths(rows: int, columns: int) -> int:
    ways = [1] * columns
    for _ in range(1, rows):
        for column in range(1, columns):
            ways[column] += ways[column - 1]
    return ways[-1]
```

Trước khi cập nhật, `ways[column]` là ô phía trên. `ways[column - 1]` đã cập nhật, nên là ô bên trái. Bộ nhớ từ O(rows × columns) xuống O(columns).

### 1143. Longest Common Subsequence

Đề (tóm tắt): độ dài dãy con chung dài nhất của hai chuỗi; dãy con giữ thứ tự nhưng không cần liền nhau. Đề gốc: https://leetcode.com/problems/longest-common-subsequence/

`table[i][j]`: đáp án cho `i` chữ đầu của `a` và `j` chữ đầu của `b`.

```python
def longest_common_subsequence(a: str, b: str) -> int:
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    return table[-1][-1]
```

- Hai chữ cuối giống nhau: dùng cả hai, cộng 1 vào ô chéo.
- Khác nhau: ít nhất một chữ không dùng được. Bỏ chữ của `a` hoặc của `b`, lấy cái tốt hơn.

Bảng cho `a = "abc"`, `b = "ac"`:

| | rỗng | a | c |
|---|---|---|---|
| rỗng | 0 | 0 | 0 |
| a | 0 | 1 | 1 |
| b | 0 | 1 | 1 |
| c | 0 | 1 | 2 |

Hàng và cột "rỗng" khiến bảng có thêm một hàng, một cột. Vì vậy chữ ứng với ô `i` là `a[i - 1]`.

### 518. Coin Change II

Đề (tóm tắt): có mấy **cách chọn** các đồng xu để đủ số tiền, mỗi loại dùng thoải mái? Đề gốc: https://leetcode.com/problems/coin-change-ii/

```python
def change(amount: int, coins: list[int]) -> int:
    ways = [1] + [0] * amount
    for coin in coins:
        for total in range(coin, amount + 1):
            ways[total] += ways[total - coin]
    return ways[amount]
```

Vòng ngoài là loại xu: xét xong xu 1 rồi mới tới xu 2. Nhờ vậy 1 + 2 và 2 + 1 chỉ được tính một lần. Đảo hai vòng thì ta đếm các **thứ tự** đưa xu, một bài khác hẳn.

## Cùng làm (We Do): 72. Edit Distance

Đề (tóm tắt): số lần thêm, xóa, thay một chữ ít nhất để biến `a` thành `b`. Đề gốc: https://leetcode.com/problems/edit-distance/

```python
if i == 0 or j == 0:
    table[i][j] = ____
elif a[i - 1] == b[j - 1]:
    table[i][j] = ____
else:
    table[i][j] = 1 + min(
        table[i - 1][j],      # ____ the last character of a
        table[i][j - 1],      # ____ the last character of b
        table[i - 1][j - 1],  # ____ the last character
    )
```

Gợi ý: biến chuỗi rỗng thành chuỗi 3 chữ tốn mấy bước? Nếu hai chữ cuối đã giống nhau thì có phải làm gì không?

Đáp án:

```python
def min_distance(a: str, b: str) -> int:
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if i == 0 or j == 0:
                table[i][j] = i + j
            elif a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1]
            else:
                table[i][j] = 1 + min(table[i - 1][j], table[i][j - 1], table[i - 1][j - 1])
    return table[-1][-1]
```

Ba nhánh lần lượt là xóa, thêm, thay. Biên `i + j` đúng vì một trong hai số bằng 0.

## Tự làm (You Do)

Với mỗi bài, viết câu mô tả ô trước. Làm hai bài đầu là đủ cho hôm nay; các bài còn lại để luyện dần.

1. **494. Target Sum** (https://leetcode.com/problems/target-sum/): đặt `+` hoặc `-` trước mỗi số để đạt `target`; có mấy cách? Tổng có thể âm, vậy dùng gì thay mảng?
2. **309. Best Time to Buy and Sell Stock with Cooldown** (https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/): bán xong phải nghỉ một ngày. Mỗi ngày bạn ở một trong ba trạng thái nào?
3. **115. Distinct Subsequences** (https://leetcode.com/problems/distinct-subsequences/): `t` xuất hiện trong `s` như dãy con theo mấy cách?
4. **97. Interleaving String** (https://leetcode.com/problems/interleaving-string/): `c` có phải là `a` và `b` trộn vào nhau, giữ thứ tự của mỗi chuỗi?
5. **329. Longest Increasing Path in a Matrix** (https://leetcode.com/problems/longest-increasing-path-in-a-matrix/): đường tăng dần dài nhất trên lưới. Duyệt theo thứ tự nào, khi có thể đi cả bốn hướng?

Lời giải bài 1 và 2:

```python
def find_target_sum_ways(nums: list[int], target: int) -> int:
    ways = {0: 1}
    for value in nums:
        updated: dict[int, int] = {}
        for total, count in ways.items():
            for reached in (total + value, total - value):
                updated[reached] = updated.get(reached, 0) + count
        ways = updated
    return ways.get(target, 0)


def max_profit_with_cooldown(prices: list[int]) -> int:
    holding, sold, resting = float("-inf"), 0, 0
    for price in prices:
        holding, sold, resting = max(holding, resting - price), holding + price, max(resting, sold)
    return max(sold, resting)
```

Lời giải bài 3, 4 và 5:

```python
def is_interleave(a: str, b: str, c: str) -> bool:
    if len(a) + len(b) != len(c):
        return False

    @cache
    def fits(i: int, j: int) -> bool:
        if i + j == len(c):
            return True
        return (i < len(a) and a[i] == c[i + j] and fits(i + 1, j)) or (
            j < len(b) and b[j] == c[i + j] and fits(i, j + 1))

    return fits(0, 0)


def longest_increasing_path(matrix: list[list[int]]) -> int:
    rows, columns = len(matrix), len(matrix[0])

    @cache
    def longest_from(row: int, column: int) -> int:
        best = 1
        for r, c in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= r < rows and 0 <= c < columns and matrix[r][c] > matrix[row][column]:
                best = max(best, 1 + longest_from(r, c))
        return best

    return max(longest_from(row, column) for row in range(rows) for column in range(columns))


def num_distinct(s: str, t: str) -> int:
    ways = [1] + [0] * len(t)
    for char in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == char:
                ways[j] += ways[j - 1]
    return ways[-1]
```

- Bài 3 nén còn một hàng và duyệt từ **phải sang trái**, để `ways[j - 1]` còn là giá trị của hàng trước.
- Bài 4: `i + j` luôn là vị trí trong `c`, nên không cần chỉ số thứ ba.
- Bài 5 dùng đệ quy có nhớ vì không có thứ tự hàng, cột nào đúng cho mọi lưới. Đường phải tăng dần nên không bao giờ quay lại ô cũ.

# Khác ở Java và Node.js

**Java**: `new int[rows][columns]` tạo các hàng riêng và đầy số 0. Không có `@cache`; dùng `Integer[][]` với `null` là chưa tính. Dùng `int` với 0 làm "chưa tính" sẽ sai khi đáp án thật bằng 0.

**Node.js**: `new Array(3).fill([])` cho ba tham chiếu tới **cùng một** mảng, giống lỗi số 1 bên dưới. Viết `Array.from({ length: rows }, () => new Array(columns).fill(0))`. Bảng `Map` cần khóa kiểu chuỗi hoặc số, vì hai mảng `[1, 2]` khác nhau là hai khóa khác nhau.

# Lỗi hay gặp

```
shared rows: [[7, 0, 0], [7, 0, 0]]
amount outside, coins inside: 3 expected 2
left to right: 1 expected 0
zero border: 0 expected 2
```

1. **Tạo bảng bằng `[[0] * 3] * 2`**: hai hàng là một danh sách, sửa hàng này thì hàng kia đổi theo. Dùng `[[0] * 3 for _ in range(2)]`.
2. **Đảo hai vòng lặp ở bài 518** (`change_counting_orders`): đếm 1 + 2 và 2 + 1 thành hai cách.
3. **Nén bảng mà duyệt sai chiều** (`distinct_left_to_right`): một chữ của `s` bị dùng hai lần trong cùng một lượt.
4. **Biên toàn số 0 ở bài 72** (`distance_with_zero_border`): biến `"abc"` thành `"c"` phải xóa 2 chữ, nhưng biên 0 nói phần đầu miễn phí.

# Tóm tắt

- Viết nghĩa của ô thành câu, rồi mới tìm công thức.
- Hai chuỗi: ô (i, j) nói về `i` chữ đầu và `j` chữ đầu, kèm hàng và cột rỗng.
- Đếm cách chọn: vòng ngoài là món đồ. Đếm thứ tự: vòng ngoài là tổng.
- Nén một hàng thì chiều duyệt quyết định đang đọc giá trị cũ hay mới.
- Không có thứ tự duyệt rõ ràng thì dùng đệ quy có nhớ.

Bài tiếp theo: `053-hard-dp`, quy hoạch động trên khoảng và khớp mẫu.
