---
title: "Toán và ma trận: chỉ số, biên, và nhân đôi số mũ"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/028-math-basics
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/rotate-image/
  - https://leetcode.com/problems/spiral-matrix/
  - https://leetcode.com/problems/set-matrix-zeroes/
  - https://leetcode.com/problems/powx-n/
  - https://leetcode.com/problems/multiply-strings/
  - https://leetcode.com/problems/detect-squares/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Xoay ma trận tại chỗ bằng cách ghép hai phép biến đổi đơn giản.
2. Đi xoắn ốc với bốn biên, đúng cả khi ma trận chỉ có một hàng hoặc một cột.
3. Tính lũy thừa trong O(log n) và giải thích bằng số mũ viết ở hệ nhị phân.
4. Nhân hai số lớn dạng chuỗi như phép nhân đặt tính.

# Giải thích

Bài 028 mô phỏng phép tính trên từng chữ số. Các bài ở đây không cần cấu trúc dữ liệu mới. Chúng khó vì **chỉ số**: lệch một là sai, và
trường hợp một hàng hay một cột rất dễ sót. Ba thói quen giúp tránh sai:

- Đặt tên biên có nghĩa (`top`, `bottom`, `left`, `right`) thay cho `i`, `j`, `n - 1 - i`.
- Ghép các bước đơn giản đã biết là đúng, thay vì tìm một công thức phức tạp.
- Thử tay với 1×1, 1×n, n×1 trước khi thử 3×3.

## Bình phương liên tiếp

`x¹³` không cần 12 phép nhân. Viết 13 ở hệ nhị phân là `1101`, tức `8 + 4 + 1`, nên `x¹³ = x⁸ · x⁴ · x¹`. Các lũy thừa `x¹, x², x⁴, x⁸`
có được bằng cách bình phương liên tiếp. Số bước là số chữ số nhị phân của số mũ: một tỷ chỉ cần khoảng 30 vòng.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 48. Rotate Image

Đề (tóm tắt): xoay ma trận vuông 90 độ theo chiều kim đồng hồ, không dùng ma trận thứ hai. Đề gốc: https://leetcode.com/problems/rotate-image/

Có công thức đổi chỗ bốn ô một vòng, nhưng dễ sai. Hai bước đơn giản cho cùng kết quả: **chuyển vị** (hàng thành cột), rồi **đảo từng hàng**.

```text
1 2 3      1 4 7      7 4 1
4 5 6  ->  2 5 8  ->  8 5 2
7 8 9      3 6 9      9 6 3
        chuyển vị   đảo từng hàng
```

```python
def rotate(matrix: list[list[int]]) -> None:
    """Rotate a square matrix 90 degrees clockwise in place."""
    n = len(matrix)
    for row in range(n):
        for col in range(row + 1, n):
            matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
    for line in matrix:
        line.reverse()
```

`col` bắt đầu từ `row + 1` để mỗi cặp ô chỉ đổi chỗ một lần. Thời gian O(n²), bộ nhớ thêm O(1).

### 54. Spiral Matrix

Đề (tóm tắt): đọc ma trận theo đường xoắn ốc từ ngoài vào. Đề gốc: https://leetcode.com/problems/spiral-matrix/

Giữ bốn biên. Đọc xong một cạnh thì thu biên đó vào.

```python
def spiral_order(matrix: list[list[int]]) -> list[int]:
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        result.extend(matrix[top][col] for col in range(left, right + 1))
        top += 1
        result.extend(matrix[row][right] for row in range(top, bottom + 1))
        right -= 1
        if top <= bottom:
            result.extend(matrix[bottom][col] for col in range(right, left - 1, -1))
            bottom -= 1
        if left <= right:
            result.extend(matrix[row][left] for row in range(bottom, top - 1, -1))
            left += 1
    return result
```

Hai câu `if` xử lý lúc chỉ còn một hàng hoặc một cột. Sau khi đọc hàng trên và cột phải, `top` và `right` đã đổi, nên phải kiểm tra lại
trước khi đọc ngược về.

## Cùng làm (We Do): 50. Pow(x, n)

Đề (tóm tắt): tính `x` mũ `n`, `n` có thể âm. Đề gốc: https://leetcode.com/problems/powx-n/

```python
def power(base, exponent):
    if exponent < 0:
        base, exponent = ____, ____
    result = 1.0
    while exponent:
        if ____:
            result *= base
        base *= ____
        exponent //= ____
    return result
```

Gợi ý: `exponent % 2` là chữ số nhị phân cuối cùng. Chữ số đó bằng 1 nghĩa là lũy thừa hiện tại có mặt trong tích.

Đáp án:

```python
def power(base: float, exponent: int) -> float:
    if exponent < 0:
        base, exponent = 1 / base, -exponent
    result = 1.0
    while exponent:
        if exponent % 2:
            result *= base
        base *= base
        exponent //= 2
    return result
```

## Tự làm (You Do)

1. **73. Set Matrix Zeroes** (https://leetcode.com/problems/set-matrix-zeroes/): ô nào bằng 0 thì cả hàng và cả cột của nó thành 0. Làm với bộ nhớ thêm O(1): ghi chú ở đâu nếu không
   được tạo mảng mới?
2. **43. Multiply Strings** (https://leetcode.com/problems/multiply-strings/): nhân hai số dạng chuỗi, không đổi cả chuỗi sang số. Chữ số `i` nhân chữ số `j` đóng góp vào vị trí nào?
3. **2013. Detect Squares** (https://leetcode.com/problems/detect-squares/): thêm điểm và đếm số hình vuông có cạnh song song với trục, nhận một điểm làm đỉnh. Biết điểm **chéo** thì suy
   ra hai đỉnh còn lại thế nào?

Lời giải:

```python
def set_zeroes(matrix: list[list[int]]) -> None:
    rows, cols = len(matrix), len(matrix[0])
    first_col_has_zero = any(matrix[row][0] == 0 for row in range(rows))
    for row in range(rows):
        for col in range(1, cols):
            if matrix[row][col] == 0:
                matrix[row][0] = matrix[0][col] = 0
    for row in range(rows - 1, -1, -1):
        for col in range(1, cols):
            if matrix[row][0] == 0 or matrix[0][col] == 0:
                matrix[row][col] = 0
        if first_col_has_zero:
            matrix[row][0] = 0


def multiply(a: str, b: str) -> str:
    digits = [0] * (len(a) + len(b))
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            total = digits[i + j + 1] + int(a[i]) * int(b[j])
            digits[i + j + 1] = total % 10
            digits[i + j] += total // 10
    return "".join(map(str, digits)).lstrip("0") or "0"


class DetectSquares:
    def __init__(self) -> None:
        self._points: Counter[tuple[int, int]] = Counter()

    def add(self, point: list[int]) -> None:
        self._points[tuple(point)] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        return sum(
            amount * self._points[x, other_y] * self._points[other_x, y]
            for (other_x, other_y), amount in self._points.items()
            if other_x != x and abs(other_x - x) == abs(other_y - y)
        )
```

Bài 1 dùng chính hàng đầu và cột đầu làm chỗ ghi chú. Ô `[0][0]` thuộc cả hai, nên cột đầu cần một biến riêng. Lượt ghi đi từ **dưới lên** để hàng đầu,
nơi chứa ghi chú, được sửa sau cùng.

# Khác ở Java và Node.js

**Java**: bài 50, `-n` tràn khi `n = Integer.MIN_VALUE`, vì `int` không chứa được số đối của nó. Chép sang `long` trước. Bài 43 dùng
`c - '0'` để đổi ký tự sang số.

**Node.js**: `exponent // 2` không tồn tại (đó là chú thích!); dùng `Math.floor(exponent / 2)`. `Number` chỉ chính xác tới `2⁵³ - 1`, nên bài 43 không
kiểm chứng được bằng phép nhân thường; dùng `BigInt`.

# Lỗi hay gặp

```
transpose twice: [[1, 2], [3, 4]]
zero while scanning: [[0, 0, 0], [0, 0, 0]] | correct: [[0, 0, 0], [1, 0, 1]]
spiral, one row: [1, 2, 3, 2, 1] | correct: [1, 2, 3]
```

1. **Chuyển vị hai lần** (`transpose_twice`): cho `col` chạy từ 0 thì mỗi cặp bị đổi rồi đổi lại, và ma trận y như cũ.
2. **Ghi số 0 ngay khi đang quét** (`zeroes_while_scanning`): các số 0 **mới** bị coi là số 0 gốc, và lan ra toàn ma trận. Phải ghi chú trước, sửa sau.
3. **Xoắn ốc không kiểm tra lại biên** (`spiral_without_checks`): ma trận một hàng bị đọc ngược lại lần nữa. Ví dụ 3×3 không làm lộ lỗi này.

# Tóm tắt

- Xoay 90 độ bằng chuyển vị rồi đảo từng hàng.
- Xoắn ốc: bốn biên thu dần, và kiểm tra lại biên giữa vòng.
- Lũy thừa nhanh: bình phương cơ số, chia đôi số mũ, O(log n).
- Đang quét thì đừng sửa thứ mà lượt quét còn dựa vào.
- Luôn thử với ma trận một hàng và một cột.

Bài tiếp theo: `045-bit-manipulation-ii`, cộng hai số mà không dùng dấu cộng.
