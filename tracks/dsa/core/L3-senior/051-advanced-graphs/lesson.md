---
title: "Đồ thị nâng cao: chọn thuật toán theo loại cạnh"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/039-graphs-traversal
  - tracks/dsa/core/L2-mid/040-graphs-topo-union-find
  - tracks/dsa/core/L2-mid/037-heap-ii
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/network-delay-time/
  - https://leetcode.com/problems/min-cost-to-connect-all-points/
  - https://leetcode.com/problems/cheapest-flights-within-k-stops/
  - https://leetcode.com/problems/swim-in-rising-water/
  - https://leetcode.com/problems/alien-dictionary/
  - https://leetcode.com/problems/reconstruct-itinerary/
  - https://leetcode.com/problems/word-ladder/
  - https://cp-algorithms.com/graph/dijkstra.html
  - https://cp-algorithms.com/graph/bellman_ford.html
  - https://cp-algorithms.com/graph/euler_path.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn giữa BFS, Dijkstra, Bellman-Ford và Prim dựa trên đề bài.
2. Viết Dijkstra bằng heap và nói vì sao cạnh âm làm nó sai.
3. Sửa Dijkstra cho bài "giảm thiểu đoạn tệ nhất".
4. Dựng thứ tự chữ cái bằng sắp xếp topo, và lộ trình dùng hết mọi vé.

# Giải thích

Bài 039 tìm đường ngắn nhất bằng BFS khi mọi cạnh dài như nhau. Khi cạnh có **trọng số** (thời gian, giá vé), ít cạnh hơn chưa chắc rẻ hơn.

| Đề hỏi | Dùng | Chi phí |
|---|---|---|
| Ít bước nhất, cạnh bằng nhau | BFS | O(V + E) |
| Rẻ nhất, cạnh không âm | Dijkstra | O(E log E) với heap |
| Rẻ nhất, giới hạn số cạnh hoặc có cạnh âm | Bellman-Ford | O(K · E) |
| Nối mọi điểm với tổng nhỏ nhất | Prim hoặc Kruskal (cây khung nhỏ nhất) | O(V²) hoặc O(E log E) |
| Thứ tự thỏa mọi ràng buộc | Topo (bài 040) | O(V + E) |
| Đi qua mỗi **cạnh** đúng một lần | Đường đi Euler | O(E log E) nếu cần sắp |

## Dijkstra: chốt nút gần nhất

Heap giữ các nút đã biết đường tới. Mỗi lần lấy nút có tổng nhỏ nhất và **chốt** nó. Chốt được, vì mọi đường khác tới nút này phải đi qua một nút xa hơn, mà cạnh không âm thì không thể làm tổng nhỏ lại.

## Bellman-Ford: mỗi vòng thêm một cạnh

Sau vòng thứ i, ta biết giá rẻ nhất dùng **không quá i cạnh**. Rất hợp với đề giới hạn số chặng.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 743. Network Delay Time

Đề (tóm tắt): tín hiệu phát từ một máy, mỗi đường truyền có thời gian riêng; bao lâu thì mọi máy nhận được? Đề gốc: https://leetcode.com/problems/network-delay-time/

```python
def network_delay(times: list[list[int]], n: int, start: int) -> int:
    graph = defaultdict(list)
    for source, target, cost in times:
        graph[source].append((target, cost))
    done: dict[int, int] = {}
    heap = [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if node in done:
            continue
        done[node] = distance
        for target, cost in graph[node]:
            if target not in done:
                heapq.heappush(heap, (distance + cost, target))
    return max(done.values()) if len(done) == n else -1
```

Một nút có thể nằm trong heap nhiều lần với tổng khác nhau. Lần lấy ra đầu tiên là nhỏ nhất; các lần sau bị `if node in done` bỏ qua.

### 1584. Min Cost to Connect All Points

Đề (tóm tắt): nối mọi điểm trên mặt phẳng, giá mỗi đoạn là khoảng cách |dx| + |dy|, sao cho tổng nhỏ nhất. Đề gốc: https://leetcode.com/problems/min-cost-to-connect-all-points/

Thuật toán Prim lớn dần từ một điểm, mỗi lần kéo thêm điểm rẻ nhất:

```python
def min_cost_connect(points: list[list[int]]) -> int:
    cheapest = {i: inf for i in range(len(points))}
    cheapest[0] = 0
    total = 0
    while cheapest:
        node = min(cheapest, key=cheapest.get)
        total += cheapest.pop(node)
        for other in cheapest:
            distance = abs(points[node][0] - points[other][0]) + abs(points[node][1] - points[other][1])
            cheapest[other] = min(cheapest[other], distance)
    return total
```

Prim nhìn gần giống Dijkstra, nhưng `cheapest` là giá tới **cụm đã nối**, không phải tổng từ điểm xuất phát. Mọi cặp điểm đều có cạnh, nên bản O(V²) không cần heap là hợp lý.

Kruskal là cách khác: sắp mọi cạnh theo giá, thêm cạnh nào nối hai nhóm khác nhau, dùng Union-Find của bài 040.

### 787. Cheapest Flights Within K Stops

Đề (tóm tắt): vé rẻ nhất từ A tới B với tối đa k điểm dừng. Đề gốc: https://leetcode.com/problems/cheapest-flights-within-k-stops/

```python
def find_cheapest_price(n: int, flights: list[list[int]], start: int, end: int, stops: int) -> int:
    cost = [inf] * n
    cost[start] = 0
    for _ in range(stops + 1):
        updated = cost[:]
        for source, target, price in flights:
            updated[target] = min(updated[target], cost[source] + price)
        cost = updated
    return cost[end] if cost[end] < inf else -1
```

k điểm dừng là k + 1 chuyến bay, nên lặp k + 1 vòng. `updated` là bản sao: vòng này chỉ được dựa vào kết quả của vòng **trước**.

## Cùng làm (We Do): 778. Swim in Rising Water

Đề (tóm tắt): lưới độ cao, nước dâng dần; lúc `t` chỉ đi được qua ô cao không quá `t`. Sớm nhất khi nào tới góc dưới phải? Đề gốc: https://leetcode.com/problems/swim-in-rising-water/

Giá của một đường là ô **cao nhất** trên đường, không phải tổng. Điền chỗ trống:

```python
while True:
    time, row, column = heapq.____(heap)
    if row == column == size - 1:
        return ____
    for r, c in neighbours(row, column):
        if (r, c) not in seen:
            seen.add((r, c))
            heapq.heappush(heap, (____(time, grid[r][c]), r, c))
```

Gợi ý: Dijkstra thường dùng `tổng + cạnh`. Ở đây, bước thêm vào ô mới thì thời điểm cần chờ thay đổi thế nào?

Đáp án:

```python
def swim_in_water(grid: list[list[int]]) -> int:
    size = len(grid)
    heap = [(grid[0][0], 0, 0)]
    seen = {(0, 0)}
    while True:
        time, row, column = heapq.heappop(heap)
        if row == column == size - 1:
            return time
        for r, c in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= r < size and 0 <= c < size and (r, c) not in seen:
                seen.add((r, c))
                heapq.heappush(heap, (max(time, grid[r][c]), r, c))
```

Dijkstra vẫn đúng vì `max` không bao giờ làm giá giảm. Ở bài này đánh dấu `seen` lúc đẩy vào heap là an toàn: người đẩy đầu tiên có `time` nhỏ nhất, và giá vào ô chỉ phụ thuộc `time` với độ cao của chính ô đó.

## Tự làm (You Do)

1. **269. Alien Dictionary** (https://leetcode.com/problems/alien-dictionary/, cần Premium): các từ được sắp theo bảng chữ cái lạ, tìm một thứ tự chữ cái. Hai từ kề nhau cho biết đúng một điều gì?
2. **332. Reconstruct Itinerary** (https://leetcode.com/problems/reconstruct-itinerary/): dùng hết mọi vé, xuất phát từ `JFK`, chọn lộ trình nhỏ nhất theo thứ tự chữ cái. Chuyện gì xảy ra khi đi vào ngõ cụt?
3. **127. Word Ladder** (https://leetcode.com/problems/word-ladder/): đổi từng chữ để từ `begin` thành `end`, ít bước nhất. Cạnh có trọng số không?

Lời giải:

```python
def alien_order(words: list[str]) -> str:
    following = {char: set() for word in words for char in word}
    for first, second in zip(words, words[1:]):
        for a, b in zip(first, second):
            if a != b:
                following[a].add(b)
                break
        else:
            if len(first) > len(second):
                return ""
    blocked = {char: 0 for char in following}
    for targets in following.values():
        for char in targets:
            blocked[char] += 1
    ready = deque(char for char, count in blocked.items() if count == 0)
    order = []
    while ready:
        char = ready.popleft()
        order.append(char)
        for target in following[char]:
            blocked[target] -= 1
            if blocked[target] == 0:
                ready.append(target)
    return "".join(order) if len(order) == len(following) else ""


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    flights = defaultdict(list)
    for source, target in sorted(tickets, reverse=True):
        flights[source].append(target)
    route = []
    stack = ["JFK"]
    while stack:
        while flights[stack[-1]]:
            stack.append(flights[stack[-1]].pop())
        route.append(stack.pop())
    return route[::-1]


def ladder_length(begin: str, end: str, words: list[str]) -> int:
    by_pattern = defaultdict(list)
    for word in words:
        for i in range(len(word)):
            by_pattern[word[:i] + "*" + word[i + 1:]].append(word)
    queue = deque([(begin, 1)])
    seen = {begin}
    while queue:
        word, length = queue.popleft()
        if word == end:
            return length
        for i in range(len(word)):
            for neighbour in by_pattern[word[:i] + "*" + word[i + 1:]]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    queue.append((neighbour, length + 1))
    return 0
```

- Bài 1: chỉ chữ khác nhau **đầu tiên** có ý nghĩa. `["abc", "ab"]` là vô lý vì từ dài đứng trước phần đầu của nó. Thứ tự có vòng cũng trả chuỗi rỗng.
- Bài 2: ngõ cụt được ghi vào `route` trước, rồi đảo ngược lại, nên nó đứng cuối lộ trình. Đây là thuật toán Hierholzer cho đường đi Euler.
- Bài 3: BFS. Khóa dạng `c*t` gom các từ khác nhau một chữ, thay cho việc so mọi cặp từ.

# Khác ở Java và Node.js

**Java**: `PriorityQueue<int[]>` với `Comparator.comparingInt(a -> a[0])`. Dùng `Integer.MAX_VALUE` làm vô cực rồi cộng thêm sẽ tràn thành số âm, và Bellman-Ford chọn nhầm số âm đó. Kiểm tra trước khi cộng.

**Node.js**: không có heap; với lưới nhỏ, có thể thay Dijkstra ở bài 778 bằng tìm nhị phân theo `t` kèm BFS. `Infinity + 5` vẫn là `Infinity` nên an toàn. `sort()` mặc định so theo chuỗi: `[10, 9].sort()` cho `[10, 9]`.

# Lỗi hay gặp

```
marked on push: 10 expected 2
updated in place: 2 expected 9
greedy route: ['JFK', 'AAA'] expected ['JFK', 'BBB', 'JFK', 'AAA']
```

1. **Chốt nút lúc đẩy vào heap** (`delay_marking_on_push`): đường 1 → 2 giá 10 được ghi trước đường 1 → 3 → 2 giá 2. Chốt lúc **lấy ra**.
2. **Bellman-Ford cập nhật tại chỗ** (`price_updating_in_place`): trong một vòng, giá mới lan qua hai chặng liền, thành ra vượt giới hạn điểm dừng.
3. **Đi tham lam ở bài 332** (`greedy_itinerary`): rơi vào `AAA` và còn vé chưa dùng.
4. **Dijkstra với cạnh âm**: nút đã chốt có thể còn đường rẻ hơn đi qua cạnh âm. Dùng Bellman-Ford.

# Tóm tắt

- Nhìn loại cạnh và câu hỏi để chọn thuật toán.
- Dijkstra chốt nút khi lấy khỏi heap, và cần cạnh không âm.
- Bellman-Ford với bản sao mỗi vòng: tối đa i cạnh sau i vòng.
- Prim so giá tới cụm; Dijkstra so tổng từ điểm đầu.
- Đổi `+` thành `max` để giảm thiểu đoạn tệ nhất.

Bài tiếp theo: `052-dp-2d`, khi trạng thái cần hai chỉ số.
