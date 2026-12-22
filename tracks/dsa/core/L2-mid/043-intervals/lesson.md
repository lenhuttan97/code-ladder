---
title: "Khoảng thời gian: sắp xếp rồi quét một lượt"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L2-mid/042-greedy
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/insert-interval/
  - https://leetcode.com/problems/merge-intervals/
  - https://leetcode.com/problems/non-overlapping-intervals/
  - https://leetcode.com/problems/meeting-rooms/
  - https://leetcode.com/problems/meeting-rooms-ii/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết đúng điều kiện hai khoảng chồng lấn, kể cả khi chúng chỉ chạm nhau.
2. Chọn sắp theo điểm đầu hay điểm cuối, và giải thích lựa chọn đó.
3. Gộp, chèn và loại bỏ khoảng trong O(n log n).
4. Đếm số khoảng chồng nhau nhiều nhất bằng cách quét các mốc sự kiện.

# Giải thích

Bài 042 lập luận trên dãy số. Khoảng `[đầu, cuối]` xuất hiện trong lịch họp, đặt phòng, dải IP. Dữ liệu lộn xộn thì mỗi khoảng phải
so với mọi khoảng khác, O(n²). Sắp xếp xong thì chỉ cần so với khoảng **ngay trước**.

## Hai khoảng có chồng lấn không?

Dễ nghĩ hơn khi hỏi ngược lại: chúng **rời nhau** khi một khoảng kết thúc trước khi khoảng kia bắt đầu. Chồng lấn là phủ định của điều
đó:

```text
chồng lấn  ⇔  a.đầu < b.cuối  và  b.đầu < a.cuối
```

Dấu `<` hay `<=` tùy đề: cuộc họp 9–10 và 10–11 **không** đụng nhau, còn khi gộp khoảng thì `[1, 4]` và `[4, 5]` được gộp. Đọc đề và ghi
rõ quy ước này trước khi viết code.

## Sắp theo đầu hay theo cuối?

| Việc | Sắp theo | Vì sao |
|---|---|---|
| gộp, chèn | điểm đầu | các khoảng có thể gộp với nhau đứng liền nhau |
| giữ được nhiều khoảng nhất | điểm **cuối** | khoảng kết thúc sớm nhất chừa lại nhiều chỗ nhất |
| đếm số khoảng cùng lúc | mọi mốc, đầu và cuối | mỗi mốc làm số đếm tăng hoặc giảm 1 |

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 56. Merge Intervals

Đề (tóm tắt): gộp mọi khoảng chồng lấn hoặc chạm nhau. Đề gốc: https://leetcode.com/problems/merge-intervals/

```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    merged: list[list[int]] = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

- Sau khi sắp theo điểm đầu, khoảng mới chỉ có thể chạm khoảng **cuối cùng** trong `merged`.
- `max` là cần thiết: khoảng mới có thể nằm lọt trong khoảng cũ.
- Tạo danh sách mới `[start, end]` để không sửa dữ liệu của nơi gọi.

Theo dõi `[[1, 4], [6, 8], [3, 5]]`: sắp thành `[1, 4], [3, 5], [6, 8]`; `[3, 5]` chạm `[1, 4]` thành `[1, 5]`; `[6, 8]` đứng riêng.

### 435. Non-overlapping Intervals

Đề (tóm tắt): bỏ ít khoảng nhất để phần còn lại không chồng nhau (chạm nhau thì được). Đề gốc: https://leetcode.com/problems/non-overlapping-intervals/

Bỏ ít nhất nghĩa là **giữ nhiều nhất**. Trong các khoảng có thể chọn đầu tiên, khoảng kết thúc sớm nhất là lựa chọn an toàn: thay khoảng đầu
tiên của một lời giải tối ưu bằng nó thì phần sau vẫn hợp lệ. Đó là lập luận đổi chỗ của bài 042.

```python
def erase_overlap(intervals: list[list[int]]) -> int:
    kept = 0
    last_end = float("-inf")
    for start, end in sorted(intervals, key=lambda interval: interval[1]):
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept
```

## Cùng làm (We Do): 253. Meeting Rooms II

Đề (tóm tắt, Premium): cần ít nhất mấy phòng cho mọi cuộc họp? Đề gốc: https://leetcode.com/problems/meeting-rooms-ii/

Số phòng cần bằng số cuộc họp diễn ra **cùng lúc** nhiều nhất. Biến mỗi cuộc họp thành hai sự kiện:

```python
events = [(start, ____) for start, _ in meetings] + [(end, ____) for _, end in meetings]
rooms = busiest = 0
for _, change in ____(events):
    rooms += change
    busiest = ____
return busiest
```

Gợi ý: họp 9–10 và 10–11 dùng chung được một phòng. Lúc 10 giờ, sự kiện nào phải được xử lý trước? `sorted` so tuple thế nào?

Đáp án:

```python
def min_meeting_rooms(meetings: list[list[int]]) -> int:
    events = [(start, 1) for start, _ in meetings] + [(end, -1) for _, end in meetings]
    rooms = busiest = 0
    for _, change in sorted(events):
        rooms += change
        busiest = max(busiest, rooms)
    return busiest
```

`(10, -1)` đứng trước `(10, 1)`, nên phòng được trả trước khi có người mượn. Một cách khác là min-heap chứa giờ kết thúc của các phòng đang
dùng.

## Tự làm (You Do)

1. **252. Meeting Rooms** (Premium, https://leetcode.com/problems/meeting-rooms/): một người có dự được hết các cuộc họp không?
2. **57. Insert Interval** (https://leetcode.com/problems/insert-interval/): chèn một khoảng vào danh sách đã sắp và không chồng nhau, trong O(n). Chia danh sách thành ba phần nào?
3. Tính tổng thời gian có **ít nhất một** cuộc họp diễn ra. Dùng lại hàm nào?

Lời giải bài 1 và 2:

```python
def can_attend_all(meetings: list[list[int]]) -> bool:
    meetings = sorted(meetings)
    return all(current[0] >= previous[1] for previous, current in zip(meetings, meetings[1:]))


def insert(intervals: list[list[int]], new: list[int]) -> list[list[int]]:
    """intervals are sorted and do not overlap."""
    start, end = new
    before = [interval for interval in intervals if interval[1] < start]
    after = [interval for interval in intervals if interval[0] > end]
    touching = intervals[len(before):len(intervals) - len(after)]
    if touching:
        start = min(start, touching[0][0])
        end = max(end, touching[-1][1])
    return [*before, [start, end], *after]
```

Bài 3: gọi `merge`, rồi cộng `end - start`.

# Khác ở Java và Node.js

**Java**: `Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]))`. Đừng dùng `(a, b) -> a[0] - b[0]` vì có thể tràn. Kết quả là
`list.toArray(new int[0][])`.

**Node.js**: `sort((a, b) => a[0] - b[0])`; với mảng sự kiện phải so cả thành phần thứ hai: `a[0] - b[0] || a[1] - b[1]`. Không có hàm so sánh thì
`[10, 11]` bị xếp trước `[9, 10]`, vì so theo chuỗi.

# Lỗi hay gặp

```
no max: [[1, 3]] | correct: [[1, 9]]
sort by start: 2 | correct: 1
back-to-back meetings need 2 rooms? expected 1
```

1. **Quên `max` khi gộp** (`merge_without_max`): khoảng nhỏ nằm trong khoảng lớn làm khoảng lớn bị **ngắn lại**.
2. **Sắp theo điểm đầu khi cần giữ nhiều nhất** (`erase_sorted_by_start`): khoảng dài bắt đầu sớm nhất chiếm hết chỗ của các khoảng ngắn.
3. **Xử lý bắt đầu trước kết thúc ở cùng một mốc** (`rooms_start_before_end`): hai cuộc họp nối tiếp bị tính cần hai phòng.

# Tóm tắt

- Chồng lấn khi mỗi khoảng bắt đầu trước lúc khoảng kia kết thúc.
- Gộp và chèn: sắp theo điểm đầu. Giữ nhiều nhất: sắp theo điểm cuối.
- Nhiều nhất cùng lúc: quét các mốc, +1 khi bắt đầu, -1 khi kết thúc.
- Quy ước "chạm nhau có tính không" quyết định dấu so sánh và thứ tự sự kiện.

Bài tiếp theo: `044-math-and-matrix`, đi trong ma trận và nhân nhanh.
