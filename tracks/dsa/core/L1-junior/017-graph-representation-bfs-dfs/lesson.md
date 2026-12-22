---
title: "Biểu diễn đồ thị, BFS và DFS"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/006-graphs
  - tracks/dsa/core/L1-junior/010-stack-queue-deque-impl
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # adjacency, BFS, DFS O(V + E)
  - https://docs.python.org/3/library/collections.html#collections.deque  # hàng đợi cho BFS
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Lưu đồ thị bằng danh sách kề và ma trận kề, chọn được loại phù hợp.
- Viết BFS tìm đường đi ít cạnh nhất và dựng lại đường đi đó.
- Viết DFS bằng đệ quy và bằng stack.
- Giải thích vì sao phải đánh dấu đã thăm, và đánh dấu lúc nào.

# Giải thích

Bài 006 giới thiệu đỉnh, cạnh và ý tưởng BFS. Giờ ta viết code. Cây ở bài 015 là một loại đồ thị không có vòng; đồ thị nói chung thì có thể đi lòng vòng quay lại
chỗ cũ.

## 1. Hai cách lưu

Gọi V là số đỉnh, E là số cạnh.

| | Danh sách kề | Ma trận kề |
|---|---|---|
| Là gì | dict: đỉnh → list đỉnh kề | bảng V×V gồm 0 và 1 |
| Bộ nhớ | O(V + E) | O(V²) |
| "A và B có nối không?" | O(số đỉnh kề) | O(1) |
| "A nối với những ai?" | có ngay | O(V) |

Đồ thị thật thường thưa (mạng xã hội: mỗi người vài trăm bạn, không phải hàng tỷ), nên **danh sách kề** là lựa chọn mặc định.

Đồ thị vô hướng thì cạnh A–B ghi ở **cả hai** đỉnh.

## 2. BFS: lan theo từng lớp

**BFS** dùng **queue**. Thăm mọi đỉnh cách 1 cạnh, rồi mọi đỉnh cách 2 cạnh, ... Vì vậy lần đầu gặp một đỉnh cũng là đường ít cạnh nhất tới nó. Ghi lại "tới đỉnh
này từ đâu" thì lần ngược ra được đường đi.

## 3. DFS: đi sâu rồi quay lui

**DFS** đi mãi theo một hướng, hết đường thì quay lại ngã rẽ gần nhất. Viết bằng đệ quy (dùng call stack) hoặc bằng một **stack** của mình. DFS hợp để hỏi "có tới được
không", tìm vòng, xét các vùng liên thông. Nó **không** cho đường ngắn nhất.

## 4. Đánh dấu đã thăm

Không đánh dấu thì A → B → A → B mãi mãi. Dùng một `set`. Với BFS, đánh dấu **ngay khi cho vào queue**, không đợi tới lúc lấy ra, để một đỉnh không vào queue nhiều lần.

Cả hai thăm mỗi đỉnh một lần và xem mỗi cạnh một hai lần: O(V + E).

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `graph.py`

Bản đồ tuyến xe buýt, đi được hai chiều:

```
Nhà — Chợ — Trường
 |            |
Công viên — Thư viện — Bệnh viện
```

```python
from collections import deque


def build_graph(edges):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return graph


def shortest_path(graph, start, goal):
    came_from = {start: None}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for neighbor in graph[current]:
            if neighbor not in came_from:
                came_from[neighbor] = current
                queue.append(neighbor)
    if goal not in came_from:
        return None
    path = []
    while goal is not None:
        path.append(goal)
        goal = came_from[goal]
    return path[::-1]


def depth_first(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            depth_first(graph, neighbor, visited)
    return visited


CITY = build_graph([
    ("Nhà", "Chợ"), ("Chợ", "Trường"), ("Nhà", "Công viên"),
    ("Công viên", "Thư viện"), ("Trường", "Thư viện"), ("Thư viện", "Bệnh viện"),
    ("Đảo A", "Đảo B"),
])

if __name__ == "__main__":
    print(CITY["Nhà"])
    print(shortest_path(CITY, "Nhà", "Bệnh viện"))
    print(shortest_path(CITY, "Nhà", "Đảo A"))
    print(depth_first(CITY, "Nhà"))
```

Kết quả:

```text
['Chợ', 'Công viên']
['Nhà', 'Công viên', 'Thư viện', 'Bệnh viện']
None
['Nhà', 'Chợ', 'Trường', 'Thư viện', 'Công viên', 'Bệnh viện']
```

Vì sao viết thế này?

- `came_from` làm hai việc: nhớ đường về, và cho biết đỉnh nào đã thăm. Đỉnh đầu có giá trị `None` để vòng lần ngược biết chỗ dừng.
- `setdefault(a, [])` trả về list có sẵn, chưa có thì tạo; tránh `KeyError`.
- DFS tới Thư viện qua Trường (3 cạnh) dù có đường 2 cạnh. Nó chỉ trả lời "tới được".
- `visited` là list để thấy thứ tự; với đồ thị lớn dùng thêm `set` vì `in` trên list là O(n).
- Tên phụ `visited=None` rồi tạo list bên trong: tránh dùng chung list giữa các lần gọi.

## Cùng làm (We Do): `we_do_regions.py`

Yêu cầu: đếm số vùng tách rời nhau, dùng DFS bằng stack tự quản.

Điền các chỗ trống. Gợi ý: mỗi lần gặp một đỉnh chưa thăm trong vòng lặp ngoài là gặp một vùng mới.

```python
def count_regions(graph):
    visited = ____
    regions = 0
    for start in graph:
        if start in visited:
            ____
        regions += 1
        stack = [start]
        visited.add(start)
        while stack:
            current = stack.____
            for neighbor in graph[current]:
                if ____:
                    visited.add(neighbor)
                    stack.append(neighbor)
    return regions
```

Đáp án (`we_do_regions.py`):

```python
from graph import CITY


def count_regions(graph):
    visited = set()
    regions = 0
    for start in graph:
        if start in visited:
            continue
        regions += 1
        stack = [start]
        visited.add(start)
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
    return regions


if __name__ == "__main__":
    print(count_regions(CITY))
    print(count_regions({}))
```

Kết quả:

```text
2
0
```

Đổi `stack.pop()` thành `popleft()` trên `deque` là thành BFS, và số vùng không đổi. Khác biệt giữa hai thuật toán chỉ là lấy ra từ đầu nào.

## Tự làm (You Do)

1. **`you_do_1_matrix.py`** — đổi danh sách cạnh `[(0, 1), (1, 2)]` với 3 đỉnh thành ma trận kề của đồ thị vô hướng. In từng dòng. Kết quả: `[0, 1, 0]`, `[1, 0, 1]`,
   `[0, 1, 0]`.
2. **`you_do_2_distances.py`** — BFS trả về số cạnh từ "Nhà" tới mọi đỉnh tới được. Kết quả:
   `{'Nhà': 0, 'Chợ': 1, 'Công viên': 1, 'Trường': 2, 'Thư viện': 2, 'Bệnh viện': 3}`.
3. **`you_do_3_grid.py`** — lưới ô vuông cũng là đồ thị. Tìm số bước ít nhất từ góc trên trái tới góc dưới phải, `#` là tường:
   `..#`, `#..`, `...`. Kết quả: `4`.

# Khác ở Java và Node.js

**Java**: danh sách kề là `Map<String, List<String>>` với `computeIfAbsent(a, k -> new ArrayList<>()).add(b)`. Queue dùng `ArrayDeque`. DFS đệ quy trên đồ thị lớn có thể gặp
`StackOverflowError`; dùng stack tự quản.

**Node.js**: dùng `Map` và `Set`. `queue.shift()` trên mảng lớn chậm; giữ chỉ số đầu:

```javascript
const queue = [start];
for (let head = 0; head < queue.length; head++) {
  const current = queue[head];
  // push neighbors into queue
}
```

# Lỗi hay gặp

## 1. Quên đánh dấu đã thăm

Đoạn này sẽ chạy mãi nếu không có giới hạn (`wrong_no_visited.py`):

```python
from collections import deque

graph = {"A": ["B"], "B": ["A"]}
queue = deque(["A"])
steps = 0
while queue and steps < 1000:
    steps += 1
    queue.extend(graph[queue.popleft()])
print("Dừng ở bước", steps, "vẫn còn", len(queue), "đỉnh chờ")
```

Kết quả:

```text
Dừng ở bước 1000 vẫn còn 1 đỉnh chờ
```

Vì sao: A đưa B vào, B lại đưa A vào. Cách sửa: chỉ thêm đỉnh chưa có trong `visited`.

## 2. Đánh dấu lúc lấy ra

Đoạn này đúng kết quả nhưng làm việc thừa (`wrong_late_mark.py`):

```python
from collections import deque

n = 200
graph = {i: [j for j in range(n) if j != i] for i in range(n)}


def pushes(mark_on_push):
    visited, queue, count = {0} if mark_on_push else set(), deque([0]), 1
    while queue:
        current = queue.popleft()
        visited.add(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                if mark_on_push:
                    visited.add(neighbor)
                queue.append(neighbor)
                count += 1
    return count


print("Đánh dấu khi cho vào:", pushes(True))
print("Đánh dấu khi lấy ra nhiều hơn 1000 lần:", pushes(False) > 1000)
```

Kết quả:

```text
Đánh dấu khi cho vào: 200
Đánh dấu khi lấy ra nhiều hơn 1000 lần: True
```

Vì sao: trong lúc chờ, một đỉnh được nhiều đỉnh khác thêm vào lần nữa. Cách sửa: đánh dấu ngay khi thêm.

## 3. Thiếu cạnh chiều ngược lại

Đồ thị vô hướng mà chỉ ghi `graph[a].append(b)` thì từ B không về được A, và B có thể không có trong dict, gây `KeyError`. Cách sửa: ghi cả hai chiều như `build_graph`.

# Tóm tắt

- Danh sách kề là mặc định; ma trận khi đồ thị dày hoặc hỏi cạnh liên tục.
- BFS với queue: đường ít cạnh nhất. DFS với stack hoặc đệ quy: tới được không, vùng liên thông.
- Đánh dấu khi thêm vào hàng chờ.
- Đều O(V + E).

Hết phần tự cài. Bài tiếp theo: `018-arrays-and-hashing` — dạng bài LeetCode đầu tiên.
