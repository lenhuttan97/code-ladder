---
title: "Cây và trie (Hard): trả về một nhánh, ghi lại cả đường"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/035-trees-bfs-and-bst
  - tracks/dsa/core/L2-mid/036-tries
  - tracks/dsa/core/L2-mid/038-backtracking
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/binary-tree-maximum-path-sum/
  - https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
  - https://leetcode.com/problems/word-search-ii/
  - https://leetcode.com/problems/diameter-of-binary-tree/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tách hai giá trị trong đệ quy trên cây: thứ **trả về** cho nút cha và thứ **ghi lại** làm đáp án.
2. Biến cây thành chuỗi rồi dựng lại đúng cây đó.
3. Dùng trie để tìm nhiều từ trên bảng chữ trong một lần duyệt.
4. Giải thích vì sao phải ghi cả các nhánh trống.

# Giải thích

Bài 024 viết đệ quy trên cây: hỏi hai con, gộp lại, trả lên cha. Ở bài Hard, thứ cha cần khác với thứ đề hỏi.

## Hai câu hỏi khác nhau ở mỗi nút

Đường đi trong cây có dạng leo lên rồi đi xuống. Nút cao nhất của đường gọi là **đỉnh**. Tại mỗi nút:

- Nếu nút này là đỉnh, đường đi dùng được **cả hai** nhánh. Đây là ứng viên cho đáp án.
- Nếu cha muốn đi xuyên qua nút này, chỉ dùng được **một** nhánh, vì đường đi không được rẽ đôi. Đây là giá trị trả về.

## Cây thành chuỗi

Chỉ ghi các giá trị theo thứ tự duyệt thì mất hình dạng. Ghi thêm dấu `#` cho nhánh trống thì mỗi chuỗi ứng với đúng một cây.

## Nhiều từ, một trie

Tìm 1000 từ trên bảng chữ: chạy riêng từng từ thì đi lại cùng các ô 1000 lần. Đưa mọi từ vào một trie (bài 036) rồi đi trên bảng và trên trie **cùng lúc**. Không còn từ nào bắt đầu
bằng chuỗi đang đi thì quay lui ngay.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 124. Binary Tree Maximum Path Sum

Đề (tóm tắt): tìm đường đi có tổng lớn nhất giữa hai nút bất kỳ; giá trị có thể âm. Đề gốc: https://leetcode.com/problems/binary-tree-maximum-path-sum/

```python
def max_path_sum(root: TreeNode | None) -> float:
    best = -inf

    def best_arm(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left = max(0, best_arm(node.left))
        right = max(0, best_arm(node.right))
        best = max(best, node.value + left + right)
        return node.value + max(left, right)

    best_arm(root)
    return best
```

- `max(0, ...)`: nhánh có tổng âm thì bỏ, đường dừng tại nút này.
- Dòng `best = ...` cộng cả hai nhánh. Dòng `return` chỉ chọn một nhánh. Khác biệt giữa hai dòng này chính là cả bài toán.
- `best` bắt đầu từ `-inf` vì cây có thể toàn số âm, và đường đi phải có ít nhất một nút.

Mỗi nút được thăm một lần: O(n).

### 212. Word Search II

Đề (tóm tắt): cho bảng chữ và danh sách từ, tìm những từ đi được qua các ô kề nhau, không dùng lại ô. Đề gốc: https://leetcode.com/problems/word-search-ii/

```python
def find_words(board: list[str], words: list[str]) -> list[str]:
    trie: dict = {}
    for word in words:
        node = trie
        for char in word:
            node = node.setdefault(char, {})
        node["word"] = word

    grid = [list(row) for row in board]
    found = []

    def explore(row: int, column: int, parent: dict) -> None:
        char = grid[row][column]
        node = parent.get(char)
        if node is None:
            return
        if "word" in node:
            found.append(node.pop("word"))
        grid[row][column] = ""
        for next_row, next_column in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= next_row < len(grid) and 0 <= next_column < len(grid[0]):
                explore(next_row, next_column, node)
        grid[row][column] = char
        if not node:
            del parent[char]

    for row in range(len(grid)):
        for column in range(len(grid[0])):
            explore(row, column, trie)
    return found
```

- Đánh dấu ô đang dùng bằng chuỗi rỗng, khám phá xong thì trả chữ cũ. Đây là quay lui của bài 038.
- `node.pop("word")` lấy từ ra khỏi trie, nên mỗi từ chỉ được báo một lần.
- `del parent[char]` cắt nhánh đã tìm hết từ. Các ô sau không đi vào nhánh chết nữa.

## Cùng làm (We Do): 297. Serialize and Deserialize Binary Tree

Đề (tóm tắt): biến cây thành chuỗi và dựng lại. Đề gốc: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Chuỗi được ghi theo thứ tự nút, trái, phải. Điền chỗ trống cho phần dựng lại:

```python
def read():
    part = next(parts)
    if part == ____:
        return ____
    node = TreeNode(int(part))
    node.____ = read()
    node.____ = read()
    return node
```

Gợi ý: phải đọc theo đúng thứ tự đã ghi. Khi `read()` đầu tiên trả về, `parts` đang đứng ở đâu?

Đáp án:

```python
def serialize(root: TreeNode | None) -> str:
    parts: list[str] = []

    def write(node: TreeNode | None) -> None:
        if node is None:
            parts.append("#")
            return
        parts.append(str(node.value))
        write(node.left)
        write(node.right)

    write(root)
    return ",".join(parts)


def deserialize(text: str) -> TreeNode | None:
    parts = iter(text.split(","))

    def read() -> TreeNode | None:
        part = next(parts)
        if part == "#":
            return None
        node = TreeNode(int(part))
        node.left = read()
        node.right = read()
        return node

    return read()
```

Cây `1` có con trái `2`, con phải `-3` thành `1,2,#,#,-3,#,#`. Lời gọi đọc cây con trái dùng hết đúng phần của nó, nên lời gọi sau đọc tiếp cây con phải mà không cần chỉ số nào.

## Tự làm (You Do)

1. **543. Diameter of Binary Tree** (https://leetcode.com/problems/diameter-of-binary-tree/): số cạnh của đường dài nhất giữa hai nút. Thứ trả về là gì, thứ ghi lại là gì?
2. `max_path(root)`: như bài 124 nhưng trả về **danh sách giá trị** trên đường đi. Phải trả thêm gì lên cho cha?

Lời giải:

```python
def diameter(root: TreeNode | None) -> int:
    best = 0

    def depth(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best


def max_path(root: TreeNode | None) -> list[int]:
    best: tuple[float, list[int]] = (-inf, [])

    def best_arm(node: TreeNode | None) -> tuple[int, list[int]]:
        nonlocal best
        if node is None:
            return 0, []
        left_sum, left = max((0, []), best_arm(node.left), key=lambda arm: arm[0])
        right_sum, right = max((0, []), best_arm(node.right), key=lambda arm: arm[0])
        total = node.value + left_sum + right_sum
        if total > best[0]:
            best = (total, left[::-1] + [node.value] + right)
        arm_sum, arm = max((left_sum, left), (right_sum, right), key=lambda arm: arm[0])
        return node.value + arm_sum, [node.value] + arm

    best_arm(root)
    return best[1]
```

Bài 2 tạo danh sách mới ở mỗi nút, nên cây lệch có thể tốn O(n²). Chỉ cần tổng thì dùng bản ở trên.

# Khác ở Java và Node.js

**Java**: không có `nonlocal`. Lưu `best` thành trường của lớp, hoặc `int[] best = {Integer.MIN_VALUE}`. LeetCode dùng lại đối tượng cho nhiều test, nên nhớ đặt lại trường đó ở đầu hàm.
Với bài 297, `text.split(",")` cho mảng; dùng `ArrayDeque<String>` để lấy dần.

**Node.js**: biến ngoài hàm lồng nhau sửa được trực tiếp. `parts[Symbol.iterator]()` cho iterator, và phải viết `.next().value`. Trie bằng object `{}` dễ dính khóa có sẵn như `constructor`; dùng `Map`.

**Độ sâu**: Python giới hạn đệ quy khoảng 1000 tầng theo mặc định. Cây lệch 10 000 nút gây `RecursionError`. Java và Node.js cho sâu hơn nhưng cũng có giới hạn.

# Lỗi hay gặp

```
returns both arms: 15 expected 12
best starts at 0: 0 expected -3
left child : [1, 2]
right child: [1, 2]
```

1. **Trả về tổng của cả hai nhánh** (`path_sum_returns_both_arms`): cha sẽ nối vào một đường đã rẽ đôi. Kết quả 15 đi qua cả năm nút, không phải một đường.
2. **Cho `best` bắt đầu từ 0** (`path_sum_starting_at_zero`): cây chỉ có `-3` phải trả `-3`.
3. **Bỏ qua nhánh trống khi ghi** (`serialize_without_empty_marks`): con trái và con phải cho cùng một kết quả, nên không thể dựng lại.

# Tóm tắt

- Đường đi qua một nút: cha chỉ dùng được một nhánh, còn đáp án có thể dùng cả hai.
- Bỏ nhánh âm bằng `max(0, ...)`; đáp án bắt đầu từ âm vô cực.
- Duyệt nút, trái, phải kèm dấu trống là đủ để dựng lại cây.
- Tìm nhiều từ: đi trên bảng và trên trie cùng lúc, cắt nhánh đã xong.

Bài tiếp theo: `050-hard-backtracking`, cắt nhánh sớm để cây tìm kiếm nhỏ lại.
