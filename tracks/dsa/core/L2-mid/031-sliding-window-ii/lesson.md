---
title: "Cửa sổ trượt nâng cao: mang theo bộ đếm"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/022-sliding-window
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/longest-repeating-character-replacement/
  - https://leetcode.com/problems/permutation-in-string/
  - https://docs.python.org/3/library/collections.html#collections.Counter  # so sánh Counter coi phần tử thiếu là 0 (từ 3.10)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt cửa sổ cố định và cửa sổ co giãn, chọn đúng loại từ đề bài.
2. Viết khung "nới phải, co trái" với một bộ đếm tần suất.
3. Phát biểu điều kiện hợp lệ của cửa sổ thành một biểu thức kiểm tra được.
4. Chỉ ra khi nào cửa sổ trượt **không** dùng được.

# Giải thích

Bài 022 giữ một cửa sổ không có ký tự lặp, chỉ cần một `set`. Ở đây điều kiện phụ thuộc vào **số lần xuất
hiện**, nên cửa sổ mang theo một `Counter`.

## Hai loại cửa sổ

- **Cố định**: độ dài biết trước. Mỗi bước thêm một phần tử bên phải và bỏ đúng một phần tử bên trái.
- **Co giãn**: độ dài thay đổi. Nới phải từng bước; khi cửa sổ không hợp lệ thì co trái tới khi hợp lệ lại.

Khung của cửa sổ co giãn tìm đoạn **dài nhất**:

```python
for right, item in enumerate(items):
    # add item
    while not valid():
        # remove items[left]
        left += 1
    best = max(best, right - left + 1)
```

`left` chỉ tăng, tối đa `n` lần trong cả chương trình, nên tổng là O(n) dù có vòng `while` bên trong.

## Khi nào dùng được

Cần có tính chất: đang không hợp lệ thì **nới thêm** vẫn không hợp lệ, còn **co lại** mới có thể hợp lệ. Nhờ
vậy ta không phải quay `left` về. Tổng các số dương có tính chất này. Tổng có số âm thì không.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): 424. Longest Repeating Character Replacement

Đề (tóm tắt): được đổi tối đa `k` ký tự. Tìm đoạn dài nhất có thể biến thành toàn một chữ. Đề gốc: https://leetcode.com/problems/longest-repeating-character-replacement/

Phần khó là viết điều kiện hợp lệ. Trong một cửa sổ, nên giữ chữ xuất hiện nhiều nhất và đổi các chữ còn
lại. Số chữ phải đổi là `độ dài - tần suất lớn nhất`, và cửa sổ hợp lệ khi số đó không quá `k`.

```python
def character_replacement(s: str, k: int) -> int:
    counts: Counter[str] = Counter()
    left = 0
    best = 0
    for right, char in enumerate(s):
        counts[char] += 1
        while (right - left + 1) - max(counts.values()) > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
```

Theo dõi với `s = "aabab"`, `k = 1`:

| `right` | Cửa sổ | Phải đổi | Hợp lệ? |
|---|---|---|---|
| 0–1 | `aa` | 0 | có, dài 2 |
| 2 | `aab` | 1 | có, dài 3 |
| 3 | `aaba` | 1 | có, dài 4 |
| 4 | `aabab` | 2 | không, co trái còn `abab` (vẫn 2), rồi `bab` (1) |

Đáp án là 4. `max(counts.values())` xét tối đa 26 chữ cái, nên thời gian là O(26 · n), tức O(n).

## Cùng làm (We Do): 567. Permutation in String

Đề (tóm tắt): `text` có chứa một hoán vị của `pattern` dưới dạng đoạn liền nhau không? Đề gốc: https://leetcode.com/problems/permutation-in-string/

Hoán vị nghĩa là cùng độ dài và cùng bộ đếm, nên đây là cửa sổ **cố định**. Điền chỗ trống:

```python
need = Counter(pattern)
window = Counter(text[:size])
if window == need:
    return True
for right in range(____, len(text)):
    window[____] += 1
    window[____] -= 1
    if window == need:
        return True
return False
```

Gợi ý: khi `right` vừa vào, cửa sổ gồm `size` phần tử kết thúc ở `right`. Phần tử nào vừa rơi ra?

Đáp án:

```python
def check_inclusion(pattern: str, text: str) -> bool:
    size = len(pattern)
    if size > len(text):
        return False
    need = Counter(pattern)
    window = Counter(text[:size])
    if window == need:
        return True
    for right in range(size, len(text)):
        window[text[right]] += 1
        window[text[right - size]] -= 1
        if window == need:
            return True
    return False
```

`Counter` coi ký tự có số đếm 0 như không có mặt khi so sánh, nên không cần xóa khóa. `dict` thường thì
khác, xem mục Lỗi hay gặp.

## Tự làm (You Do)

1. `longest_with_k_distinct(s, k)`: đoạn dài nhất có tối đa `k` ký tự khác nhau. Điều kiện hợp lệ là gì?
2. `min_window_sum(nums, target)`: các số đều dương, tìm đoạn **ngắn nhất** có tổng từ `target` trở lên.
   Lần này cập nhật đáp án ở trong hay ở ngoài vòng `while`?

Lời giải:

```python
def longest_with_k_distinct(s: str, k: int) -> int:
    counts: Counter[str] = Counter()
    left = 0
    best = 0
    for right, char in enumerate(s):
        counts[char] += 1
        while len(counts) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


def min_window_sum(nums: list[int], target: int) -> int:
    """Length of the shortest run of positive numbers with sum >= target, or 0."""
    left = 0
    total = 0
    best = len(nums) + 1
    for right, value in enumerate(nums):
        total += value
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return best if best <= len(nums) else 0
```

Bài 2 ngược với khung ở trên: co trái **trong khi** còn hợp lệ, và ghi đáp án ngay trước mỗi lần co.

# Khác ở Java và Node.js

**Java**: dùng `int[26]` với `s.charAt(i) - 'A'`; so hai cửa sổ bằng `Arrays.equals(a, b)`. `a == b` chỉ so
địa chỉ nên luôn sai.

**Node.js**: không có `Counter`, và hai `Map` không so được bằng `===`. Dùng `new Array(26).fill(0)` kèm một
biến `matches` đếm số chữ đã khớp, cập nhật mỗi bước, để khỏi so cả mảng.

# Lỗi hay gặp

```
zero counts kept: 1 expected 4
negative numbers: 3 expected 1
dict == dict: False
Counter == Counter: True
```

1. **Dùng `len(counts)` mà không xóa khóa có số đếm 0.** Ký tự đã rời cửa sổ vẫn được tính là có mặt, nên
   `k_distinct_keeps_zero` cho kết quả sai. Sửa: `del counts[c]` khi về 0.
2. **Dùng cửa sổ trượt với số âm.** Với `[5, -4, 6]`, đoạn ngắn nhất có tổng từ 6 trở lên là `[6]`, nhưng
   hàm không co đủ: bỏ số 5 làm tổng giảm xuống 2, và nó dừng trước khi bỏ tiếp số âm. Bài loại này cần
   prefix sum.
3. **So hai `dict` có số 0.** `{"a": 1, "b": 0}` khác `{"a": 1}`. `Counter` thì coi là bằng, từ Python 3.10.

# Tóm tắt

- Độ dài biết trước thì dùng cửa sổ cố định; tìm dài nhất hay ngắn nhất thì dùng cửa sổ co giãn.
- Viết điều kiện hợp lệ thành biểu thức trước khi viết vòng lặp.
- Tìm dài nhất: co khi **không** hợp lệ. Tìm ngắn nhất: co khi **còn** hợp lệ.
- Hai vòng lặp nhưng vẫn O(n), vì `left` không bao giờ lùi.
- Có số âm thì điều kiện về tổng không còn dùng được cửa sổ trượt.

Bài tiếp theo: `032-monotonic-stack`, tìm phần tử lớn hơn kế tiếp cho mọi vị trí trong một lượt.
