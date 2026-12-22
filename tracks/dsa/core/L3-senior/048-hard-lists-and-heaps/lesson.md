---
title: "List và heap (Hard): trộn k danh sách, median của luồng"
track: dsa/core
level: L3
prereqs:
  - tracks/dsa/core/L2-mid/034-linked-list-ii
  - tracks/dsa/core/L2-mid/037-heap-ii
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/merge-k-sorted-lists/
  - https://leetcode.com/problems/find-median-from-data-stream/
  - https://leetcode.com/problems/reverse-nodes-in-k-group/
  - https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/
  - https://docs.python.org/3/library/heapq.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Trộn k danh sách liên kết bằng heap mà không gặp lỗi so sánh nút.
2. Giữ median của một luồng số bằng hai heap.
3. Đảo từng nhóm k nút và nối lại đúng cả hai đầu.
4. So sánh trộn bằng heap với trộn từng cặp về thời gian và bộ nhớ.

# Giải thích

Bài 034 đảo và nối danh sách; bài 037 trộn các mảng bằng heap. Ở đây ta ghép hai thứ đó.

## Heap chỉ cần k phần tử

Trộn k danh sách đã sắp: phần tử nhỏ nhất tiếp theo chắc chắn nằm trong k phần tử **đầu** của các danh sách. Heap giữ đúng k phần tử đó. Với tổng N nút, chi
phí là O(N log k).

## Hai heap ôm lấy median

Chia các số đã thấy thành nửa nhỏ và nửa lớn:

- `low`: nửa nhỏ, cần lấy nhanh số **lớn nhất**;
- `high`: nửa lớn, cần lấy nhanh số **nhỏ nhất**.

Hai số đó đứng ngay hai bên điểm giữa. Phải giữ hai điều kiện: mọi số trong `low` không lớn hơn số nào trong `high`, và `low` có số phần tử bằng hoặc hơn `high` đúng
một.

## Đảo theo nhóm cần nhớ bốn chỗ

Với mỗi nhóm: nút **trước** nhóm, nút **đầu**, nút **cuối**, nút **sau** nhóm. Sau khi đảo, đầu và cuối đổi vai. Quên một trong bốn thì danh sách đứt hoặc thành vòng.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay. Các đoạn sai ở mục
Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`. `solutions.py` cũng có `ListNode`, `from_values` và `to_values` để đổi qua lại giữa danh sách và mảng.

## Ví dụ mẫu (I Do)

### 23. Merge k Sorted Lists

Đề (tóm tắt): trộn k danh sách liên kết đã sắp thành một. Đề gốc: https://leetcode.com/problems/merge-k-sorted-lists/

```python
def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    heap = [(node.value, index, node) for index, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, index, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.value, index, node.next))
    return dummy.next
```

- Bộ ba `(giá trị, số thứ tự danh sách, nút)`: khi hai giá trị bằng nhau, Python so tiếp số thứ tự. Hai danh sách khác nhau có số khác nhau, nên không bao giờ phải so
  hai nút.
- `dummy` là nút giả của bài 034, để không cần xét riêng nút đầu tiên.
- Không tạo nút mới, chỉ nối lại nút cũ. Bộ nhớ thêm là O(k).

### 295. Find Median from Data Stream

Đề (tóm tắt): nhận từng số một, và trả về median bất cứ lúc nào. Đề gốc: https://leetcode.com/problems/find-median-from-data-stream/

```python
class MedianFinder:
    def __init__(self) -> None:
        self._low: list[int] = []
        self._high: list[int] = []

    def add(self, value: int) -> None:
        heapq.heappush(self._low, -value)
        heapq.heappush(self._high, -heapq.heappop(self._low))
        if len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def median(self) -> float:
        if len(self._low) > len(self._high):
            return -self._low[0]
        return (self._high[0] - self._low[0]) / 2
```

`low` lưu số âm vì `heapq` chỉ có heap nhỏ nhất. Hàm `add` có ba bước, thứ tự này giữ cả hai điều kiện:

1. Đưa số mới vào `low`.
2. Chuyển số lớn nhất của `low` sang `high`. Sau bước này, thứ tự giữa hai nửa luôn đúng.
3. Nếu `high` nhiều hơn thì chuyển số nhỏ nhất về `low`.

Thêm vào 5, 1, 9: `low` có 1 và 5, `high` có 9, median là 5. `add` tốn O(log n), `median` tốn O(1). Sắp lại sau mỗi lần thêm thì tốn hơn nhiều.

## Cùng làm (We Do): 25. Reverse Nodes in k-Group

Đề (tóm tắt): đảo từng nhóm k nút; nhóm cuối không đủ k thì giữ nguyên. Đề gốc: https://leetcode.com/problems/reverse-nodes-in-k-group/

```python
first, after = before.next, last.next
previous, node = ____, first
while node is not ____:
    node.next, previous, node = previous, node, node.next
before.next = ____
before = ____
```

Gợi ý: sau khi đảo, nút đầu cũ phải trỏ tới đâu? Nút nào đứng ngay trước nhóm tiếp theo?

Đáp án:

```python
def reverse_k_group(head: ListNode | None, k: int) -> ListNode | None:
    dummy = ListNode(next=head)
    before = dummy
    while True:
        last = before
        for _ in range(k):
            last = last.next
            if last is None:
                return dummy.next
        first, after = before.next, last.next
        previous, node = after, first
        while node is not after:
            node.next, previous, node = previous, node, node.next
        before.next = last
        before = first
```

`previous` bắt đầu bằng `after`, nên nút đầu cũ được nối vào phần còn lại ngay trong lần lặp đầu. Vòng `for` đi trước k bước để kiểm tra đủ nút **trước khi** đảo; thiếu
thì trả về luôn. O(n) thời gian, O(1) bộ nhớ.

## Tự làm (You Do)

1. `merge_k_by_pairs(lists)`: giải lại bài 23 bằng cách trộn từng cặp cho tới khi còn một. Có bao nhiêu vòng?
2. **632. Smallest Range Covering Elements from K Lists** (https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/): tìm khoảng ngắn nhất chứa ít nhất
   một số của mỗi mảng. Heap cho số nhỏ nhất; còn số lớn nhất thì giữ bằng gì?

Lời giải:

```python
def merge_k_by_pairs(lists: list[ListNode | None]) -> ListNode | None:
    while len(lists) > 1:
        lists = [merge_k_lists(lists[i:i + 2]) for i in range(0, len(lists), 2)]
    return lists[0] if lists else None


def smallest_range(lists: list[list[int]]) -> list[int]:
    heap = [(values[0], index, 0) for index, values in enumerate(lists)]
    heapq.heapify(heap)
    largest = max(values[0] for values in lists)
    best = [heap[0][0], largest]
    while True:
        smallest, index, position = heap[0]
        if largest - smallest < best[1] - best[0]:
            best = [smallest, largest]
        if position + 1 == len(lists[index]):
            return best
        following = lists[index][position + 1]
        largest = max(largest, following)
        heapq.heapreplace(heap, (following, index, position + 1))
```

Bài 1 có khoảng log₂ k vòng, mỗi vòng đi qua N nút, nên cũng là O(N log k). Bài 2: muốn khoảng ngắn hơn thì chỉ có thể nâng số nhỏ nhất. Mảng của nó hết số thì
dừng.

# Khác ở Java và Node.js

**Java**: `new PriorityQueue<>(Comparator.comparingInt((ListNode n) -> n.val))`. Có hàm so sánh nên không cần số thứ tự. Tránh viết `(a, b) -> a.val - b.val` vì
phép trừ có thể tràn. Heap lớn nhất: `new PriorityQueue<>(Comparator.reverseOrder())`.

**Node.js**: không có heap sẵn. Với bài 23, `merge_k_by_pairs` không cần heap nên dễ viết hơn nhiều mà vẫn O(N log k). Bài 295 thì phải tự cài heap.

# Lỗi hay gặp

```
TypeError: '<' not supported between instances of 'ListNode' and 'ListNode'
no exchange: 9 expected 5
short last group: [3, 2, 1, 5, 4] expected [3, 2, 1, 4, 5]
```

1. **Đưa `(giá trị, nút)` vào heap** (`heap_of_nodes`): chạy tốt cho tới khi hai giá trị bằng nhau. Test thiếu giá trị trùng sẽ không lộ lỗi này. Thêm số thứ tự vào giữa.
2. **Chỉ cân số lượng hai heap** (`MedianWithoutExchange`): 9 được đưa thẳng vào `low`, đứng nhầm nửa. Số mới phải đi qua nửa kia trước.
3. **Đảo luôn nhóm cuối bị thiếu** (`reverse_every_group`): phải đếm đủ k nút trước khi đảo.

# Tóm tắt

- Trộn k danh sách: heap k phần tử, O(N log k), kèm số thứ tự để phá thế hòa.
- Median của luồng: hai heap quay lưng vào nhau, số mới luôn đi qua cả hai.
- Đảo theo nhóm: kiểm tra đủ k nút, đảo, nối hai đầu, rồi dời `before`.
- Trộn từng cặp có cùng độ phức tạp và không cần heap.

Bài tiếp theo: `049-hard-trees-and-tries`, khi hàm đệ quy trả về một thứ và ghi lại một thứ khác.
