---
title: "Quay lui (Hard): cắt nhánh càng sớm càng tốt"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/038-backtracking
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/n-queens/
  - https://leetcode.com/problems/n-queens-ii/
  - https://leetcode.com/problems/sudoku-solver/
  - https://leetcode.com/problems/partition-to-k-equal-sum-subsets/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đo tác dụng của cắt nhánh bằng số trạng thái đã thăm.
2. Kiểm tra một ô bàn cờ trong O(1) bằng ba tập hợp.
3. Chọn thứ tự thử để nhánh sai lộ ra sớm.
4. Bỏ các nhánh đối xứng cho cùng kết quả.

# Giải thích

Bài 038 có khuôn quay lui: chọn, đi tiếp, bỏ chọn. Khuôn đó không đổi. Bài Hard chỉ khó vì cây tìm kiếm quá lớn, nên ta cần làm nó nhỏ lại.

Ba cách làm cây nhỏ:

1. **Kiểm tra sớm**: đặt một lựa chọn sai thì dừng ngay, không chờ đặt xong hết.
2. **Chọn chỗ khó trước**: ô chỉ còn một khả năng thì điền trước. Sai lầm lộ ra gần gốc cây.
3. **Bỏ nhánh giống nhau**: hai nhánh chỉ khác tên gọi thì thử một.

## Đường chéo là một con số

Trên bàn cờ, các ô cùng đường chéo xuôi có `row - column` bằng nhau. Các ô cùng đường chéo ngược có `row + column` bằng nhau. Vậy "ô này có bị ăn không?" chỉ là ba lần tra tập hợp.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### Cắt nhánh đáng bao nhiêu?

`prune.py` xếp n quân hậu theo hai cách, và đếm số trạng thái đã thăm. Mỗi cặp số là (số lời giải, số trạng thái):

```
n = 4: check at the end (2, 341), check every queen (2, 17)
n = 6: check at the end (4, 55987), check every queen (4, 153)
```

Cùng kết quả, nhưng với n = 6, kiểm tra sớm thăm 153 trạng thái thay vì 55 987.

### 51. N-Queens

Đề (tóm tắt): đặt n quân hậu lên bàn n × n sao cho không quân nào ăn quân nào; liệt kê mọi cách. Đề gốc: https://leetcode.com/problems/n-queens/

Mỗi hàng có đúng một quân, nên đi theo từng hàng và chọn cột:

```python
def solve_n_queens(n: int) -> list[list[str]]:
    result = []
    queens: list[int] = []
    columns: set[int] = set()
    falling: set[int] = set()
    rising: set[int] = set()

    def place(row: int) -> None:
        if row == n:
            result.append(["." * column + "Q" + "." * (n - column - 1) for column in queens])
            return
        for column in range(n):
            if column in columns or row - column in falling or row + column in rising:
                continue
            queens.append(column)
            columns.add(column)
            falling.add(row - column)
            rising.add(row + column)
            place(row + 1)
            queens.pop()
            columns.remove(column)
            falling.remove(row - column)
            rising.remove(row + column)

    place(0)
    return result
```

- `queens[row]` là cột của quân ở hàng đó. Không cần giữ cả bàn cờ.
- Bốn dòng thêm và bốn dòng bỏ phải soi gương nhau. Quên một dòng bỏ thì các nhánh sau bị chặn oan.
- Kết quả được dựng thành danh sách mới ngay lúc tìm thấy.

## Cùng làm (We Do): 37. Sudoku Solver

Đề (tóm tắt): điền bảng 9 × 9 sao cho mỗi hàng, cột và khối 3 × 3 có đủ 1 tới 9. Đề gốc: https://leetcode.com/problems/sudoku-solver/

```python
def fill():
    if not empty:
        return ____
    cell = ____(empty, key=lambda candidate: len(options(candidate)))
    empty.remove(cell)
    for digit in options(cell):
        # put the digit on the board and in its row, column and box
        if fill():
            return ____
        # take the digit out again
    empty.append(cell)
    return ____
```

Gợi ý: hàm trả lời "phần còn lại có điền được không?". Nên thử ô có nhiều hay ít khả năng trước?

Đáp án:

```python
def solve_sudoku(board: list[list[str]]) -> bool:
    rows = [set() for _ in range(9)]
    columns = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty = []
    for row in range(9):
        for column in range(9):
            digit = board[row][column]
            if digit == ".":
                empty.append((row, column))
            else:
                for group in (rows[row], columns[column], boxes[row // 3 * 3 + column // 3]):
                    group.add(digit)

    def options(cell: tuple[int, int]) -> set[str]:
        row, column = cell
        return set("123456789") - rows[row] - columns[column] - boxes[row // 3 * 3 + column // 3]

    def fill() -> bool:
        if not empty:
            return True
        cell = min(empty, key=lambda candidate: len(options(candidate)))
        row, column = cell
        groups = (rows[row], columns[column], boxes[row // 3 * 3 + column // 3])
        empty.remove(cell)
        for digit in options(cell):
            board[row][column] = digit
            for group in groups:
                group.add(digit)
            if fill():
                return True
            for group in groups:
                group.remove(digit)
        board[row][column] = "."
        empty.append(cell)
        return False

    return fill()
```

Khác với N-Queens, ở đây chỉ cần **một** lời giải, nên hàm trả `True` là mọi tầng dừng lại, không gỡ số đã điền. Ô không còn khả năng nào có độ dài 0, được `min` chọn ngay và làm nhánh chết liền.

## Tự làm (You Do)

1. **52. N-Queens II** (https://leetcode.com/problems/n-queens-ii/): chỉ đếm số cách. Thay ba tập hợp bằng ba số nguyên, mỗi bit là một cột.
2. **698. Partition to K Equal Sum Subsets** (https://leetcode.com/problems/partition-to-k-equal-sum-subsets/): chia mảng số dương thành k nhóm có tổng bằng nhau. Hai nhóm đang có cùng tổng thì có cần thử
   cả hai không?

Lời giải:

```python
def count_queens(n: int) -> int:
    full = (1 << n) - 1

    def place(columns: int, falling: int, rising: int) -> int:
        if columns == full:
            return 1
        count = 0
        free = full & ~(columns | falling | rising)
        while free:
            spot = free & -free
            free ^= spot
            count += place(columns | spot, (falling | spot) << 1, (rising | spot) >> 1)
        return count

    return place(0, 0, 0)


def can_partition_k(nums: list[int], k: int) -> bool:
    target, remainder = divmod(sum(nums), k)
    if remainder or max(nums) > target:
        return False
    nums = sorted(nums, reverse=True)
    buckets = [0] * k

    def place(i: int) -> bool:
        if i == len(nums):
            return True
        tried = set()
        for bucket in range(k):
            if buckets[bucket] in tried or buckets[bucket] + nums[i] > target:
                continue
            tried.add(buckets[bucket])
            buckets[bucket] += nums[i]
            if place(i + 1):
                return True
            buckets[bucket] -= nums[i]
        return False

    return place(0)
```

Bài 1: `free & -free` lấy bit 1 thấp nhất. Hai đường chéo dịch một bit khi xuống hàng. Bài 2 dùng cả ba cách: chặn khi vượt `target`, xếp số lớn trước, và `tried` bỏ các nhóm có tổng giống nhau.

# Khác ở Java và Node.js

**Java**: ba `boolean[]` thay cho ba tập hợp thì nhanh hơn; `row - column` có thể âm nên cộng thêm `n`. Khi lưu kết quả, phải viết `new ArrayList<>(current)`.

**Node.js**: chỉ số âm của mảng không báo lỗi mà tạo ra thuộc tính tên `"-1"`. Dùng `Set`, hoặc cộng thêm `n`. Phép toán bit dùng số 32 bit có dấu, đủ cho bài 52.

# Lỗi hay gặp

```
no diagonals: 24 expected 2
saved the live list: [[], []] expected [[1, 3, 0, 2], [2, 0, 3, 1]]
```

1. **Chỉ kiểm tra cột** (`queens_without_diagonals`): kết quả là 4! = 24, tức mọi hoán vị.
2. **Lưu chính danh sách đang sửa** (`queens_saving_the_live_list`): kết quả có đúng số phần tử nhưng đều rỗng, vì các lần `pop` sau đó sửa cùng danh sách ấy. Lưu bản sao.
3. **Kiểm tra ở lá**: chương trình đúng nhưng quá chậm. Khi bị quá thời gian, hỏi trước tiên: có thể phát hiện nhánh sai sớm hơn không?

# Tóm tắt

- Khuôn quay lui giữ nguyên; tốc độ tới từ việc cắt nhánh.
- Kiểm tra ngay khi chọn, với dữ liệu tra trong O(1).
- Chọn chỗ ít khả năng nhất trước; số lớn trước.
- Bỏ nhánh đối xứng.
- Mọi thay đổi khi chọn phải được hoàn tác khi quay lui.

Bài tiếp theo: `051-advanced-graphs`, đường đi ngắn nhất khi cạnh có trọng số.
