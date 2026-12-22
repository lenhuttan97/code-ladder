---
title: "Heap nâng cao: top-k, lập lịch và trộn luồng"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/025-heap
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/k-closest-points-to-origin/
  - https://leetcode.com/problems/kth-largest-element-in-an-array/
  - https://leetcode.com/problems/task-scheduler/
  - https://leetcode.com/problems/design-twitter/
  - https://docs.python.org/3/library/heapq.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giữ `k` phần tử tốt nhất bằng heap kích thước `k`, và chọn đúng min-heap hay max-heap.
2. Mô phỏng lập lịch có thời gian chờ bằng hai heap.
3. Trộn nhiều danh sách đã sắp mà chỉ giữ một phần tử của mỗi danh sách trong heap.
4. So sánh heap với sắp xếp và với xô tần suất để chọn cách phù hợp.

# Giải thích

Bài 025 dùng heap để lấy phần tử nhỏ nhất hoặc lớn nhất hết lần này tới lần khác. Ba mẫu dưới đây dùng lại đúng
thao tác đó.

## Mẫu 1: giữ `k` phần tử, đuổi kẻ yếu nhất

Muốn giữ `k` số **lớn** nhất, mỗi lần thừa phải bỏ số **nhỏ** nhất trong nhóm đang giữ. Vậy cần lấy ra số nhỏ
nhất thật nhanh, tức là **min-heap**. Nghe ngược, nhưng đỉnh heap là "người sắp bị loại", không phải "người giỏi
nhất".

Mỗi phần tử tốn O(log k) thay vì O(log n), và chỉ cần nhớ `k` phần tử. Cách này dùng được cả khi dữ liệu đến liên
tục và không biết khi nào hết.

## Mẫu 2: hai heap cho "sẵn sàng" và "đang chờ"

Một heap giữ việc làm được ngay, xếp theo độ ưu tiên. Heap kia giữ việc phải chờ, xếp theo thời điểm hết chờ. Thời
gian trôi tới đâu thì chuyển việc từ heap chờ sang heap sẵn sàng tới đó.

## Mẫu 3: trộn `k` danh sách đã sắp

Phần tử nhỏ nhất còn lại chắc chắn là **đầu** của một trong `k` danh sách. Heap chỉ cần chứa `k` phần tử đầu đó.
Lấy ra một phần tử thì đưa phần tử kế tiếp của cùng danh sách vào.

## Heap của Python

`heapq` chỉ có min-heap ở mọi phiên bản; Python 3.14 mới thêm các hàm `heappush_max`, `heappop_max`. Cách chạy
được trên mọi phiên bản là đẩy vào số đối. Phần tử là tuple thì so lần lượt từng thành phần.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 973. K Closest Points to Origin

Đề (tóm tắt): tìm `k` điểm gần gốc tọa độ nhất, thứ tự nào cũng được. Đề gốc: https://leetcode.com/problems/k-closest-points-to-origin/

Giữ `k` điểm **gần** nhất, nên cần đuổi điểm **xa** nhất: max-heap theo khoảng cách, tức min-heap theo khoảng cách
đổi dấu. Không cần căn bậc hai, vì `x² + y²` cho cùng thứ tự.

```python
def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    heap: list[tuple[int, int, int]] = []
    for x, y in points:
        heapq.heappush(heap, (-(x * x + y * y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]
```

Thời gian O(n log k), bộ nhớ O(k). Sắp xếp cả mảng thì ngắn hơn và đủ tốt khi `n` nhỏ.

### 621. Task Scheduler

Đề (tóm tắt): mỗi việc mất 1 đơn vị thời gian; hai việc **cùng loại** phải cách nhau ít nhất `cooldown` đơn vị.
Tính thời gian ít nhất để xong hết. Đề gốc: https://leetcode.com/problems/task-scheduler/

Trực giác: loại còn nhiều nhất là loại dễ gây kẹt nhất, nên làm nó trước mỗi khi có thể.

```python
def least_interval(tasks: list[str], cooldown: int) -> int:
    ready = [-amount for amount in Counter(tasks).values()]
    heapq.heapify(ready)
    waiting: list[tuple[int, int]] = []
    time = 0
    while ready or waiting:
        if not ready:
            time = waiting[0][0]
        while waiting and waiting[0][0] <= time:
            heapq.heappush(ready, heapq.heappop(waiting)[1])
        remaining = heapq.heappop(ready) + 1
        if remaining < 0:
            heapq.heappush(waiting, (time + cooldown + 1, remaining))
        time += 1
    return time
```

Theo dõi `A A A B`, `cooldown = 2`: `A` lúc 0, `B` lúc 1, rỗi lúc 2, `A` lúc 3, rỗi lúc 4 và 5, `A` lúc 6. Tổng 7.
Khi không có việc nào sẵn sàng, `time` nhảy thẳng tới lúc việc sớm nhất hết chờ, thay vì tăng từng đơn vị.

## Cùng làm (We Do): 215. Kth Largest Element in an Array

Đề (tóm tắt): tìm số lớn thứ `k`, không cần sắp hết mảng. Đề gốc: https://leetcode.com/problems/kth-largest-element-in-an-array/

```python
heap = []
for value in nums:
    heapq.heappush(heap, ____)
    if len(heap) > ____:
        heapq.heappop(heap)
return ____
```

Gợi ý: sau vòng lặp, heap giữ `k` số lớn nhất. Số lớn thứ `k` là số nào trong nhóm đó?

Đáp án:

```python
def find_kth_largest(nums: list[int], k: int) -> int:
    heap: list[int] = []
    for value in nums:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```

## Tự làm (You Do)

1. `merge_sorted(lists)`: trộn nhiều danh sách đã sắp. Vì sao tuple trong heap cần có chỉ số danh sách?
2. **355. Design Twitter** (https://leetcode.com/problems/design-twitter/): đăng bài, theo dõi, bỏ theo dõi, và lấy 10 bài mới nhất từ những người mình
   theo dõi và chính mình. Gợi ý: mỗi người là một danh sách đã sắp theo thời gian, nên đây là mẫu 3.

Lời giải:

```python
def merge_sorted(lists: list[list[int]]) -> list[int]:
    heap = [(items[0], i, 0) for i, items in enumerate(lists) if items]
    heapq.heapify(heap)
    result = []
    while heap:
        value, i, j = heapq.heappop(heap)
        result.append(value)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return result


class Twitter:
    FEED_SIZE = 10

    def __init__(self) -> None:
        self._clock = count()
        self._tweets: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)
        self._following: defaultdict[int, set[int]] = defaultdict(set)

    def post_tweet(self, user_id: int, tweet_id: int) -> None:
        self._tweets[user_id].append((-next(self._clock), tweet_id))

    def get_news_feed(self, user_id: int) -> list[int]:
        authors = self._following[user_id] | {user_id}
        timelines = [reversed(self._tweets[author]) for author in authors if author in self._tweets]
        newest_first = heapq.merge(*timelines)
        return [tweet_id for _, tweet_id in islice(newest_first, self.FEED_SIZE)]

    def follow(self, follower_id: int, followee_id: int) -> None:
        self._following[follower_id].add(followee_id)

    def unfollow(self, follower_id: int, followee_id: int) -> None:
        self._following[follower_id].discard(followee_id)
```

`heapq.merge` là mẫu 3 có sẵn trong thư viện chuẩn. Nó trả về từng phần tử khi cần, nên `islice` lấy 10 bài là
dừng, không trộn hết lịch sử. Thời điểm lưu dạng số âm để bài mới nhất đứng đầu.

# Khác ở Java và Node.js

**Java**: `PriorityQueue` là min-heap; max-heap là `new PriorityQueue<>(Comparator.reverseOrder())`. Đừng viết
`(a, b) -> a - b` khi số có thể lớn hoặc âm: phép trừ tràn. Dùng `Integer.compare`.

**Node.js**: không có heap trong thư viện chuẩn. LeetCode cho dùng sẵn một thư viện `PriorityQueue`; ở nơi khác phải
tự cài như bài 016.

# Lỗi hay gặp

```
heap is not sorted: [1, 2, 4, 5, 3]
wrong side kept: [1, 2] expected [4, 5]
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

1. **Tưởng heap là mảng đã sắp.** Chỉ `heap[0]` được bảo đảm. Duyệt heap bằng `for` không cho thứ tự tăng dần.
2. **Chọn nhầm phía** (`k_largest_wrong_side`): dùng max-heap để giữ số lớn thì mỗi lần thừa lại đuổi số lớn nhất,
   còn lại các số nhỏ nhất.
3. **Hai phần tử bằng nhau ở khóa đầu.** Python so tiếp thành phần thứ hai, và `dict` không so được. Sửa: chèn một số
   thứ tự vào giữa: `(priority, next(counter), task)`.

# Tóm tắt

- Giữ `k` lớn nhất bằng min-heap, giữ `k` nhỏ nhất bằng max-heap; đỉnh là người sắp bị loại.
- Lập lịch: một heap sẵn sàng, một heap đang chờ.
- Trộn `k` danh sách: heap chỉ chứa phần tử đầu của mỗi danh sách, O(N log k).
- Trong tuple, thêm số thứ tự để không bao giờ phải so tới dữ liệu.

Bài tiếp theo: `038-backtracking`, thử mọi lựa chọn có hệ thống và bỏ sớm nhánh sai.
