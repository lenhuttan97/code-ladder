---
title: "Quy hoạch động 1 chiều: định nghĩa ô trước, công thức sau"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/026-dp-intro
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/house-robber/
  - https://leetcode.com/problems/house-robber-ii/
  - https://leetcode.com/problems/longest-palindromic-substring/
  - https://leetcode.com/problems/palindromic-substrings/
  - https://leetcode.com/problems/decode-ways/
  - https://leetcode.com/problems/coin-change/
  - https://leetcode.com/problems/maximum-product-subarray/
  - https://leetcode.com/problems/word-break/
  - https://leetcode.com/problems/longest-increasing-subsequence/
  - https://leetcode.com/problems/partition-equal-subset-sum/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phát biểu bằng lời ý nghĩa của ô `dp[i]` trước khi viết công thức.
2. Tìm công thức truy hồi bằng cách hỏi "bước cuối cùng là gì?".
3. Xác định giá trị khởi đầu, thứ tự tính, và ô chứa đáp án.
4. Giảm bộ nhớ từ O(n) xuống O(1) khi chỉ cần vài ô trước đó.

# Giải thích

Bài 026 đã đi từ đệ quy sang bảng với bài leo cầu thang. Các bài Medium khó ở chỗ khác: đề không nói bảng chứa gì. Quy
trình bốn bước dưới đây áp dụng cho cả mười bài trong bài học này.

1. **Ô.** Viết một câu: "`dp[i]` là ... của **i phần tử đầu**" hoặc "... **kết thúc tại i**".
2. **Bước cuối.** Giả sử đã có mọi ô trước. Lựa chọn cuối cùng để tới ô `i` là gì? Mỗi lựa chọn cho một vế trong công thức.
3. **Khởi đầu.** Ô nhỏ nhất, thường là "không có gì", bằng bao nhiêu?
4. **Đáp án ở đâu?** Ô cuối, hay giá trị lớn nhất trong cả bảng?

"i phần tử đầu" và "kết thúc tại i" dẫn tới hai câu trả lời khác nhau ở bước 4. Với "i phần tử đầu", đáp án là ô cuối. Với "kết
thúc tại i", phải lấy tốt nhất trên mọi `i`.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 198. House Robber

Đề (tóm tắt): dãy nhà, mỗi nhà một số tiền; không lấy hai nhà kề nhau. Lấy được nhiều nhất bao nhiêu? Đề gốc: https://leetcode.com/problems/house-robber/

1. Ô: `dp[i]` là số tiền nhiều nhất từ `i` nhà đầu.
2. Bước cuối: nhà thứ `i` **bỏ** (còn `dp[i-1]`) hoặc **lấy** (được `dp[i-2]` cộng tiền nhà này).
3. Khởi đầu: 0 nhà thì 0 đồng.
4. Đáp án: ô cuối.

Công thức chỉ nhìn lại hai ô, nên hai biến là đủ:

```python
def rob(money: list[int]) -> int:
    before_previous = previous = 0
    for amount in money:
        before_previous, previous = previous, max(previous, before_previous + amount)
    return previous
```

Theo dõi `[2, 7, 9, 3]`: `previous` lần lượt là 2, 7, 11, 11. Thời gian O(n), bộ nhớ O(1).

### 322. Coin Change

Đề (tóm tắt): số đồng xu **ít nhất** để có đúng `amount`, mỗi loại dùng không giới hạn; -1 nếu không thể. Đề gốc: https://leetcode.com/problems/coin-change/

1. Ô: `fewest[t]` là số xu ít nhất để có đúng `t`.
2. Bước cuối: đồng xu cuối cùng là `c` nào đó, trước nó cần `fewest[t - c]` xu. Thử mọi `c`.
3. Khởi đầu: `fewest[0] = 0`; các ô khác là "không thể".
4. Đáp án: `fewest[amount]`.

```python
def coin_change(coins: list[int], amount: int) -> int:
    unreachable = amount + 1
    fewest = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                fewest[total] = min(fewest[total], fewest[total - coin] + 1)
    return fewest[amount] if fewest[amount] != unreachable else -1
```

"Không thể" được biểu diễn bằng `amount + 1`, lớn hơn mọi đáp án thật (tối đa `amount` đồng 1). Thời gian O(amount · số loại xu).

## Cùng làm (We Do): 139. Word Break

Đề (tóm tắt): chuỗi `s` có tách được thành các từ trong từ điển không? Đề gốc: https://leetcode.com/problems/word-break/

Ô: `reachable[end]` là "`end` ký tự đầu tách được". Bước cuối: từ cuối cùng bắt đầu ở `start` nào đó.

```python
reachable = [____] + [False] * len(s)
for end in range(1, len(s) + 1):
    reachable[end] = any(
        reachable[____] and s[____:____] in vocabulary for start in range(end)
    )
return ____
```

Gợi ý: chuỗi rỗng có tách được không? Nếu đặt `False` thì có ô nào thành `True` được không?

Đáp án, có thêm giới hạn theo từ dài nhất để không thử thừa:

```python
def word_break(s: str, words: list[str]) -> bool:
    vocabulary = set(words)
    longest = max(map(len, vocabulary), default=0)
    reachable = [True] + [False] * len(s)
    for end in range(1, len(s) + 1):
        reachable[end] = any(
            reachable[start] and s[start:end] in vocabulary for start in range(max(0, end - longest), end)
        )
    return reachable[len(s)]
```

## Tự làm (You Do)

Với mỗi bài, viết ra bốn bước trước khi xem lời giải.

1. **213. House Robber II** (https://leetcode.com/problems/house-robber-ii/): các nhà xếp thành **vòng**. Nhà đầu và nhà cuối không thể cùng lấy, vậy chia thành hai bài nào?
2. **91. Decode Ways** (https://leetcode.com/problems/decode-ways/): `"1"` tới `"26"` ứng với A tới Z. Có mấy cách giải mã? Số 0 làm hỏng lựa chọn nào?
3. **152. Maximum Product Subarray** (https://leetcode.com/problems/maximum-product-subarray/): vì sao phải nhớ cả tích **nhỏ nhất** kết thúc tại `i`?
4. **300. Longest Increasing Subsequence** (https://leetcode.com/problems/longest-increasing-subsequence/): viết bản O(n²) trước, với ô "kết thúc tại i".
5. **416. Partition Equal Subset Sum** (https://leetcode.com/problems/partition-equal-subset-sum/): chia mảng thành hai phần có tổng bằng nhau. Tập các tổng tạo được thay đổi thế nào
   khi có thêm một số?

Lời giải:

```python
def rob_circle(money: list[int]) -> int:
    if len(money) == 1:
        return money[0]
    return max(rob(money[1:]), rob(money[:-1]))


def num_decodings(s: str) -> int:
    before_previous, previous = 0, 1
    for i, digit in enumerate(s):
        current = previous if digit != "0" else 0
        if i > 0 and 10 <= int(s[i - 1:i + 1]) <= 26:
            current += before_previous
        before_previous, previous = previous, current
    return previous


def max_product(nums: list[int]) -> int:
    best = highest = lowest = nums[0]
    for value in nums[1:]:
        options = (value, highest * value, lowest * value)
        highest, lowest = max(options), min(options)
        best = max(best, highest)
    return best


def length_of_lis(nums: list[int]) -> int:
    smallest_tail: list[int] = []
    for value in nums:
        i = bisect_left(smallest_tail, value)
        if i == len(smallest_tail):
            smallest_tail.append(value)
        else:
            smallest_tail[i] = value
    return len(smallest_tail)


def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    sums = {0}
    for value in nums:
        sums |= {s + value for s in sums if s + value <= total // 2}
    return total // 2 in sums
```

Bài 4 ở đây là bản O(n log n). `smallest_tail[k]` là số cuối nhỏ nhất của mọi dãy tăng dài `k + 1`; số cuối càng nhỏ thì càng dễ nối
tiếp. Danh sách này luôn tăng nên tìm nhị phân được, nhưng nó **không** phải là dãy con cần tìm; chỉ độ dài là đúng.

### Hai bài chuỗi đối xứng

**647. Palindromic Substrings** (https://leetcode.com/problems/palindromic-substrings/) và **5. Longest Palindromic Substring** (https://leetcode.com/problems/longest-palindromic-substring/) giải được bằng bảng 2 chiều, nhưng nở ra từ
tâm gọn hơn. Có `2n - 1` tâm: tại mỗi ký tự, và giữa hai ký tự.

```python
def palindromes(s: str) -> list[str]:
    """Every palindromic substring, found by growing around each centre."""
    found = []
    for centre in range(2 * len(s) - 1):
        left, right = centre // 2, (centre + 1) // 2
        while left >= 0 and right < len(s) and s[left] == s[right]:
            found.append(s[left:right + 1])
            left -= 1
            right += 1
    return found


def count_palindromes(s: str) -> int:
    return len(palindromes(s))


def longest_palindrome(s: str) -> str:
    return max(palindromes(s), key=len, default="")
```

# Khác ở Java và Node.js

**Java**: `Integer.MAX_VALUE + 1` tràn thành số âm, nên đừng dùng nó cho "không thể"; dùng `amount + 1` như trên. Đếm số cách (bài 91)
trên đầu vào lớn thì cần `long`. Gán song song `a, b = b, a + b` không có: phải dùng biến tạm.

**Node.js**: `Infinity + 1` vẫn là `Infinity`, nên dùng `Infinity` an toàn. `Math.min(...array)` với mảng rất lớn có thể vượt giới hạn
số đối số.

# Lỗi hay gặp

```
greedy coins: 3 | dp: 2
highest only: 3 | both: 24
25 houses without a table: 392835 calls
```

1. **Tham lam với bài đồng xu** (`coin_change_greedy`): lấy xu lớn nhất trước cho 6 = 4 + 1 + 1, trong khi 3 + 3 chỉ cần hai xu. Bài 042 nói
   kỹ khi nào tham lam đúng.
2. **Chỉ nhớ tích lớn nhất** (`max_product_highest_only`): số âm nhân số âm thành dương, nên tích nhỏ nhất hôm nay có thể thành lớn nhất
   ngày mai.
3. **Đệ quy không lưu kết quả** (`rob_slow`): chỉ 25 nhà mà số lời gọi đã lớn như trên, vì cùng một ô được tính lại nhiều lần.
4. **Sai ô khởi đầu.** Trong bài đếm số cách, chuỗi rỗng có **1** cách, không phải 0. Đặt 0 thì mọi ô sau đều bằng 0.

# Tóm tắt

- Viết ý nghĩa của ô thành một câu trước khi viết công thức.
- Hỏi "bước cuối cùng là gì?"; mỗi lựa chọn là một vế của công thức.
- "i phần tử đầu": đáp án ở ô cuối. "Kết thúc tại i": lấy tốt nhất trên cả bảng.
- Chỉ nhìn lại vài ô thì giữ vài biến thay cho cả bảng.
- Một ô có thể cần nhớ hai giá trị, như tích lớn nhất và nhỏ nhất.

Bài tiếp theo: `042-greedy`, khi chỉ cần một lựa chọn tốt nhất ở mỗi bước.
