---
title: "Danh sách liên kết nâng cao: nút giả, hai nhịp, và LRU cache"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/023-linked-list
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/reorder-list/
  - https://leetcode.com/problems/remove-nth-node-from-end-of-list/
  - https://leetcode.com/problems/copy-list-with-random-pointer/
  - https://leetcode.com/problems/add-two-numbers/
  - https://leetcode.com/problems/find-the-duplicate-number/
  - https://leetcode.com/problems/lru-cache/
  - https://docs.python.org/3/library/collections.html#collections.OrderedDict
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng nút giả để khỏi viết riêng trường hợp xóa hay thêm ở đầu danh sách.
2. Tìm vị trí từ cuối và điểm giữa trong một lượt duyệt.
3. Tách bài khó thành các thao tác nhỏ đã biết: cắt, đảo, trộn.
4. Cài LRU cache với `get` và `put` đều O(1), giải thích vì sao cần cả bảng băm lẫn danh sách đôi.

# Giải thích

Bài 023 đảo, nối và phát hiện vòng. Các bài Medium ghép những thao tác đó lại, và phần lớn lỗi đến từ hai
nguồn: trường hợp đặc biệt ở đầu danh sách, và mất dấu một nút khi đổi `next`.

## Nút giả

**Nút giả** (dummy node) đứng trước nút đầu tiên. Nhờ nó, nút nào cũng có nút đứng trước, kể cả nút đầu, nên
xóa nút đầu giống hệt xóa nút giữa. Cuối cùng trả về `dummy.next`.

## Hai con trỏ lệch nhịp

- Cách nhau đúng `n` bước: khi con trước tới cuối thì con sau ở vị trí thứ `n` từ cuối.
- Con nhanh đi gấp đôi con chậm: khi con nhanh tới cuối thì con chậm ở giữa.

## Hai cấu trúc bù cho nhau

Bảng băm tìm nhanh nhưng không nhớ thứ tự sử dụng. Danh sách liên kết đôi giữ thứ tự và gỡ một nút ra trong
O(1), nhưng tìm thì chậm. Để bảng băm trỏ thẳng **vào nút**, ta có cả hai.

# Ví dụ

## Ví dụ mẫu (I Do)

### 19. Remove Nth Node From End of List

Đề (tóm tắt): xóa nút thứ `n` tính từ cuối, chỉ duyệt một lượt. Đề gốc: https://leetcode.com/problems/remove-nth-node-from-end-of-list/

```python
def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(0, head)
    lead = follow = dummy
    for _ in range(n):
        lead = lead.next
    while lead.next:
        lead = lead.next
        follow = follow.next
    follow.next = follow.next.next
    return dummy.next
```

`follow` dừng ở nút **đứng trước** nút cần xóa, vì muốn xóa phải sửa `next` của nút trước. Khi phải xóa nút
đầu, nút trước đó chính là `dummy`. Thời gian O(n), bộ nhớ O(1).

### 146. LRU Cache

Đề (tóm tắt): bộ nhớ đệm có sức chứa cố định. Đầy thì bỏ mục **lâu nhất chưa dùng**. Cả đọc và ghi đều O(1).
Đề gốc: https://leetcode.com/problems/lru-cache/

```python
class _Entry:
    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key
        self.value = value
        self.prev: _Entry = self
        self.next: _Entry = self


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._entries: dict[int, _Entry] = {}
        self._root = _Entry()

    def get(self, key: int) -> int:
        entry = self._entries.get(key)
        if entry is None:
            return -1
        self._unlink(entry)
        self._link_newest(entry)
        return entry.value

    def put(self, key: int, value: int) -> None:
        entry = self._entries.get(key)
        if entry:
            entry.value = value
            self._unlink(entry)
        else:
            entry = self._entries[key] = _Entry(key, value)
        self._link_newest(entry)
        if len(self._entries) > self._capacity:
            oldest = self._root.next
            self._unlink(oldest)
            del self._entries[oldest.key]

    def _unlink(self, entry: _Entry) -> None:
        entry.prev.next = entry.next
        entry.next.prev = entry.prev

    def _link_newest(self, entry: _Entry) -> None:
        newest = self._root.prev
        newest.next = self._root.prev = entry
        entry.prev, entry.next = newest, self._root
```

Cách nghĩ:

- Danh sách là một **vòng tròn** qua nút giả `_root`: `_root.next` là mục cũ nhất, `_root.prev` là mục mới
  nhất. Vì là vòng tròn nên không có `None`, và không có trường hợp danh sách rỗng phải xử lý riêng.
- Mỗi nút lưu cả `key`. Khi bỏ mục cũ nhất, ta đang cầm **nút**, và cần `key` để xóa nó khỏi bảng băm.
- `get` cũng là "sử dụng", nên nó đưa mục về vị trí mới nhất.

Trong Python thực tế, `OrderedDict` có sẵn `move_to_end` và `popitem(last=False)`; `test_solutions.py` dùng
nó để đối chiếu với bản tự cài qua 2000 thao tác ngẫu nhiên.

## Cùng làm (We Do): 143. Reorder List

Đề (tóm tắt): đổi `1 → 2 → 3 → 4 → 5` thành `1 → 5 → 2 → 4 → 3`. Đề gốc: https://leetcode.com/problems/reorder-list/

Tách thành ba việc đã biết, rồi điền chỗ trống:

```python
# 1. Find the middle
slow = fast = head
while fast.next and fast.next.next:
    slow, fast = ____, ____

# 2. Cut, then reverse the second half
second = slow.next
slow.next = ____

# 3. Merge: take one node from each half in turn
```

Gợi ý: nếu không cắt ở bước 2 thì nửa đầu còn dính với nửa sau.

Đáp án:

```python
def reorder_list(head: ListNode | None) -> None:
    if not head:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    second, slow.next = slow.next, None

    reversed_half = None
    while second:
        second.next, reversed_half, second = reversed_half, second, second.next

    first, second = head, reversed_half
    while second:
        first.next, first = second, first.next
        second.next, second = first, second.next
```

Các phép gán nhiều vế trong Python tính hết **vế phải** trước, rồi gán từ trái sang. Vì vậy
`first.next, first = second, first.next` dùng `first.next` cũ, và gán vào `first.next` trước khi `first` đổi.

## Tự làm (You Do)

1. **2. Add Two Numbers** (https://leetcode.com/problems/add-two-numbers/): hai số lưu ngược chữ số, tính tổng. Điều kiện lặp cần gì để `999 + 1`
   không thiếu chữ số đầu?
2. **138. Copy List with Random Pointer** (https://leetcode.com/problems/copy-list-with-random-pointer/): sao chép danh sách có thêm con trỏ `random`. Gợi ý:
   `dict` từ nút gốc sang nút bản sao.
3. **287. Find the Duplicate Number** (https://leetcode.com/problems/find-the-duplicate-number/): `n + 1` số trong khoảng 1 tới `n`, đúng một giá trị bị lặp.
   Không sửa mảng, bộ nhớ O(1). Gợi ý: coi `i → nums[i]` là con trỏ `next`; giá trị lặp là chỗ hai mũi tên
   cùng trỏ vào, tức cửa vào của vòng.

Lời giải:

```python
def add_two_numbers(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    dummy = tail = ListNode()
    carry = 0
    while a or b or carry:
        total = (a.val if a else 0) + (b.val if b else 0) + carry
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next


def copy_random_list(head: RandomNode | None) -> RandomNode | None:
    copies: dict[RandomNode | None, RandomNode | None] = {None: None}
    node = head
    while node:
        copies[node] = RandomNode(node.val)
        node = node.next
    node = head
    while node:
        copies[node].next = copies[node.next]
        copies[node].random = copies[node.random]
        node = node.next
    return copies[head]


def find_duplicate(nums: list[int]) -> int:
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow
```

Bài 3 dùng lại thuật toán rùa và thỏ của bài 023. Sau lần gặp đầu tiên, đưa một con trỏ về điểm xuất phát rồi
cho cả hai đi từng bước; chúng gặp nhau ở cửa vào vòng.

# Khác ở Java và Node.js

**Java**: `LinkedHashMap` tạo với `accessOrder = true` và ghi đè `removeEldestEntry` là thành LRU cache. Gán
nhiều vế không có trong Java, nên phải lưu `next` vào biến tạm trước khi sửa.

**Node.js**: `Map` nhớ thứ tự **chèn**. Làm LRU bằng cách `delete` rồi `set` lại mỗi khi đọc; mục cũ nhất là
`map.keys().next().value`.

# Lỗi hay gặp

```
no dummy: 'NoneType' object has no attribute 'next'
not cut: [1, 2, 3, 4] [3, 4]
```

1. **Không có nút giả** (`remove_nth_without_dummy`): xóa nút đầu của danh sách 3 phần tử thì `lead` đã là
   `None` trước vòng `while`.
2. **Quên cắt danh sách** (`split_without_cut`): nửa đầu vẫn in ra cả bốn phần tử. Trộn tiếp hai nửa này sẽ
   tạo ra vòng, và chương trình in mãi không dừng.
3. **LRU quên cập nhật thứ tự ở `get`.** Cache khi đó bỏ mục **ghi** lâu nhất, dù nó vừa được đọc. Test chỉ
   có `put` sẽ không phát hiện.

# Tóm tắt

- Nút giả xóa bỏ trường hợp đặc biệt ở đầu danh sách.
- Hai con trỏ lệch nhịp cho vị trí từ cuối và điểm giữa trong một lượt.
- Bài khó thường là cắt, đảo, trộn ghép lại; viết từng bước riêng.
- LRU: bảng băm trỏ tới nút, danh sách đôi giữ thứ tự sử dụng.

Bài tiếp theo: `035-trees-bfs-and-bst`, duyệt cây theo tầng và tận dụng thứ tự của BST.
