---
title: "Cửa sổ trượt: đoạn con liên tiếp"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/019-two-pointers
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
  - https://leetcode.com/problems/longest-substring-without-repeating-characters/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra bài hỏi về **đoạn liên tiếp** dài nhất, ngắn nhất, tổng lớn nhất.
- Viết khuôn cửa sổ co giãn: mở bên phải, thu bên trái khi vi phạm.
- Giải LeetCode 121 và 3 trong O(n).
- Chứng minh vì sao hai vòng lặp lồng nhau vẫn O(n).

# Giải thích

Hai con trỏ ở bài 019 đi ngược chiều nhau. Ở đây chúng đi **cùng chiều**, và phần giữa chúng là thứ ta quan tâm: một **cửa sổ** trên mảng.

## 1. Vì sao nhanh hơn vét cạn

Có khoảng n²/2 đoạn con. Xét từng đoạn từ đầu là làm lại việc cũ: đoạn `[2..5]` và `[2..6]` chỉ khác một phần tử. Cửa sổ trượt giữ kết quả đang có, chỉ cộng phần tử vào và trừ phần tử ra.

## 2. Khuôn co giãn

```
với mỗi right:
    đưa phần tử right vào cửa sổ
    khi cửa sổ vi phạm: bỏ phần tử left, left += 1
    cập nhật đáp án
```

Mỗi phần tử vào một lần, ra tối đa một lần: tổng 2n bước, dù có `while` nằm trong `for`.

## 3. Khi nào đúng

Cần tính chất: nếu một đoạn đã vi phạm thì mọi đoạn dài hơn **chứa nó** cũng vi phạm. "Có ký tự lặp" thỏa điều này. Nhờ vậy, khi thu `left` lên, ta không bao giờ phải lùi lại.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 3. Longest Substring Without Repeating Characters

Đề (tóm tắt): độ dài đoạn liên tiếp dài nhất không có ký tự lặp. Đề gốc: https://leetcode.com/problems/longest-substring-without-repeating-characters/

- Vét cạn: mọi đoạn, mỗi đoạn kiểm bằng `set`: O(n³), hoặc O(n²) nếu mở rộng dần.
- Cửa sổ trượt với một `set` các ký tự bên trong: O(n).

File `longest_unique.py`:

```python
def longest_unique(text):
    window = set()
    left = 0
    best = 0
    for right, letter in enumerate(text):
        while letter in window:
            window.remove(text[left])
            left += 1
        window.add(letter)
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(longest_unique("abcabcbb"), longest_unique("bbbb"), longest_unique("pwwkew"), longest_unique(""))
```

Kết quả:

```text
3 1 3 0
```

Theo dõi `"pwwkew"`: tới chữ `w` thứ hai, cửa sổ `pw` phải bỏ `p` rồi bỏ `w`, còn trống, rồi thêm `w`. Sau đó mở tới `wke`, dài 3.

- `while` chứ không phải `if`: có thể phải bỏ nhiều ký tự mới hết trùng.
- Thu xong mới thêm `letter`, nên `window` lúc nào cũng không có ký tự lặp.
- Độ dài là `right - left + 1`.

## Cùng làm (We Do): 121. Best Time to Buy and Sell Stock

Đề (tóm tắt): giá mỗi ngày; mua một ngày, bán một ngày **sau đó**; lãi lớn nhất, không lãi thì 0. Đề gốc: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Điền các chỗ trống. Gợi ý: đứng ở ngày bán, bạn chỉ cần biết một điều về các ngày trước.

```python
def max_profit(prices):
    lowest = ____
    best = ____
    for price in prices:
        best = max(best, ____)
        lowest = ____
    return best
```

Đáp án (`we_do_profit.py`):

```python
def max_profit(prices):
    lowest = float("inf")
    best = 0
    for price in prices:
        best = max(best, price - lowest)
        lowest = min(lowest, price)
    return best


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]), max_profit([7, 6, 4]))
```

Kết quả:

```text
5 0
```

Cửa sổ ở đây là từ ngày mua tới ngày bán. Gặp giá thấp hơn giá mua thì dời hẳn ngày mua tới đó: mọi ngày bán sau này mua ở giá thấp hơn luôn lời hơn. `max(prices) - min(prices)` sai vì ngày đắt nhất có thể đến trước ngày rẻ nhất.

## Tự làm (You Do)

1. **`you_do_1_fixed.py`** — tổng lớn nhất của `k` phần tử liên tiếp (cửa sổ cố định). Với `[2, 1, 5, 1, 3]`, `k = 3`. Kết quả: `9`.
2. **`you_do_2_shortest.py`** — các số dương; độ dài đoạn ngắn nhất có tổng từ `target` trở lên, không có thì 0. Với `[2, 3, 1, 2, 4, 3]`, `target = 7`. Kết quả: `2`.
3. **`you_do_3_two_kinds.py`** — đoạn dài nhất có tối đa 2 loại giá trị khác nhau. Với `[1, 2, 1, 3, 3]`. Kết quả: `3`. Gợi ý: dùng dict đếm, về 0 thì xóa khóa.

# Khác ở Java và Node.js

**Java**: `Integer.MAX_VALUE` thay cho `float("inf")`; `price - Integer.MAX_VALUE` là số âm lớn, không tràn với giá không âm. Với chuỗi chỉ có ký tự ASCII, mảng `boolean[128]` nhanh hơn `HashSet`.

**Node.js**: `Infinity` có sẵn. `Set` có `delete`, không phải `remove`. Chuỗi có emoji: `text[i]` lấy nửa ký tự; đổi sang mảng bằng `[...text]` trước.

# Lỗi hay gặp

## 1. Dùng `if` thay cho `while`

Đoạn này để lọt ký tự lặp (`wrong_if.py`):

```python
def longest_unique(text):
    window = []
    best = 0
    for letter in text:
        if letter in window:
            window.pop(0)
        window.append(letter)
        best = max(best, len(window))
    return best


print(longest_unique("abba"))
```

Kết quả:

```text
3
```

Vì sao: tới chữ `b` thứ hai chỉ bỏ `a`, cửa sổ còn `bb`. Rồi thêm `a` thành `bba`. Đáp án đúng là 2. Cách sửa: bỏ tới khi hết vi phạm.

## 2. Áp dụng khi có số âm

Bài "tổng từ `target` trở lên" cần số dương (`wrong_negative.py`):

```python
from you_do_2_shortest import shortest

print(shortest([5, -10, 7], 7))
```

Kết quả:

```text
0
```

Vì sao: tổng chạy là 5, -5, 2, chưa bao giờ đạt 7 nên không lần nào được thu. Nhưng riêng số 7 đã đủ, đáp án là 1. Có số âm
thì bỏ phần tử bên trái có thể làm tổng **tăng**, trái với tính chất ở mục 3. Cách sửa: kiểm tra tính chất đó trước khi dùng khuôn.

## 3. Cập nhật đáp án sai chỗ

Tìm **dài nhất** thì cập nhật sau khi cửa sổ đã hợp lệ. Tìm **ngắn nhất** thì cập nhật **bên trong** `while`, mỗi lần trước khi thu.

# Tóm tắt

- Đoạn liên tiếp + dài nhất/ngắn nhất: nghĩ tới cửa sổ trượt.
- Mở phải, vi phạm thì thu trái bằng `while`; mỗi phần tử vào ra tối đa một lần: O(n).
- Kiểm tra trước: đoạn đã vi phạm thì đoạn chứa nó cũng vi phạm.

Bài tiếp theo: `023-linked-list` — thao tác con trỏ trên danh sách liên kết.
