---
title: "Stack đơn điệu: danh sách đang chờ câu trả lời"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/020-stack
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/daily-temperatures/
  - https://leetcode.com/problems/car-fleet/
  - https://leetcode.com/problems/generate-parentheses/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra dạng "phần tử lớn hơn (nhỏ hơn) gần nhất" trong đề bài.
2. Viết stack đơn điệu lưu chỉ số và giải thích nó đang chờ điều gì.
3. Chứng minh thuật toán chạy O(n) bằng cách đếm số lần thêm và lấy ra.
4. Chọn đúng dấu so sánh khi có giá trị bằng nhau.

# Giải thích

Bài 020 dùng stack để ghép ngoặc: thứ mở sau cùng phải đóng trước. Ở đây stack giữ những phần tử **chưa
tìm được câu trả lời**.

## Hàng người đang chờ

Hãy tưởng tượng mỗi ngày đang chờ một ngày ấm hơn. Một ngày mới tới, nhiệt độ 25. Những ngày đang chờ có
nhiệt độ dưới 25 đều được trả lời ngay và rời hàng. Ngày nào nóng hơn thì chờ tiếp. Rồi ngày mới cũng vào
hàng chờ.

Vì những ngày lạnh hơn đã rời đi trước khi ngày mới vào, hàng chờ luôn **giảm dần từ đáy lên đỉnh**. Đó là
lý do nó có tên stack đơn điệu, và cũng là lý do ta chỉ cần nhìn đỉnh: đỉnh chưa được trả lời thì những
ngày bên dưới, vốn nóng hơn, cũng chưa.

## Vì sao là O(n)

Mỗi chỉ số vào stack đúng một lần và ra nhiều nhất một lần. Tổng số thao tác không quá `2n`, dù một bước có
thể lấy ra nhiều phần tử.

## Bốn biến thể

| Cần tìm | Stack giữ | Lấy ra khi |
|---|---|---|
| lớn hơn kế tiếp | giảm dần | đỉnh `<` phần tử mới |
| nhỏ hơn kế tiếp | tăng dần | đỉnh `>` phần tử mới |
| nhỏ hơn đứng trước | tăng dần | đỉnh `>=` phần tử mới, rồi đọc đỉnh |
| lớn hơn đứng trước | giảm dần | đỉnh `<=` phần tử mới, rồi đọc đỉnh |

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 739. Daily Temperatures

Đề (tóm tắt): với mỗi ngày, còn bao nhiêu ngày nữa mới có ngày ấm hơn, hoặc 0 nếu không có. Đề gốc:
https://leetcode.com/problems/daily-temperatures/

```python
def daily_temperatures(temperatures: list[int]) -> list[int]:
    result = [0] * len(temperatures)
    waiting: list[int] = []
    for day, temperature in enumerate(temperatures):
        while waiting and temperatures[waiting[-1]] < temperature:
            earlier = waiting.pop()
            result[earlier] = day - earlier
        waiting.append(day)
    return result
```

Theo dõi với `[30, 28, 29, 31]`:

| Ngày | Nhiệt độ | Rời hàng chờ | Hàng chờ sau bước này |
|---|---|---|---|
| 0 | 30 | | `[0]` |
| 1 | 28 | | `[0, 1]` |
| 2 | 29 | ngày 1, đáp án 1 | `[0, 2]` |
| 3 | 31 | ngày 2, đáp án 1; ngày 0, đáp án 3 | `[3]` |

Stack lưu **chỉ số**, vì đề hỏi khoảng cách. Có chỉ số thì tra ra nhiệt độ, ngược lại thì không.

### 853. Car Fleet

Đề (tóm tắt): các xe chạy cùng chiều tới đích, không vượt nhau; xe đuổi kịp thì nhập thành một đoàn. Có mấy
đoàn tới đích? Đề gốc: https://leetcode.com/problems/car-fleet/

Xe phía trước không bị ai cản, nên xét từ xe **gần đích nhất**. Với mỗi xe, tính thời gian tới đích khi
đường trống. Nếu nó tới lâu hơn đoàn ngay trước thì nó không bao giờ đuổi kịp, và thành đoàn mới. Ngược lại,
nó nhập đoàn.

```python
def car_fleet(target: int, positions: list[int], speeds: list[int]) -> int:
    fleets: list[float] = []
    for position, speed in sorted(zip(positions, speeds), reverse=True):
        arrival = (target - position) / speed
        if not fleets or arrival > fleets[-1]:
            fleets.append(arrival)
    return len(fleets)
```

Bằng nhau thì vẫn nhập đoàn, vì gặp nhau đúng ở đích được tính là một đoàn. Sắp xếp O(n log n) là phần tốn
nhất. Stack ở đây chỉ dùng tới đỉnh, nên có thể thay bằng một biến và một bộ đếm.

## Cùng làm (We Do): giá trị lớn hơn kế tiếp

Với mỗi phần tử, trả về **giá trị** lớn hơn đầu tiên bên phải, hoặc -1:

```python
def next_greater(nums):
    result = [____] * len(nums)
    waiting = []
    for i, value in enumerate(nums):
        ____ waiting and nums[waiting[-1]] ____ value:
            result[____] = value
        waiting.append(____)
    return result
```

Gợi ý: phần tử nào còn nằm lại trong `waiting` khi hết vòng lặp? Giá trị ban đầu của `result` phải đúng cho
chúng.

Đáp án:

```python
def next_greater(nums: list[int]) -> list[int]:
    result = [-1] * len(nums)
    waiting: list[int] = []
    for i, value in enumerate(nums):
        while waiting and nums[waiting[-1]] < value:
            result[waiting.pop()] = value
        waiting.append(i)
    return result
```

## Tự làm (You Do)

1. `previous_smaller(nums)`: giá trị nhỏ hơn gần nhất **bên trái**, hoặc -1. Dùng bảng bốn biến thể.
2. **22. Generate Parentheses** (https://leetcode.com/problems/generate-parentheses/): sinh mọi chuỗi `n` cặp ngoặc đúng. Bài này không dùng stack đơn
   điệu; stack chỉ giữ chuỗi đang dựng. Khi nào được thêm `(`, khi nào được thêm `)`?

Lời giải:

```python
def previous_smaller(nums: list[int]) -> list[int]:
    result = []
    stack: list[int] = []
    for value in nums:
        while stack and stack[-1] >= value:
            stack.pop()
        result.append(stack[-1] if stack else -1)
        stack.append(value)
    return result


def generate_parentheses(n: int) -> list[str]:
    result: list[str] = []
    stack: list[str] = []

    def build(opened: int, closed: int) -> None:
        if closed == n:
            result.append("".join(stack))
            return
        if opened < n:
            stack.append("(")
            build(opened + 1, closed)
            stack.pop()
        if closed < opened:
            stack.append(")")
            build(opened, closed + 1)
            stack.pop()

    build(0, 0)
    return result
```

Ở bài 2, `stack.pop()` sau mỗi lời gọi trả chuỗi về trạng thái cũ để thử nhánh khác. Bài 038 học kỹ kỹ
thuật quay lui này.

# Khác ở Java và Node.js

**Java**: dùng `ArrayDeque<Integer>` với `push`, `pop`, `peek`, không dùng lớp `Stack` cũ. Khi so hai đỉnh
kiểu `Integer`, `==` so địa chỉ và chỉ đúng với số nhỏ từ -128 tới 127; ở đây ta tra `temperatures[i]` kiểu
`int` nên an toàn. Trong bài 853, `(target - position) / speed` là phép chia nguyên: phải ép sang `double`.

**Node.js**: mảng có `push` và `pop` sẵn; đỉnh là `waiting.at(-1)`. Với stack rỗng, nó trả `undefined`, và so
sánh với `undefined` luôn là `false`, nên quên kiểm tra rỗng thường không gây lỗi mà che mất ý định.

# Lỗi hay gặp

```
stack of values: [3, 3, 0, 0] expected [1, 2, 1, 0]
if instead of while: [-1, -1, 4, -1] expected [4, 4, 4, -1]
```

1. **Lưu giá trị thay vì chỉ số** (`temperatures_by_value`): khi hai ngày cùng 30 độ, không biết đang nói
   ngày nào. `index` luôn trả về ngày đầu tiên.
2. **Dùng `if` thay cho `while`** (`next_greater_with_if`): số 4 trả lời được cho cả 1, 2, 3 nhưng chỉ một
   phần tử được lấy ra.
3. **Nhầm `<` với `<=`**: ở bài 739, ngày cùng nhiệt độ **không** phải ngày ấm hơn. Dùng `<=` sẽ trả lời quá
   sớm. Hãy thử với `[30, 30, 31]` trước khi nộp.

# Tóm tắt

- Dấu hiệu: đề hỏi phần tử lớn hơn hoặc nhỏ hơn **gần nhất** về một phía.
- Stack giữ các vị trí còn chờ câu trả lời; phần tử mới trả lời cho mọi vị trí nó thắng.
- Mỗi phần tử vào một lần, ra tối đa một lần, nên O(n).
- Lưu chỉ số; từ chỉ số suy ra được cả giá trị lẫn khoảng cách.

Bài tiếp theo: `033-binary-search-ii`, tìm nhị phân khi không có mảng nào để tìm.
