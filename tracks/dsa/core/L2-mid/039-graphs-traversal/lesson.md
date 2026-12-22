---
title: "Đồ thị: DFS, BFS và BFS nhiều nguồn"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/017-graph-representation-bfs-dfs
  - tracks/dsa/core/L2-mid/035-trees-bfs-and-bst
  - tracks/dsa/core/L2-mid/038-backtracking
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/number-of-islands/
  - https://leetcode.com/problems/clone-graph/
  - https://leetcode.com/problems/max-area-of-island/
  - https://leetcode.com/problems/pacific-atlantic-water-flow/
  - https://leetcode.com/problems/surrounded-regions/
  - https://leetcode.com/problems/rotting-oranges/
  - https://leetcode.com/problems/walls-and-gates/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Coi một lưới ô vuông là đồ thị và viết hàm liệt kê ô kề.
2. Chọn DFS hay BFS dựa trên câu hỏi: "tới được không?" hay "xa bao nhiêu?".
3. Đánh dấu "đã thăm" đúng lúc để mỗi đỉnh chỉ vào hàng đợi một lần.
4. Đảo chiều bài toán: xuất phát từ đích, hoặc từ nhiều nguồn cùng lúc.

# Giải thích

Bài 017 đã cài BFS và DFS trên danh sách kề. Bài 035 duyệt cây. Đồ thị khác cây ở một điểm: có thể **quay lại chỗ cũ**.
Không nhớ những đỉnh đã thăm thì chương trình đi vòng mãi.

## Lưới là đồ thị

Trong lưới, mỗi ô là một đỉnh, và nó kề với tối đa 4 ô trên, dưới, trái, phải. Không cần dựng danh sách kề; một hàm
sinh ra các ô kề hợp lệ là đủ. Viết hàm này một lần thì các bài lưới đều gọn đi:

```python
def neighbors(grid: list[list], row: int, col: int) -> Iterator[Cell]:
    for dr, dc in DIRECTIONS:
        if 0 <= row + dr < len(grid) and 0 <= col + dc < len(grid[0]):
            yield row + dr, col + dc
```

## DFS hay BFS?

| Câu hỏi | Dùng |
|---|---|
| Có tới được không? Vùng này to bao nhiêu? | DFS hoặc BFS đều được |
| Ít bước nhất là mấy? | BFS |

BFS đi theo từng lớp: mọi ô cách 1 bước, rồi mọi ô cách 2 bước. Vì vậy lần đầu tới một ô là bằng đường ngắn nhất, miễn
là mỗi bước có giá như nhau.

## Nhiều nguồn, và đi ngược

- **Nhiều nguồn**: hỏi "ô này cách nguồn **gần nhất** bao xa?" thì đưa mọi nguồn vào hàng đợi từ đầu. Chỉ cần một lần
  BFS, không phải mỗi nguồn một lần.
- **Đi ngược**: hỏi "từ mỗi ô có tới biển không?" thì đi từ biển vào, một lần cho mọi ô.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 200. Number of Islands

Đề (tóm tắt): lưới gồm đất `"1"` và nước `"0"`. Đếm số đảo, mỗi đảo là một cụm đất kề nhau. Đề gốc: https://leetcode.com/problems/number-of-islands/

Gặp một ô đất chưa thăm nghĩa là có đảo mới. Đi hết đảo đó để các ô của nó không bị đếm lại.

```python
def num_islands(grid: list[list[str]]) -> int:
    seen: set[Cell] = set()
    islands = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "0" or (row, col) in seen:
                continue
            islands += 1
            seen.add((row, col))
            stack = [(row, col)]
            while stack:
                for cell in neighbors(grid, *stack.pop()):
                    if grid[cell[0]][cell[1]] == "1" and cell not in seen:
                        seen.add(cell)
                        stack.append(cell)
    return islands
```

Ô được đánh dấu **khi đưa vào stack**, không phải khi lấy ra. Thời gian và bộ nhớ O(m · n). Bản này dùng stack thay cho
đệ quy, vì một đảo lớn có thể làm Python vượt giới hạn đệ quy (mặc định 1000).

### 994. Rotting Oranges

Đề (tóm tắt): mỗi phút, cam hỏng (2) làm hỏng các quả tươi (1) kề nó. Bao nhiêu phút thì hỏng hết, hoặc -1 nếu không thể?
Đề gốc: https://leetcode.com/problems/rotting-oranges/

Mọi quả hỏng lan **cùng lúc**, nên đây là BFS nhiều nguồn: thời gian hỏng của một quả là khoảng cách tới quả hỏng gần nhất.

```python
def oranges_rotting(grid: list[list[int]]) -> int:
    grid = [row[:] for row in grid]
    cells = [(row, col) for row in range(len(grid)) for col in range(len(grid[0]))]
    fresh = sum(grid[row][col] == 1 for row, col in cells)
    queue = deque((row, col, 0) for row, col in cells if grid[row][col] == 2)
    minutes = 0
    while queue:
        row, col, minutes = queue.popleft()
        for r, c in neighbors(grid, row, col):
            if grid[r][c] == 1:
                grid[r][c] = 2
                fresh -= 1
                queue.append((r, c, minutes + 1))
    return minutes if fresh == 0 else -1
```

- Đếm số quả tươi trước, để cuối cùng biết có quả nào không tới được.
- `minutes` lấy từ phần tử cuối cùng ra khỏi hàng đợi, tức quả hỏng muộn nhất.
- Hàm chép lưới trước khi sửa, để không làm hỏng dữ liệu của nơi gọi.

## Cùng làm (We Do): 695. Max Area of Island

Đề (tóm tắt): diện tích đảo lớn nhất. Đề gốc: https://leetcode.com/problems/max-area-of-island/

```python
def area(row, col):
    if grid[row][col] == 0 or ____:
        return ____
    ____
    return ____ + sum(area(r, c) for r, c in neighbors(grid, row, col))
```

Gợi ý: phải đánh dấu ô hiện tại **trước** khi gọi đệ quy sang ô kề. Vì sao?

Đáp án:

```python
def max_area_of_island(grid: list[list[int]]) -> int:
    seen: set[Cell] = set()

    def area(row: int, col: int) -> int:
        if grid[row][col] == 0 or (row, col) in seen:
            return 0
        seen.add((row, col))
        return 1 + sum(area(r, c) for r, c in neighbors(grid, row, col))

    return max(area(row, col) for row in range(len(grid)) for col in range(len(grid[0])))
```

## Tự làm (You Do)

1. **130. Surrounded Regions** (https://leetcode.com/problems/surrounded-regions/): lật các vùng `O` bị `X` bao kín. Vùng nào **không** bị bao kín? Xuất phát từ đó.
2. **417. Pacific Atlantic Water Flow** (https://leetcode.com/problems/pacific-atlantic-water-flow/): nước chảy từ cao xuống thấp hoặc ngang. Ô nào chảy được ra cả hai
   biển? Đi ngược từ mỗi biển lên cao.
3. **286. Walls and Gates** (Premium, https://leetcode.com/problems/walls-and-gates/): điền vào mỗi phòng khoảng cách tới cổng gần nhất.
4. **133. Clone Graph** (https://leetcode.com/problems/clone-graph/): sao chép đồ thị vô hướng. `dict` vừa là bản đồ gốc sang bản sao, vừa là gì?

Lời giải:

```python
def capture_surrounded(board: list[list[str]]) -> None:
    rows, cols = len(board), len(board[0])
    stack = [(r, c) for r in range(rows) for c in range(cols)
             if board[r][c] == "O" and (r in (0, rows - 1) or c in (0, cols - 1))]
    safe = set(stack)
    while stack:
        for r, c in neighbors(board, *stack.pop()):
            if board[r][c] == "O" and (r, c) not in safe:
                safe.add((r, c))
                stack.append((r, c))
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O" and (r, c) not in safe:
                board[r][c] = "X"


def pacific_atlantic(heights: list[list[int]]) -> set[Cell]:
    rows, cols = len(heights), len(heights[0])

    def climb_from(starts: Iterable[Cell]) -> set[Cell]:
        seen = set(starts)
        stack = list(seen)
        while stack:
            row, col = stack.pop()
            for r, c in neighbors(heights, row, col):
                if (r, c) not in seen and heights[r][c] >= heights[row][col]:
                    seen.add((r, c))
                    stack.append((r, c))
        return seen

    pacific = climb_from([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
    atlantic = climb_from([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])
    return pacific & atlantic


def walls_and_gates(rooms: list[list[int]]) -> None:
    """Replace each empty room by its distance to the nearest gate (0); -1 is a wall."""
    queue = deque((r, c) for r in range(len(rooms)) for c in range(len(rooms[0])) if rooms[r][c] == 0)
    while queue:
        row, col = queue.popleft()
        for r, c in neighbors(rooms, row, col):
            if rooms[r][c] == EMPTY_ROOM:
                rooms[r][c] = rooms[row][col] + 1
                queue.append((r, c))


def clone_graph(node: GraphNode | None) -> GraphNode | None:
    copies: dict[GraphNode, GraphNode] = {}

    def clone(original: GraphNode) -> GraphNode:
        if original not in copies:
            copy = copies[original] = GraphNode(original.val)
            copy.neighbors = [clone(neighbor) for neighbor in original.neighbors]
        return copies[original]

    return clone(node) if node else None
```

Ở bài 4, `copies` còn là tập "đã thăm". Bản sao phải được ghi vào `copies` **trước khi** đi sang đỉnh kề, nếu không hai đỉnh
kề nhau sẽ gọi nhau mãi.

# Khác ở Java và Node.js

**Java**: `Set<int[]>` không dùng được làm tập đã thăm, vì mảng so theo địa chỉ. Dùng `boolean[][] seen`, hoặc mã hóa ô
thành `row * cols + col`. Hàng đợi là `ArrayDeque<int[]>`.

**Node.js**: `Set` chứa mảng `[r, c]` mắc đúng lỗi đó. Dùng số `row * cols + col` làm khóa. `queue.shift()` chậm với hàng
đợi lớn; dùng một chỉ số `head` chạy dọc mảng.

# Lỗi hay gặp

```
64 cells, mark when pushed: 64 pushes
64 cells, mark when popped: 12869 pushes
rows shared: [[1, 0, 0], [1, 0, 0]]
```

1. **Đánh dấu khi lấy ra thay vì khi đưa vào.** Hai ô cùng kề một ô chưa thăm sẽ đều đưa nó vào hàng đợi. Lưới 8×8 đã phình
   ra như trên, và số lần đưa vào tăng rất nhanh theo kích thước.
2. **Dùng DFS để tìm đường ngắn nhất.** DFS tới đích bằng đường đầu tiên nó thấy, có thể rất vòng. Cần ngắn nhất thì dùng BFS.
3. **Tạo lưới bằng `[[0] * cols] * rows`.** Mọi hàng là cùng một `list`, sửa một ô là sửa cả cột. Viết
   `[[0] * cols for _ in range(rows)]`.

# Tóm tắt

- Lưới là đồ thị; hàm `neighbors` che đi việc kiểm tra biên.
- Luôn có tập đã thăm, và đánh dấu ngay khi đưa vào hàng đợi.
- BFS cho đường ít bước nhất khi mọi bước có giá bằng nhau.
- Khoảng cách tới nguồn gần nhất: đưa mọi nguồn vào hàng đợi từ đầu.
- Nhiều điểm xuất phát, ít đích: đi ngược từ đích.

Bài tiếp theo: `040-graphs-topo-union-find`, sắp thứ tự công việc và gộp các nhóm liên thông.
