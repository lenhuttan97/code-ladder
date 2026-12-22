---
title: ""Tổng hợp toàn khóa: bảng tra, khuôn mẫu và kế hoạch ôn""
track: dsa/core
level: L4
prereqs:
  - tracks/dsa/core/L4-master/058-pattern-recognition
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
  - https://neetcode.io/roadmap
  - https://leetcode.com/problems/top-k-frequent-words/
  - https://docs.python.org/3/library/heapq.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn cấu trúc dữ liệu theo thao tác cần nhanh, và nêu chi phí từ trí nhớ.
2. Viết lại bảy khuôn mẫu chính của khóa mà không nhìn tài liệu.
3. Lập kế hoạch ôn trộn dạng cho bốn tuần.
4. Dạy lại một pattern cho người mới trong năm phút.

# Giải thích

Đây là bài cuối. Không có thuật toán mới. Việc của bài là nối 58 bài trước thành một thứ bạn dùng được khi không có ai nhắc.

Trước khi đọc tiếp, lấy giấy ra và viết: mười cấu trúc dữ liệu bạn nhớ, mỗi cái nhanh ở thao tác nào. Sau đó mới so với bảng dưới. Chỗ trống trên giấy là chỗ cần ôn.

## Bảng tra cấu trúc dữ liệu

| Cần nhanh ở | Dùng | Chi phí | Đổi lại | Bài |
|---|---|---|---|---|
| đọc theo vị trí | mảng | O(1) | chèn giữa O(n) | 001, 008 |
| thêm/bỏ ở hai đầu | deque | O(1) | không đọc giữa nhanh | 010 |
| tra theo khóa | bảng băm | O(1) trung bình | không có thứ tự | 003, 011 |
| nhỏ/lớn nhất liên tục | heap | O(log n) | không tìm phần tử bất kỳ | 016, 025 |
| tra theo khóa và theo khoảng | cây tìm kiếm cân bằng | O(log n) | code phức tạp | 015, 035 |
| tìm theo tiền tố | trie | O(độ dài từ) | tốn bộ nhớ | 036 |
| gộp nhóm, hỏi cùng nhóm | union-find | gần O(1) khấu hao | không tách nhóm được | 040, 055 |

## Bảng tra pattern

| Câu hỏi trong đề | Pattern | Điều kiện | Bài |
|---|---|---|---|
| cặp số trên mảng đã sắp | hai con trỏ | đã sắp | 019, 030 |
| đoạn con dài nhất hợp lệ | cửa sổ trượt | đổi một chiều | 022, 031, 046 |
| phần tử lớn hơn kế tiếp | stack đơn điệu | | 032, 047 |
| nhỏ nhất sao cho đủ | tìm nhị phân đáp án | đủ rồi thì luôn đủ | 021, 033 |
| ít bước nhất | BFS | mỗi bước giá bằng nhau | 039 |
| rẻ nhất | Dijkstra | giá không âm | 051 |
| thứ tự phụ thuộc | topo | không có vòng | 040 |
| liệt kê mọi cách | quay lui | n nhỏ | 038, 050 |
| tối ưu, bài con lặp lại | quy hoạch động | trạng thái đủ thông tin | 041, 052, 057 |
| chọn từng bước | tham lam | lập luận hoán đổi | 042, 056 |
| khoảng chồng nhau | sắp theo đầu/cuối | | 043, 054 |

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): ghép hai cấu trúc cho một bài

Đề (tóm tắt) **692. Top K Frequent Words** (https://leetcode.com/problems/top-k-frequent-words/): k từ xuất hiện nhiều nhất, bằng nhau thì theo bảng chữ cái.

Suy nghĩ thành lời:

1. "Xuất hiện bao nhiêu lần" là tra theo khóa: bảng băm.
2. "k phần tử nhiều nhất" là nhỏ/lớn nhất liên tục: heap cỡ k.
3. Thứ tự có hai tiêu chí ngược chiều: số lần giảm, chữ cái tăng. Dùng khóa `(-count, word)`.

`capstone.py`:

```python
import heapq
from collections import Counter


def top_words(words, k):
    """Most frequent first; ties in alphabetical order."""
    counts = Counter(words)
    return heapq.nsmallest(k, counts, key=lambda word: (-counts[word], word))


if __name__ == "__main__":
    print(top_words("tea coffee tea milk coffee tea".split(), 2))
```

```
['tea', 'coffee']
```

Chi phí O(n + m log k) với m từ khác nhau. Phần lớn bài thật là như thế này: hai ba cấu trúc quen ghép lại, không phải một thuật toán lạ.

## Khuôn mẫu của khóa

`templates.py` gom bảy khuôn mẫu, đã kiểm tra với vét cạn trong `test_templates.py`. Đừng đọc lướt. Che code lại, viết theo tên hàm và câu mô tả, rồi mới so.

```python
# module: one short, tested template per pattern of the course.
import heapq
from collections import defaultdict, deque


def first_true(low, high, is_ok):
    """Binary search: smallest value in [low, high) where is_ok holds, else high."""
    while low < high:
        middle = (low + high) // 2
        if is_ok(middle):
            high = middle
        else:
            low = middle + 1
    return low


def longest_window(items, is_valid):
    """Sliding window: longest run whose counts stay valid."""
    counts, start, best = defaultdict(int), 0, 0
    for end, item in enumerate(items):
        counts[item] += 1
        while not is_valid(counts):
            counts[items[start]] -= 1
            start += 1
        best = max(best, end - start + 1)
    return best


def distances(graph, sources):
    """BFS from one or many sources: fewest edges to each reachable node."""
    distance = dict.fromkeys(sources, 0)
    queue = deque(sources)
    while queue:
        node = queue.popleft()
        for near in graph.get(node, ()):
            if near not in distance:
                distance[near] = distance[node] + 1
                queue.append(near)
    return distance


def cheapest(graph, source):
    """Dijkstra: graph[node] = [(neighbour, cost >= 0), ...]."""
    done, queue = {}, [(0, source)]
    while queue:
        cost, node = heapq.heappop(queue)
        if node in done:
            continue
        done[node] = cost
        for near, extra in graph.get(node, ()):
            heapq.heappush(queue, (cost + extra, near))
    return done


def topological_order(nodes, edges):
    """Kahn: an order where a comes before b for every edge (a, b), or None if there is a cycle."""
    blocked, after = dict.fromkeys(nodes, 0), defaultdict(list)
    for a, b in edges:
        after[a].append(b)
        blocked[b] += 1
    ready = deque(node for node in nodes if blocked[node] == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for near in after[node]:
            blocked[near] -= 1
            if blocked[near] == 0:
                ready.append(near)
    return order if len(order) == len(blocked) else None


def subsets(items):
    """Backtracking: choose, explore, undo."""
    chosen, result = [], []

    def explore(index):
        if index == len(items):
            result.append(chosen.copy())
            return
        explore(index + 1)
        chosen.append(items[index])
        explore(index + 1)
        chosen.pop()

    explore(0)
    return result
```

## Cùng làm (We Do): dạy lại hai con trỏ

Bạn có năm phút để dạy hai con trỏ cho một người vừa học vòng lặp. Ví dụ (`teach_two_pointers.py`) tìm cặp có tổng cho trước trên mảng đã sắp, trường hợp không có đáp án:

```python
def pair_by_brute_force(numbers, target):
    checks = 0
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            checks += 1
            if numbers[i] + numbers[j] == target:
                return checks
    return checks


def pair_from_both_ends(numbers, target):
    left, right, checks = 0, len(numbers) - 1, 0
    while left < right:
        checks += 1
        total = numbers[left] + numbers[right]
        if total == target:
            return checks
        if total < target:
            left += 1
        else:
            right -= 1
    return checks


for size in (10, 100, 1000):
    numbers = list(range(size))
    target = 2 * size
    print(size, "numbers:", pair_by_brute_force(numbers, target), "checks vs", pair_from_both_ends(numbers, target))
```

```
10 numbers: 45 checks vs 9
100 numbers: 4950 checks vs 99
1000 numbers: 499500 checks vs 999
```

Điền lời giảng:

```
Tình huống:       ____
Câu hỏi dự đoán:  1000 số thì cách thử mọi cặp cần khoảng bao nhiêu lần thử?
Con số:           ____
Vì sao bỏ được:   khi tổng nhỏ hơn đích, số bên trái ____
Hiểu lầm cần sửa: ____
Câu kiểm tra:     ____
```

Đáp án tham khảo: hai món hàng vừa đủ tiền thẻ quà tặng; 499 500 so với 999; số bên trái ghép với số **lớn nhất** còn lại vẫn thiếu, nên ghép với ai cũng thiếu, bỏ hẳn được; hiểu lầm là dùng cho mảng chưa sắp; câu kiểm tra: "tổng lớn hơn đích thì bỏ bên nào, vì sao?".

Câu "vì sao bỏ được" chính là bất biến của bài 056, nói bằng lời thường.

## Tự làm (You Do): bốn tuần sau khóa học

1. Viết lại từ trí nhớ bảy khuôn mẫu. Đánh dấu cái nào sai hoặc phải nhìn.
2. Chạy `review_plan.py` để có lịch trộn dạng, mỗi tuần bốn buổi. Mỗi buổi giải một bài mới của pattern đó, viết bốn dòng phân tích của bài 058 trước.
3. Chọn một pattern và dạy cho người khác theo khung ở phần Cùng làm.
4. Tự ra một đề cần ghép hai cấu trúc, viết lời giải và bản vét cạn để so.

```python
import random

PATTERNS = {
    "hash map": 18, "two pointers": 19, "stack": 20, "binary search": 21, "sliding window": 22,
    "linked list": 23, "tree DFS": 24, "heap": 25, "backtracking": 38, "graph": 39,
    "topological sort": 40, "dynamic programming": 41, "greedy": 42, "intervals": 43,
}


def plan(weeks, per_week=4, seed=1):
    """Mixed practice: neighbours differ, and every pattern returns before any appears three times."""
    rng, order = random.Random(seed), []
    while len(order) < weeks * per_week:
        batch = rng.sample(sorted(PATTERNS), len(PATTERNS))
        if order and batch[0] == order[-1]:
            batch.append(batch.pop(0))
        order += batch
    return [order[start:start + per_week] for start in range(0, weeks * per_week, per_week)]


if __name__ == "__main__":
    for week, names in enumerate(plan(4), start=1):
        print(f"week {week}:", ", ".join(f"{name} ({PATTERNS[name]:03d})" for name in names))
```

```
week 1: dynamic programming (041), sliding window (022), binary search (021), greedy (042)
week 2: topological sort (040), intervals (043), linked list (023), graph (039)
week 3: hash map (018), heap (025), tree DFS (024), backtracking (038)
week 4: stack (020), two pointers (019), heap (025), tree DFS (024)
```

Đổi `seed` để có lịch khác. Pattern nào làm sai thì cho nó quay lại sau vài ngày, đừng làm lại ngay lập tức: nhớ lại sau khi đã hơi quên mới giữ được lâu.

# Khác ở Java và Node.js

| Cần | Python | Java | Node.js |
|---|---|---|---|
| mảng động | `list` | `ArrayList` | `Array` |
| bảng băm | `dict`, `Counter` | `HashMap` | `Map` |
| hai đầu | `deque` | `ArrayDeque` | tự cài (`shift` có thể O(n)) |
| heap | `heapq` (nhỏ nhất) | `PriorityQueue` (nhỏ nhất) | tự cài |
| cây có thứ tự | không có sẵn | `TreeMap` | không có sẵn |
| ghi nhớ | `@cache` | mảng hoặc `HashMap` | mảng hoặc `Map` |

# Lỗi hay gặp

```python
from templates import distances, longest_window

roads = {"A": ["B", "C"], "B": ["C"], "C": []}
costs = {("A", "B"): 1, ("B", "C"): 1, ("A", "C"): 10}
print("BFS says C is", distances(roads, ["A"])["C"], "edge away, but that edge costs", costs["A", "C"])
print("distinct letters:", longest_window("abcabb", lambda counts: max(counts.values()) <= 1))
```

```
BFS says C is 1 edge away, but that edge costs 10
distinct letters: 3
```

1. **BFS cho đồ thị có giá**: BFS đếm số cạnh. Đường một cạnh ở đây giá 10, còn đường vòng hai cạnh chỉ giá 2. Dùng `cheapest`.
2. **Nhầm "O(1)" của bảng băm là vô điều kiện**: đó là trung bình, và cần khóa không đổi được. Dùng danh sách làm khóa trong Python sẽ gặp `TypeError`.
3. **Chọn cấu trúc vì quen tay**: hãy bắt đầu từ thao tác lặp lại nhiều nhất trong bài, rồi tra cột đầu của bảng.
4. **Kết thúc khóa bằng cách đọc lại**: đọc lại cho cảm giác đã thuộc. Viết từ trí nhớ mới cho biết đã thuộc hay chưa.

# Tóm tắt

- Chọn cấu trúc theo thao tác cần nhanh; chọn pattern theo điều kiện của nó.
- Bài khó thường là hai cấu trúc quen ghép lại.
- Ôn bằng cách viết lại từ trí nhớ, trộn dạng, giãn ngày.
- Dạy được một pattern gồm cả lý do nó đúng thì mới là nắm chắc.

Đây là bài cuối của `dsa/core`. Từ đây, mỗi tuần vài bài trộn dạng là đủ giữ kỹ năng; các track khác sẽ dùng lại bảng băm, cây và hàng đợi mà bạn vừa tự cài.
