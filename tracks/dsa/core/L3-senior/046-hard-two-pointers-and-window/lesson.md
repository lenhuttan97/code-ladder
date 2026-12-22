---
title: "Hai con trỏ và cửa sổ (Hard): bỏ đi thứ chắc chắn vô ích"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/030-two-pointers-ii
  - tracks/dsa/core/L2-mid/031-sliding-window-ii
  - tracks/dsa/core/L2-mid/032-monotonic-stack
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/trapping-rain-water/
  - https://leetcode.com/problems/sliding-window-maximum/
  - https://leetcode.com/problems/minimum-window-substring/
  - https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao con trỏ ở phía thấp hơn được phép đi trước trong bài hứng nước mưa.
2. Viết deque đơn điệu để lấy giá trị lớn nhất của mọi cửa sổ trong O(n).
3. Viết cửa sổ co giãn với bộ đếm "còn thiếu bao nhiêu".
4. Chọn đúng công cụ khi đề ghép hai kỹ thuật.

# Giải thích

Bài 030 và 031 cho mỗi bài một kỹ thuật. Bài Hard thường ghép hai kỹ thuật, nhưng vẫn dựa trên một câu hỏi: **thứ gì chắc chắn không còn
ích, để bỏ đi ngay?**

## Cột nước do bên thấp quyết định

Nước trên cột `i` cao bằng `min(cao nhất bên trái, cao nhất bên phải)` trừ chiều cao của cột. Giả sử vách trái đang thấp hơn vách phải. Dù
bên phải còn giấu cột cao tới đâu, mức nước vẫn do vách trái quyết định. Vậy cột bên trái tính được ngay.

## Deque đơn điệu

Cửa sổ trượt có phần tử vào bên phải và **hết hạn** bên trái. Stack ở bài 032 chỉ lấy ra được ở đỉnh, nên ta cần **deque** (hàng đợi hai
đầu):

- phần tử mới lớn hơn thì xóa các phần tử nhỏ ở đuôi: chúng vừa nhỏ hơn vừa hết hạn sớm hơn, không bao giờ là lớn nhất nữa;
- phần tử ở đầu mà nằm ngoài cửa sổ thì bỏ.

Đầu deque luôn là giá trị lớn nhất.

## Đếm phần còn thiếu

Để biết cửa sổ đã chứa đủ các chữ cần tìm chưa, so cả hai bảng đếm ở mỗi bước thì chậm. Giữ một số `missing`: còn thiếu bao nhiêu chữ. Cửa sổ
đủ khi `missing == 0`.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 42. Trapping Rain Water

Đề (tóm tắt): cho chiều cao các cột sát nhau, tính lượng nước giữ lại sau mưa. Đề gốc: https://leetcode.com/problems/trapping-rain-water/

- Vét cạn: với mỗi cột, tìm cột cao nhất ở hai bên. O(n²).
- Tính trước hai mảng "cao nhất bên trái, bên phải": O(n) thời gian, O(n) bộ nhớ.
- Hai con trỏ: O(n) thời gian, O(1) bộ nhớ.

```python
def trap(heights: list[int]) -> int:
    left, right = 0, len(heights) - 1
    highest_left = highest_right = water = 0
    while left < right:
        if heights[left] < heights[right]:
            highest_left = max(highest_left, heights[left])
            water += highest_left - heights[left]
            left += 1
        else:
            highest_right = max(highest_right, heights[right])
            water += highest_right - heights[right]
            right -= 1
    return water
```

Theo dõi với `[3, 0, 2, 4]`: phía trái luôn thấp hơn 4, nên `left` đi hết. `highest_left` là 3; cột 0 giữ 3, cột 2 giữ 1. Tổng là 4.

Vì sao cộng `highest_left - heights[left]` không cần kiểm tra âm: `highest_left` vừa được cập nhật bằng chính cột đó, nên hiệu nhỏ nhất là 0.

### 239. Sliding Window Maximum

Đề (tóm tắt): in ra giá trị lớn nhất của mỗi đoạn `k` phần tử liên tiếp. Đề gốc: https://leetcode.com/problems/sliding-window-maximum/

```python
def max_sliding_window(nums: list[int], k: int) -> list[int]:
    result = []
    candidates: deque[int] = deque()
    for right, value in enumerate(nums):
        while candidates and nums[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(right)
        if candidates[0] <= right - k:
            candidates.popleft()
        if right >= k - 1:
            result.append(nums[candidates[0]])
    return result
```

Với `[5, 1, 2, 3]` và `k = 2`:

| Phần tử mới | Bỏ ở đuôi | Bỏ ở đầu | Deque (giá trị) | Kết quả |
|---|---|---|---|---|
| 5 | | | 5 | |
| 1 | | | 5, 1 | 5 |
| 2 | 1 | 5 hết hạn | 2 | 2 |
| 3 | 2 | | 3 | 3 |

Mỗi chỉ số vào và ra tối đa một lần, nên O(n). Deque lưu **chỉ số**, vì giá trị không cho biết nó đã hết hạn chưa.

## Cùng làm (We Do): 76. Minimum Window Substring

Đề (tóm tắt): tìm đoạn ngắn nhất của `s` chứa đủ mọi chữ trong `t`, kể cả số lần lặp. Đề gốc:
https://leetcode.com/problems/minimum-window-substring/

`need[c]` là số chữ `c` còn cần; số âm nghĩa là đang thừa. Điền chỗ trống:

```python
for right, char in enumerate(s):
    if need[char] ____ 0:
        missing -= 1
    need[char] -= 1
    while missing == ____:
        # record the window s[left..right] when it is shorter
        need[s[left]] += 1
        if need[s[left]] ____ 0:
            missing += 1
        left += 1
```

Gợi ý: một chữ đang thừa thì khi vào hoặc ra khỏi cửa sổ có làm `missing` đổi không?

Đáp án:

```python
def min_window(s: str, t: str) -> str:
    if not t:
        return ""
    need = Counter(t)
    missing = len(t)
    best_start, best_length = 0, len(s) + 1
    left = 0
    for right, char in enumerate(s):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1
        while missing == 0:
            if right - left + 1 < best_length:
                best_start, best_length = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return s[best_start:best_start + best_length] if best_length <= len(s) else ""
```

Khi cửa sổ đã đủ, ta co từ bên trái cho tới lúc vừa thiếu. Mỗi con trỏ chỉ tiến, nên O(len(s) + len(t)).

## Tự làm (You Do)

1. `trap_with_arrays(heights)`: giải lại bài 42 bằng hai mảng tính trước. Bản này dài hơn nhưng dễ chứng minh đúng.
2. **1438. Longest Continuous Subarray With Absolute Diff ≤ Limit**
   (https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/): đoạn dài nhất có hiệu lớn nhất
   trừ nhỏ nhất không quá `limit`. Cần mấy deque?

Lời giải:

```python
def trap_with_arrays(heights: list[int]) -> int:
    size = len(heights)
    highest_left, highest_right = [0] * size, [0] * size
    for i in range(1, size):
        highest_left[i] = max(highest_left[i - 1], heights[i - 1])
        highest_right[-i - 1] = max(highest_right[-i], heights[-i])
    return sum(max(0, min(a, b) - h) for a, b, h in zip(highest_left, highest_right, heights))


def longest_within_limit(nums: list[int], limit: int) -> int:
    largest: deque[int] = deque()
    smallest: deque[int] = deque()
    left = best = 0
    for right, value in enumerate(nums):
        while largest and nums[largest[-1]] <= value:
            largest.pop()
        while smallest and nums[smallest[-1]] >= value:
            smallest.pop()
        largest.append(right)
        smallest.append(right)
        while nums[largest[0]] - nums[smallest[0]] > limit:
            left += 1
            if largest[0] < left:
                largest.popleft()
            if smallest[0] < left:
                smallest.popleft()
        best = max(best, right - left + 1)
    return best
```

Bài 2 ghép cả hai ý: cửa sổ co giãn của bài 76, và deque của bài 239 dùng hai lần, một cho lớn nhất, một cho nhỏ nhất.

# Khác ở Java và Node.js

**Java**: dùng `ArrayDeque<Integer>` với `peekFirst`, `peekLast`, `pollFirst`, `pollLast`. So hai `Integer` lấy từ `Map` bằng `==` sẽ sai khi số
vượt 127; dùng `equals` hoặc `intValue()`. Ở bài 76, `int[128]` thay cho `Map` nhanh hơn nếu đề chỉ có ký tự ASCII.

**Node.js**: không có deque. `array.shift()` phải dời các phần tử còn lại. Giữ một biến `head` chỉ vị trí đầu và tăng nó lên thay cho `shift`:

```javascript
if (candidates[head] <= right - k) head += 1;
```

# Lỗi hay gặp

```
never expires: [5, 5, 5] expected [5, 2, 3]
set instead of counts: 'a' expected 'abca'
```

1. **Không bỏ phần tử hết hạn** (`window_max_never_expires`): số 5 ở lại đầu deque mãi, dù cửa sổ đã đi qua.
2. **Dùng `set` cho bài 76** (`min_window_with_set`): `set("aa")` chỉ còn một chữ `a`, nên mất yêu cầu hai lần. Phải đếm.
3. **Bài 42 di chuyển phía cao hơn**: khi đó mức nước phụ thuộc phần chưa thấy ở phía kia, nên không tính được. Luôn đi từ phía thấp.

# Tóm tắt

- Hỏi "thứ gì chắc chắn vô ích" để tìm ra bước bỏ đi.
- Hứng nước: phía thấp hơn quyết định mức nước, nên xử lý phía đó.
- Lớn nhất trong cửa sổ: deque giảm dần, bỏ ở đuôi khi thua, bỏ ở đầu khi hết hạn.
- Cửa sổ nhỏ nhất: nới tới khi đủ, co tới khi vừa thiếu, dùng một biến đếm phần thiếu.

Bài tiếp theo: `047-hard-stack-and-binary-search`, stack tính diện tích và tìm nhị phân trên chỗ cắt.
