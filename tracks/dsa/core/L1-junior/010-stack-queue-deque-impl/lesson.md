---
title: "Tự cài stack, queue và deque"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/002-stack-and-queue
  - tracks/dsa/core/L1-junior/009-linked-list-impl
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # sequence interface, deque
  - https://docs.python.org/3/library/collections.html#collections.deque  # append, popleft O(1)
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayDeque.html  # thay cho Stack và LinkedList
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài stack bằng `list` và giải thích vì sao đỉnh phải ở cuối.
- Cài queue bằng mảng vòng, mọi thao tác khấu hao O(1).
- Cài deque thêm và lấy ở cả hai đầu.
- Chọn cấu trúc có sẵn phù hợp trong Python, Java, Node.js.

# Giải thích

Bài 002 giới thiệu stack (vào sau ra trước) và queue (vào trước ra trước). Hai cấu trúc này chỉ là **quy tắc ra vào**; bên dưới vẫn
phải chứa dữ liệu bằng mảng hoặc danh sách liên kết. Chọn sai chỗ chứa thì một thao tác O(1) thành O(n).

## 1. Stack trên mảng động

Đặt đỉnh ở **cuối** mảng: `append` để thêm, `pop()` để lấy, cả hai khấu hao O(1). Đặt đỉnh ở đầu thì mỗi lần thêm phải dời cả mảng.

## 2. Queue trên mảng: vấn đề và mẹo

Thêm ở cuối, lấy ở đầu. Dùng `list.pop(0)` thì mỗi lần lấy phải dời mọi phần tử lên: O(n).

**Mảng vòng** (circular buffer): không dời phần tử, mà dời **vị trí đầu**. Giữ `head` là chỉ số của phần tử đầu và `size`. Lấy ra thì
`head` tiến một ô. Phần tử thứ `i` nằm ở ô `(head + i) % capacity`: phép `%` cho nó quay về ô 0 khi đi quá cuối mảng.

```
capacity = 5, head = 3, size = 4
ô:      0    1    2    3    4
       [C]  [D]  [ ]  [A]  [B]
thứ tự: A, B, C, D
```

## 3. Deque

**Deque** (double-ended queue, đọc là "đếch") cho thêm và lấy ở cả hai đầu. Trên mảng vòng, thêm đầu là lùi `head` một ô:
`(head - 1) % capacity`. Trong Python, `-1 % 5` là `4`, nên tự quay về cuối mảng.

Deque dùng được như stack lẫn queue.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `circular_queue.py`

```python
class CircularQueue:
    def __init__(self, capacity=4):
        self._items = [None] * capacity
        self._head = 0
        self._size = 0

    def __len__(self):
        return self._size

    def _slot(self, i):
        return (self._head + i) % len(self._items)

    def enqueue(self, value):
        if self._size == len(self._items):
            self._grow()
        self._items[self._slot(self._size)] = value
        self._size += 1

    def dequeue(self):
        if self._size == 0:
            raise IndexError("queue trống")
        value = self._items[self._head]
        self._items[self._head] = None
        self._head = self._slot(1)
        self._size -= 1
        return value

    def _grow(self):
        ordered = [self._items[self._slot(i)] for i in range(self._size)]
        self._items = ordered + [None] * len(self._items)
        self._head = 0


if __name__ == "__main__":
    queue = CircularQueue(capacity=4)
    for name in ["An", "Bình", "Chi", "Dũng"]:
        queue.enqueue(name)
    print("Phục vụ:", queue.dequeue(), queue.dequeue())
    queue.enqueue("Em")
    print("Bên trong:", queue._items)
    queue.enqueue("Giang")
    queue.enqueue("Hà")
    print("Phục vụ:", [queue.dequeue() for _ in range(len(queue))])
```

Kết quả:

```text
Phục vụ: An Bình
Bên trong: ['Em', None, 'Chi', 'Dũng']
Phục vụ: ['Chi', 'Dũng', 'Em', 'Giang', 'Hà']
```

Vì sao viết thế này?

- "Em" vào ô 0, chỗ "An" vừa bỏ trống. Không phần tử nào bị dời.
- Mọi phép tính ô đi qua `_slot`, nên chỉ có một chỗ viết `%`.
- `_grow` chép theo **thứ tự trong hàng**, không chép thẳng mảng cũ. Chép thẳng thì chỗ quay vòng nằm sai giữa mảng mới.
- `[... for i in range(...)]` là cách viết gọn của vòng lặp `append` từng phần tử.

## Cùng làm (We Do): `array_deque.py`

Yêu cầu: kế thừa `CircularQueue`, thêm `push_front` và `pop_back` để thành deque.

Điền các chỗ trống. Gợi ý: `_slot(-1)` cho ô nào?

```python
class ArrayDeque(CircularQueue):
    def push_front(self, value):
        if self._size == len(self._items):
            self._grow()
        self._head = ____
        self._items[self._head] = value
        self._size += 1

    def pop_back(self):
        if self._size == 0:
            raise IndexError("deque trống")
        slot = self._slot(____)
        value = self._items[slot]
        self._items[slot] = None
        ____
        return value
```

Đáp án (`array_deque.py`):

```python
from circular_queue import CircularQueue


class ArrayDeque(CircularQueue):
    def push_front(self, value):
        if self._size == len(self._items):
            self._grow()
        self._head = self._slot(-1)
        self._items[self._head] = value
        self._size += 1

    def pop_back(self):
        if self._size == 0:
            raise IndexError("deque trống")
        slot = self._slot(self._size - 1)
        value = self._items[slot]
        self._items[slot] = None
        self._size -= 1
        return value


if __name__ == "__main__":
    history = ArrayDeque()
    history.enqueue("trang 1")
    history.enqueue("trang 2")
    history.push_front("trang 0")
    print(history.pop_back(), "|", history.dequeue(), "|", len(history))
```

Kết quả:

```text
trang 2 | trang 0 | 1
```

`push_front` lùi `head` **trước** rồi mới ghi. `pop_back` không đụng tới `head`, chỉ giảm `size`.

## Tự làm (You Do)

1. **`you_do_1_stack.py`** — lớp `Stack` bọc một `list`: `push`, `pop`, `peek`, `is_empty`; `pop` khi trống báo `IndexError`. Đảo
   ngược chuỗi `"stack"` bằng nó. Kết quả: `kcats`.
2. **`you_do_2_two_stacks.py`** — cài queue chỉ bằng hai stack: `inbox` để thêm, `outbox` để lấy; khi `outbox` trống thì đổ hết
   `inbox` sang. Thêm 1, 2; lấy; thêm 3; lấy hết. Kết quả: `1 2 3`. Vì sao khấu hao vẫn O(1)?
3. **`you_do_3_recent.py`** — dùng `deque(maxlen=3)` của Python giữ 3 tìm kiếm gần nhất từ `a b c d e`. Kết quả:
   `['c', 'd', 'e']`.

# Khác ở Java và Node.js

**Java**: dùng `ArrayDeque` cho cả stack lẫn queue. Lớp `Stack` cũ vẫn còn nhưng tài liệu khuyên dùng `ArrayDeque`. `ArrayDeque` không nhận
`null`. `poll()` và `peek()` trả về `null` khi trống, còn `remove()` và `pop()` ném ngoại lệ.

```java
Deque<Integer> stack = new ArrayDeque<>();
stack.push(1);
stack.push(2);
stack.pop(); // 2
Queue<Integer> queue = new ArrayDeque<>();
queue.offer(1);
queue.poll(); // 1
```

**Node.js**: không có deque sẵn. Mảng làm stack tốt (`push`, `pop`). Làm queue bằng `shift()` thì mỗi lần lấy có thể phải dời cả mảng;
với hàng lớn, giữ một chỉ số `head` tăng dần thay vì `shift()`. `pop()` trên mảng trống trả về `undefined`, không báo lỗi.

# Lỗi hay gặp

## 1. Dùng `list.pop(0)` làm queue

Đoạn này đúng kết quả, nhưng số lần dời cho thấy vấn đề (`wrong_pop_zero.py`):

```python
n = 10_000
moves = 0
queue = list(range(n))
while queue:
    queue.pop(0)
    moves += len(queue)
print("pop(0) dời:", moves)
print("deque dời:", 0)
```

Kết quả:

```text
pop(0) dời: 49995000
deque dời: 0
```

Vì sao: mỗi lần lấy đầu, mọi phần tử còn lại phải tiến lên một ô. Cách sửa: `collections.deque` với `popleft()`.

## 2. Quên `%`

Sai (`broken_no_wrap.py`):

```python
items = [None] * 4
head, size = 3, 0
for value in ["A", "B"]:
    items[head + size] = value
    size += 1
```

Lỗi thật:

```text
IndexError: list assignment index out of range
```

Vì sao: ô `3 + 1 = 4` không tồn tại, trong khi ô 0 còn trống. Cách sửa: `items[(head + size) % len(items)]`.

## 3. Lấy khi trống

`[].pop()` báo `IndexError: pop from empty list`. Trong thuật toán, luôn viết điều kiện `while stack:` hoặc `if stack:` trước khi lấy.

# Tóm tắt

- Stack: đỉnh ở cuối `list`.
- Queue: mảng vòng, dời `head` thay vì dời phần tử; ô thứ `i` là `(head + i) % capacity`.
- Deque: thêm lùi `head`; dùng được cho cả stack và queue.
- Có sẵn: `collections.deque` (Python), `ArrayDeque` (Java); Node.js không có.

Bài tiếp theo: `011-hash-map-impl` — tự cài bảng băm.
