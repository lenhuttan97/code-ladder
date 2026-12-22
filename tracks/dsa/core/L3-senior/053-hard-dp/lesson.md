---
title: "Quy hoạch động (Hard): khoảng và khớp mẫu"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L3-senior/052-dp-2d
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/burst-balloons/
  - https://leetcode.com/problems/regular-expression-matching/
  - https://leetcode.com/problems/minimum-cost-to-cut-a-stick/
  - https://leetcode.com/problems/wildcard-matching/
  - https://leetcode.com/problems/palindrome-partitioning-ii/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra bài DP trên khoảng và chọn quyết định **cuối cùng** thay cho quyết định đầu tiên.
2. Duyệt bảng theo độ dài khoảng và giải thích vì sao phải như vậy.
3. Viết khớp mẫu có `*` bằng hai lựa chọn rõ ràng.
4. Đổi một lời giải đệ quy có nhớ thành bảng.

# Giải thích

Ở bài 052, ô (i, j) nói về phần **đầu** của dữ liệu. Có những bài phải nói về một **đoạn ở giữa**, từ `left` tới `right`.

## Hỏi ngược: cái gì diễn ra cuối cùng?

Nổ bong bóng số 3 trước thì hàng xóm của các quả khác đổi, và hai nửa còn lại dính vào nhau, không tách thành bài con được. Hỏi ngược lại: trong đoạn này, quả nào nổ **sau cùng**? Lúc đó mọi quả khác đã biến mất, nên hàng xóm
của nó chính là hai biên của đoạn. Hai nửa trái và phải trở nên độc lập.

## Duyệt theo độ dài

Đoạn dài cần các đoạn ngắn nằm bên trong. Vì vậy vòng ngoài là **độ dài**, không phải vị trí đầu.

## Khớp mẫu: mỗi dấu `*` là một ngã rẽ

`x*` nghĩa là không hoặc nhiều chữ `x`. Gặp nó có đúng hai lựa chọn: bỏ qua cả cụm, hoặc dùng nó cho một chữ rồi **ở lại** cụm đó.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): 312. Burst Balloons

Đề (tóm tắt): nổ một quả được tích của nó với hai quả đang kề bên; ngoài rìa coi như số 1. Tìm tổng lớn nhất khi nổ hết. Đề gốc: https://leetcode.com/problems/burst-balloons/

`best[left][right]`: số điểm lớn nhất khi nổ hết các quả nằm **giữa** `left` và `right`, còn hai biên thì chưa nổ.

```python
def max_coins(balloons: list[int]) -> int:
    values = [1, *balloons, 1]
    size = len(values)
    best = [[0] * size for _ in range(size)]
    for width in range(2, size):
        for left in range(size - width):
            right = left + width
            best[left][right] = max(
                best[left][last] + values[left] * values[last] * values[right] + best[last][right]
                for last in range(left + 1, right)
            )
    return best[0][-1]
```

- Thêm số 1 vào hai đầu, nên không phải xét riêng ngoài rìa.
- `last` là quả nổ sau cùng trong đoạn; lúc đó bên cạnh nó đúng là `values[left]` và `values[right]`.
- `width` bắt đầu từ 2: đoạn phải có ít nhất một quả ở giữa.

Với `[3, 1, 5]`: nổ 1 trước được 15, rồi 3 được 15, rồi 5 được 5, tổng 35. Độ phức tạp O(n³), so với n! thứ tự nếu vét cạn.

## Cùng làm (We Do): 10. Regular Expression Matching

Đề (tóm tắt): mẫu có `.` khớp một chữ bất kỳ và `*` lặp lại chữ đứng trước; phải khớp **toàn bộ** chuỗi. Đề gốc: https://leetcode.com/problems/regular-expression-matching/

`matches(i, j)`: phần chuỗi từ `i` có khớp phần mẫu từ `j` không. Điền chỗ trống:

```python
first = i < len(text) and pattern[j] in (text[i], ".")
if j + 1 < len(pattern) and pattern[j + 1] == "*":
    return matches(i, ____) or (first and matches(____, ____))
return first and matches(i + 1, j + 1)
```

Gợi ý: không dùng cụm `x*` thì mẫu nhảy mấy ký tự? Dùng cho một chữ xong, cụm đó còn dùng tiếp được không?

Đáp án:

```python
def is_match(text: str, pattern: str) -> bool:
    @cache
    def matches(i: int, j: int) -> bool:
        if j == len(pattern):
            return i == len(text)
        first = i < len(text) and pattern[j] in (text[i], ".")
        if j + 1 < len(pattern) and pattern[j + 1] == "*":
            return matches(i, j + 2) or (first and matches(i + 1, j))
        return first and matches(i + 1, j + 1)

    return matches(0, 0)
```

Khi hết mẫu, chuỗi cũng phải hết. Khi hết chuỗi, mẫu vẫn có thể khớp nhờ các cụm `x*` bỏ qua được, nên **không** được trả `False` ngay.

Viết lại thành bảng: `matches(i, j)` cần `i + 1` và `j + 1`, `j + 2`, nên duyệt cả hai chỉ số từ cuối về đầu:

```python
def is_match_table(text: str, pattern: str) -> bool:
    rows, columns = len(text) + 1, len(pattern) + 1
    table = [[False] * columns for _ in range(rows)]
    table[-1][-1] = True
    for i in range(rows - 1, -1, -1):
        for j in range(columns - 2, -1, -1):
            first = i < len(text) and pattern[j] in (text[i], ".")
            if j + 1 < len(pattern) and pattern[j + 1] == "*":
                table[i][j] = table[i][j + 2] or (first and table[i + 1][j])
            else:
                table[i][j] = first and table[i + 1][j + 1]
    return table[0][0]
```

Từng dòng ứng với bản đệ quy. Cả hai tốn O(len(text) × len(pattern)); bản bảng không lo giới hạn độ sâu đệ quy.

## Tự làm (You Do)

1. **1547. Minimum Cost to Cut a Stick** (https://leetcode.com/problems/minimum-cost-to-cut-a-stick/): mỗi lần cắt tốn bằng chiều dài đoạn đang cắt; tìm thứ tự cắt rẻ nhất. Ở đây nên hỏi nhát cắt đầu tiên hay cuối cùng?
2. **44. Wildcard Matching** (https://leetcode.com/problems/wildcard-matching/): `?` khớp một chữ, `*` khớp một chuỗi bất kỳ, kể cả rỗng. Khác bài 10 ở đâu?
3. **132. Palindrome Partitioning II** (https://leetcode.com/problems/palindrome-partitioning-ii/): cắt chuỗi thành các đoạn đối xứng với ít nhát cắt nhất. Có cần bảng 2 chiều không?

Lời giải:

```python
def min_cut_cost(length: int, cuts: list[int]) -> int:
    points = [0, *sorted(cuts), length]
    size = len(points)
    cost = [[0] * size for _ in range(size)]
    for width in range(2, size):
        for left in range(size - width):
            right = left + width
            cost[left][right] = points[right] - points[left] + min(
                cost[left][cut] + cost[cut][right] for cut in range(left + 1, right)
            )
    return cost[0][-1]


def wildcard_match(text: str, pattern: str) -> bool:
    row = [True] + [False] * len(pattern)
    for j, symbol in enumerate(pattern, 1):
        row[j] = row[j - 1] and symbol == "*"
    for char in text:
        previous, row = row, [False] * (len(pattern) + 1)
        for j, symbol in enumerate(pattern, 1):
            if symbol == "*":
                row[j] = row[j - 1] or previous[j]
            else:
                row[j] = previous[j - 1] and symbol in (char, "?")
    return row[-1]


def min_palindrome_cuts(text: str) -> int:
    cuts = [-1] + [inf] * len(text)
    for center in range(len(text)):
        for left, right in ((center, center), (center, center + 1)):
            while left >= 0 and right < len(text) and text[left] == text[right]:
                cuts[right + 1] = min(cuts[right + 1], cuts[left] + 1)
                left -= 1
                right += 1
    return max(0, cuts[-1])
```

- Bài 1: hỏi nhát **đầu tiên**, vì cắt xong thì hai đoạn đã độc lập sẵn.
- Bài 2: `*` đứng một mình, nên chỉ có hai lựa chọn là khớp rỗng (`row[j - 1]`) hoặc nuốt thêm một chữ (`previous[j]`).
- Bài 3: mở rộng từ tâm để tìm đoạn đối xứng, và chỉ cần mảng một chiều `cuts`.

# Khác ở Java và Node.js

**Java**: đệ quy có nhớ dùng `Boolean[][]` với `null` là chưa tính. Không dùng `boolean[][]`, vì `false` không phân biệt được "chưa tính" với "không khớp". Tích ba số ở bài 312 có thể cần `long` khi giá trị lớn.

**Node.js**: `Array.from` để tạo bảng như bài 052. `pattern[j + 1]` ngoài phạm vi là `undefined`, nên so với `"*"` cho `false` mà không lỗi. `Math.max()` không có đối số trả `-Infinity`.

# Lỗi hay gặp

```
smallest first: 15 expected 18
row by row: 20 expected 35
star needs one: False expected True
```

1. **Tham lam nổ quả nhỏ trước** (`burst_smallest_first`): với `[2, 3, 2]`, nổ 3 trước mới tốt nhất. Quy tắc nghe hợp lý vẫn phải thử với vét cạn trên dữ liệu nhỏ.
2. **Duyệt theo `left` tăng dần** (`coins_filled_row_by_row`): đoạn `best[last][right]` chưa được tính, còn là 0.
3. **Bắt `x*` khớp ít nhất một chữ** (`star_needs_one`): `a*b` phải khớp `b`.
4. **Nhầm `*` của hai bài**: ở bài 10, `*` gắn với chữ đứng trước; ở bài 44, nó đứng một mình.

# Tóm tắt

- DP trên khoảng: chọn quyết định khiến hai nửa độc lập, thường là quyết định cuối.
- Vòng ngoài là độ dài khoảng.
- `x*`: bỏ qua cụm, hoặc dùng một chữ rồi ở lại.
- Viết đệ quy có nhớ trước, rồi suy ra chiều duyệt cho bảng.

Bài tiếp theo: `054-hard-intervals`, trả lời nhiều câu hỏi về khoảng cùng một lúc.
