---
title: "Khoảng (Hard): sắp cả câu hỏi rồi quét một lượt"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/043-intervals
  - tracks/dsa/core/L2-mid/037-heap-ii
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/minimum-interval-to-include-each-query/
  - https://leetcode.com/problems/number-of-flowers-in-full-bloom/
  - https://leetcode.com/problems/employee-free-time/
  - https://leetcode.com/problems/the-skyline-problem/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích xử lý truy vấn **offline**: đổi thứ tự câu hỏi mà vẫn trả lời đúng chỗ.
2. Kết hợp sắp xếp và heap để tìm khoảng nhỏ nhất chứa mỗi điểm.
3. Dùng **xóa lười** trong heap, và nói khi nào nó an toàn.
4. Chọn khóa của heap theo câu hỏi, không theo thói quen.

# Giải thích

Bài 043 xử lý một danh sách khoảng. Ở đây có thêm danh sách **câu hỏi**. Trả lời riêng từng câu tốn O(số khoảng × số câu).

## Xử lý offline

Nếu biết trước mọi câu hỏi, ta được phép trả lời theo thứ tự tiện nhất, miễn là ghi kết quả về đúng chỗ. Sắp câu hỏi tăng dần thì đường quét chỉ đi một chiều: khoảng nào đã mở thì không phải xét lại.

Ngược lại, **online** là phải trả lời ngay khi câu hỏi tới. Khi đó cách này không dùng được.

## Xóa lười

Heap chỉ lấy ra được phần tử ở đỉnh. Khoảng hết hạn nằm sâu bên trong thì cứ để đó. Chỉ khi nó lên tới đỉnh ta mới kiểm tra và bỏ. An toàn, vì câu hỏi sau lớn hơn: khoảng đã hết hạn thì hết hạn mãi mãi.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do): 1851. Minimum Interval to Include Each Query

Đề (tóm tắt): với mỗi số trong danh sách câu hỏi, tìm độ dài khoảng ngắn nhất chứa nó, hoặc -1. Đề gốc: https://leetcode.com/problems/minimum-interval-to-include-each-query/

```python
def min_interval(intervals: list[list[int]], queries: list[int]) -> list[int]:
    waiting = sorted(intervals)
    answers = {}
    active: list[tuple[int, int]] = []
    opened = 0
    for query in sorted(set(queries)):
        while opened < len(waiting) and waiting[opened][0] <= query:
            start, end = waiting[opened]
            heapq.heappush(active, (end - start + 1, end))
            opened += 1
        while active and active[0][1] < query:
            heapq.heappop(active)
        answers[query] = active[0][0] if active else -1
    return [answers[query] for query in queries]
```

Từng câu hỏi, theo thứ tự tăng dần:

1. Đưa vào heap mọi khoảng đã bắt đầu.
2. Bỏ khoảng ở đỉnh nếu nó đã kết thúc.
3. Đỉnh là khoảng ngắn nhất còn chứa câu hỏi.

Với khoảng `[1, 6]`, `[5, 7]` và câu hỏi `[7, 1, 5]`:

| Câu hỏi | Vào heap | Bỏ | Đỉnh (độ dài, cuối) | Trả lời |
|---|---|---|---|---|
| 1 | (6, 6) | | (6, 6) | 6 |
| 5 | (3, 7) | | (3, 7) | 3 |
| 7 | | | (3, 7) | 3 |

Ở câu hỏi 7, khoảng (6, 6) đã hết hạn nhưng nằm dưới đỉnh nên chưa cần bỏ. Kết quả trả về đúng thứ tự ban đầu: `[3, 6, 3]`.

Heap sắp theo **độ dài**, vì đề hỏi khoảng ngắn nhất. Ngày kết thúc chỉ đi kèm để kiểm tra hạn. Chi phí O((n + q) log(n + q)).

## Cùng làm (We Do): đếm khoảng đang mở

Đề (tóm tắt), cùng dạng với bài **2251. Number of Flowers in Full Bloom** (https://leetcode.com/problems/number-of-flowers-in-full-bloom/): với mỗi thời điểm, có bao nhiêu khoảng chứa nó? Hai đầu đều tính.

```python
starts = sorted(start for start, _ in intervals)
ends = sorted(end for _, end in intervals)
for query in sorted(set(queries)):
    while opened < len(starts) and starts[opened] ____ query:
        opened += 1
    while closed < len(ends) and ends[closed] ____ query:
        closed += 1
    answers[query] = ____
```

Gợi ý: có cần biết khoảng **nào** đang mở không, hay chỉ cần số lượng? Khoảng kết thúc đúng lúc `query` thì còn tính không?

Đáp án:

```python
def count_active(intervals: list[list[int]], queries: list[int]) -> list[int]:
    starts = sorted(start for start, _ in intervals)
    ends = sorted(end for _, end in intervals)
    answers = {}
    opened = closed = 0
    for query in sorted(set(queries)):
        while opened < len(starts) and starts[opened] <= query:
            opened += 1
        while closed < len(ends) and ends[closed] < query:
            closed += 1
        answers[query] = opened - closed
    return [answers[query] for query in queries]
```

Chỉ cần đếm nên không cần heap. Sắp riêng đầu và cuối làm mất cặp, nhưng số lượng vẫn đúng.

## Tự làm (You Do)

1. **759. Employee Free Time** (https://leetcode.com/problems/employee-free-time/, cần Premium): tìm các khoảng trống chung của mọi nhân viên. Bài này gần với bài nào ở 043?
2. **218. The Skyline Problem** (https://leetcode.com/problems/the-skyline-problem/): các tòa nhà `[trái, phải, cao]`, vẽ đường viền của cả thành phố. Khóa của heap là gì?

Lời giải:

```python
def employee_free_time(schedules: list[list[list[int]]]) -> list[list[int]]:
    free = []
    busy_until = None
    for start, end in sorted(shift for schedule in schedules for shift in schedule):
        if busy_until is not None and start > busy_until:
            free.append([busy_until, start])
        busy_until = end if busy_until is None else max(busy_until, end)
    return free


def skyline(buildings: list[list[int]]) -> list[list[int]]:
    waiting = sorted(buildings)
    active: list[tuple[int, int]] = []
    result: list[list[int]] = []
    opened = 0
    for x in sorted({edge for left, right, _ in buildings for edge in (left, right)}):
        while opened < len(waiting) and waiting[opened][0] <= x:
            _, right, height = waiting[opened]
            heapq.heappush(active, (-height, right))
            opened += 1
        while active and active[0][1] <= x:
            heapq.heappop(active)
        height = -active[0][0] if active else 0
        if not result or result[-1][1] != height:
            result.append([x, height])
    return result
```

Bài 1 là gộp khoảng, chỉ ghi lại chỗ hở. Bài 2 cùng khuôn với 1851: điểm cần hỏi là các cạnh nhà, heap theo chiều cao, xóa lười theo cạnh phải. Tòa nhà không còn tính tại đúng cạnh phải của nó, nên dùng `<=`.

# Khác ở Java và Node.js

**Java**: sắp chỉ số câu hỏi cần `Integer[]`, vì `Arrays.sort` với hàm so sánh không nhận `int[]`. Hoặc dùng `Map<Integer, Integer>` như bản Python. So sánh bằng `Integer.compare(a[0], b[0])`, không dùng phép trừ.

**Node.js**: `queries.sort()` sắp theo chuỗi và **sửa luôn** mảng gốc, làm mất thứ tự ban đầu. Viết `[...queries].sort((a, b) => a - b)`. Heap phải tự cài.

# Lỗi hay gặp

```
heap by end: [6] expected [3]
sorted answers: [6, 3] expected [3, 6]
```

1. **Sắp heap theo ngày kết thúc** (`heap_by_end`): quen tay từ bài phòng họp ở 043. Đỉnh khi đó là khoảng sắp hết hạn, không phải khoảng ngắn nhất.
2. **Trả kết quả theo thứ tự đã sắp** (`answers_in_sorted_order`): số đúng nhưng sai chỗ. Lưu theo giá trị câu hỏi hoặc theo chỉ số gốc.
3. **Nhầm khoảng đóng với nửa mở**: bài 1851 tính cả hai đầu nên bỏ khi `end < query`; bài 218 thì bỏ khi `right <= x`. Đọc kỹ đề ở điểm này.

# Tóm tắt

- Biết trước mọi câu hỏi thì sắp chúng lại, quét một chiều, rồi trả về đúng chỗ.
- Khóa của heap là thứ đề hỏi; hạn dùng chỉ đi kèm.
- Xóa lười an toàn khi hết hạn rồi thì không bao giờ có hiệu lực lại.
- Chỉ cần đếm thì hai mảng đã sắp là đủ.

Bài tiếp theo: `055-amortized-analysis`, vì sao thao tác đôi khi chậm vẫn được coi là nhanh.
