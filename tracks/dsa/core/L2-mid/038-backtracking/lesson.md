---
title: "Quay lui: chọn, đi tiếp, bỏ chọn"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/024-trees-dfs
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/subsets/
  - https://leetcode.com/problems/combination-sum/
  - https://leetcode.com/problems/permutations/
  - https://leetcode.com/problems/subsets-ii/
  - https://leetcode.com/problems/combination-sum-ii/
  - https://leetcode.com/problems/word-search/
  - https://leetcode.com/problems/palindrome-partitioning/
  - https://leetcode.com/problems/letter-combinations-of-a-phone-number/
  - https://docs.python.org/3/library/itertools.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ cây lựa chọn của một bài sinh tổ hợp.
2. Viết khung quay lui ba bước: chọn, đi tiếp, bỏ chọn.
3. Chọn đúng biến thể: có thứ tự hay không, được dùng lại hay không, có phần tử trùng hay không.
4. Cắt nhánh sớm, và ước lượng số nghiệm để biết khi nào bài toán quá lớn.

# Giải thích

Bài 024 đi qua một cây có sẵn. Ở đây cây không có sẵn: mỗi nút là một **lựa chọn dở dang**, và ta dựng cây bằng
chính lời gọi đệ quy.

Các tập con của `[1, 2, 3]`:

```text
[]
├─ [1]
│   ├─ [1, 2]
│   │   └─ [1, 2, 3]
│   └─ [1, 3]
├─ [2]
│   └─ [2, 3]
└─ [3]
```

## Khung ba bước

```python
def explore(state):
    if done(state):
        result.append(path[:])      # copy
        return
    for choice in choices(state):
        path.append(choice)         # choose
        explore(next_state)         # go on
        path.pop()                  # undo
```

Cả chương trình dùng chung **một** danh sách `path`. Bước bỏ chọn trả nó về đúng trạng thái trước khi chọn, để
nhánh kế tiếp bắt đầu sạch.

## Bốn câu hỏi chọn biến thể

| Câu hỏi | Nếu có | Nếu không |
|---|---|---|
| Thứ tự có quan trọng? | thử mọi phần tử chưa dùng (`used`) | chỉ thử từ `start` trở đi |
| Được dùng lại một phần tử? | gọi tiếp với `i` | gọi tiếp với `i + 1` |
| Đầu vào có phần tử trùng? | sắp xếp, bỏ trùng trong **cùng một tầng** | không cần |
| Biết sớm là nhánh hỏng? | dừng ngay | đi tới hết |

## Cái giá

Có `2ⁿ` tập con và `n!` hoán vị. Với `n = 20` là hơn một triệu tập con, còn 13 phần tử đã có hơn 6 tỷ hoán vị.
Đề cho `n` rất nhỏ (khoảng 10 tới 20) là dấu hiệu của quay lui.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 78. Subsets

Đề (tóm tắt): liệt kê mọi tập con của mảng không trùng. Đề gốc: https://leetcode.com/problems/subsets/

```python
def subsets(nums: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    path: list[int] = []

    def explore(start: int) -> None:
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            explore(i + 1)
            path.pop()

    explore(0)
    return result
```

Mỗi nút của cây là một tập con, nên ghi kết quả ngay khi vào hàm. `start` chỉ cho phép chọn phần tử đứng sau, nên
`[2, 1]` không xuất hiện khi đã có `[1, 2]`. Thời gian O(n · 2ⁿ), vì mỗi tập con phải được chép ra.

### 39. Combination Sum

Đề (tóm tắt): chọn các số có tổng bằng `target`, mỗi số được dùng nhiều lần. Đề gốc: https://leetcode.com/problems/combination-sum/

```python
def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    result: list[list[int]] = []
    path: list[int] = []

    def explore(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            explore(i, remaining - candidates[i])
            path.pop()

    explore(0, target)
    return result
```

- Gọi tiếp với `i`, không phải `i + 1`, vì được dùng lại.
- Mảng đã sắp nên gặp số lớn hơn phần còn thiếu là `break`: mọi số sau đó cũng quá lớn. Đây là **cắt nhánh**.

## Cùng làm (We Do): 46. Permutations

Đề (tóm tắt): liệt kê mọi hoán vị của mảng không trùng. Đề gốc: https://leetcode.com/problems/permutations/

Giờ thứ tự quan trọng, nên không có `start`; phải nhớ phần tử nào đã dùng:

```python
def explore():
    if ____:
        result.append(____)
        return
    for i, value in enumerate(nums):
        if used[i]:
            continue
        used[i] = True
        path.append(value)
        explore()
        ____
        ____
```

Gợi ý: có hai thứ bị thay đổi trước khi đi tiếp. Cả hai phải được trả lại.

Đáp án:

```python
def permutations(nums: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    path: list[int] = []
    used = [False] * len(nums)

    def explore() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i, value in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(value)
            explore()
            path.pop()
            used[i] = False

    explore()
    return result
```

## Tự làm (You Do)

Trả lời bốn câu hỏi ở trên trước khi viết code.

1. **90. Subsets II** (https://leetcode.com/problems/subsets-ii/): như 78 nhưng mảng có phần tử trùng, kết quả không được trùng.
2. **40. Combination Sum II** (https://leetcode.com/problems/combination-sum-ii/): như 39 nhưng mỗi phần tử dùng tối đa một lần, và có phần tử trùng.
3. **131. Palindrome Partitioning** (https://leetcode.com/problems/palindrome-partitioning/): cắt chuỗi thành các đoạn đối xứng. Lựa chọn ở mỗi bước là gì?
4. **17. Letter Combinations of a Phone Number** (https://leetcode.com/problems/letter-combinations-of-a-phone-number/): các chuỗi chữ ứng với dãy phím số.
5. **79. Word Search** (https://leetcode.com/problems/word-search/): tìm một từ trên lưới chữ, không đi lại ô cũ. "Bỏ chọn" ở đây là gì?

Lời giải bài 2, 3, 5 (bài 1 và 4 nằm trong `solutions.py`):

```python
def combination_sum_once(candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    result: list[list[int]] = []
    path: list[int] = []

    def explore(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            path.append(candidates[i])
            explore(i + 1, remaining - candidates[i])
            path.pop()

    explore(0, target)
    return result


def palindrome_partitions(s: str) -> list[list[str]]:
    result: list[list[str]] = []
    path: list[str] = []

    def explore(start: int) -> None:
        if start == len(s):
            result.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                path.append(piece)
                explore(end)
                path.pop()

    explore(0)
    return result


def word_exists(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def explore(row: int, col: int, i: int) -> bool:
        if i == len(word):
            return True
        if not (0 <= row < rows and 0 <= col < cols) or board[row][col] != word[i]:
            return False
        board[row][col] = ""
        found = any(
            explore(row + dr, col + dc, i + 1) for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0))
        )
        board[row][col] = word[i]
        return found

    return any(explore(row, col, 0) for row in range(rows) for col in range(cols))
```

Bài 5 đánh dấu ô đã đi bằng cách tạm xóa chữ trong ô, rồi viết lại sau khi thử xong. Nhờ vậy không cần thêm một
`set`, và bảng trở về nguyên vẹn.

# Khác ở Java và Node.js

**Java**: `result.add(path)` mắc đúng lỗi 1 bên dưới; phải viết `result.add(new ArrayList<>(path))`. Xóa phần tử cuối
bằng `path.remove(path.size() - 1)`, hoặc `removeLast()` từ Java 21. Với `List<Integer>`, `remove(int)` xóa theo **vị
trí**, còn `remove(Integer)` xóa theo giá trị.

**Node.js**: chép bằng `[...path]`. Đệ quy sâu hàng chục nghìn tầng sẽ báo `RangeError: Maximum call stack size
exceeded`, nhưng quay lui hiếm khi sâu như vậy.

# Lỗi hay gặp

```
no copy:    [[], [], [], []]
no undo:    [[], [1], [1, 2], [1, 2, 2]]
wrong skip: [[], [1]] expected [[], [1], [1, 1]]
```

1. **Không chép `path`** (`subsets_without_copy`): mọi phần tử trong kết quả là **cùng một** danh sách, và cuối cùng nó
   rỗng. Sửa: `path[:]`.
2. **Quên bỏ chọn** (`subsets_without_undo`): lựa chọn của nhánh trước dính sang nhánh sau.
3. **Bỏ trùng bằng `i > 0`** (`subsets_wrong_skip`): mất tập `[1, 1]`. Điều kiện đúng là `i > start`: chỉ cấm chọn hai
   giá trị giống nhau **ở cùng một tầng**. Chọn số 1 thứ hai sau khi đã chọn số 1 đầu là hợp lệ.

# Tóm tắt

- Quay lui là DFS trên cây lựa chọn: chọn, đi tiếp, bỏ chọn.
- Thứ tự không quan trọng thì dùng `start`; thứ tự quan trọng thì dùng `used`.
- Phần tử trùng: sắp xếp rồi bỏ qua khi `i > start` và bằng phần tử trước.
- Chép `path` khi lưu kết quả.
- Số nghiệm tăng theo hàm mũ; cắt nhánh sớm là cách duy nhất để chạy kịp.

Bài tiếp theo: `039-graphs-traversal`, đi trên đồ thị và nhớ những nơi đã tới.
