---
title: "Tự cài danh sách liên kết đơn và đôi"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/001-array-vs-linked-list
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # linked list
  - https://docs.python.org/3/library/collections.html#collections.deque  # hàng đợi hai đầu của Python
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/LinkedList.html  # danh sách liên kết đôi
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tự cài danh sách liên kết đơn: thêm đầu, thêm cuối, tìm, xóa theo giá trị.
- Vẽ mũi tên trước và sau mỗi thao tác, và nối lại đúng thứ tự.
- Tự cài danh sách liên kết đôi có nút giả để xóa một nút trong O(1).
- Chọn giữa mảng động và danh sách liên kết.

# Giải thích

Mảng động ở bài 008 chèn vào đầu phải dời mọi phần tử. **Danh sách liên kết** (bài 001) thì phần tử nằm rải rác, mỗi phần tử
chỉ biết phần tử kế. Chèn chỉ là đổi mũi tên.

## 1. Nút

**Nút** (node) gồm một giá trị và `next` trỏ tới nút sau. Nút cuối có `next` là `None`. Danh sách chỉ cần nhớ `head` (nút
đầu); nhớ thêm `tail` (nút cuối) thì thêm vào cuối cũng O(1).

```
head -> [A] -> [B] -> [C] -> None
                       ^ tail
```

Trong Python, biến giữ tham chiếu tới nút. `current = current.next` nghĩa là bước sang nút sau.

## 2. Chèn: nối mũi tên mới trước, rồi mới bẻ mũi tên cũ

Chèn X sau A: cho `X.next = A.next` trước, rồi `A.next = X`. Làm ngược thì `A.next` đã là X, và phần sau của danh sách bị
mất.

## 3. Xóa: cần nút đứng trước

Xóa B là cho `A.next = B.next`. Từ B không quay lại A được, nên khi đi tìm phải giữ hai biến `previous` và `current`. Xóa nút
đầu là trường hợp riêng vì không có nút trước.

## 4. Danh sách đôi và nút giả

**Danh sách liên kết đôi**: mỗi nút có cả `prev` lẫn `next`. Cầm sẵn một nút thì xóa nó trong O(1), đổi lại tốn thêm một mũi
tên mỗi nút.

**Nút giả** (sentinel) là một nút không chứa dữ liệu, đứng trước nút đầu và sau nút cuối. Nhờ nó, mọi nút thật luôn có hàng
xóm hai bên, và các trường hợp riêng biến mất.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `linked_list.py`

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_first(self, value):
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head

    def add_last(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def remove(self, value):
        previous = None
        current = self.head
        while current is not None and current.value != value:
            previous = current
            current = current.next
        if current is None:
            return False
        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next
        if current is self.tail:
            self.tail = previous
        return True

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next


if __name__ == "__main__":
    stops = LinkedList()
    stops.add_last("Vinh")
    stops.add_last("Huế")
    stops.add_first("Hà Nội")
    print(list(stops))
    print("Xóa Vinh:", stops.remove("Vinh"))
    print("Xóa Cần Thơ:", stops.remove("Cần Thơ"))
    print("Xóa Huế:", stops.remove("Huế"))
    stops.add_last("Đà Nẵng")
    print(list(stops))
```

Kết quả:

```text
['Hà Nội', 'Vinh', 'Huế']
Xóa Vinh: True
Xóa Cần Thơ: False
Xóa Huế: True
['Hà Nội', 'Đà Nẵng']
```

Vì sao viết thế này?

- `Node(value, self.head)` nối mũi tên mới trước, rồi `self.head = ...` mới đổi đầu. Đúng thứ tự ở mục 2, gọn trong một dòng.
- `while` kiểm tra `current is not None` **trước** khi đọc `current.value`.
- Xóa Huế là xóa nút cuối: `tail` phải lùi về `previous`. Quên dòng này thì `add_last("Đà Nẵng")` nối vào nút đã bị bỏ.
- `__iter__` với `yield` cho phép dùng `for` và `list(...)`: mỗi `yield` đưa ra một giá trị rồi tạm dừng tới lần hỏi sau.

| Thao tác | Liên kết đơn | Mảng động |
|---|---|---|
| Thêm đầu | O(1) | O(n) |
| Thêm cuối (có `tail`) | O(1) | khấu hao O(1) |
| Đọc phần tử thứ i | O(n) | O(1) |
| Tìm theo giá trị | O(n) | O(n) |

## Cùng làm (We Do): `doubly_linked_list.py`

Yêu cầu: danh sách đôi có một nút giả `root`, nối vòng: `root.next` là nút đầu, `root.prev` là nút cuối. Viết phép chèn giữa
hai nút và phép gỡ một nút.

Điền các chỗ trống. Gợi ý: gỡ một nút là cho hai hàng xóm của nó nắm tay nhau.

```python
class DoublyLinkedList:
    def __init__(self):
        self.root = Node(None)
        self.root.prev = self.root
        self.root.next = self.root

    def _insert_between(self, value, before, after):
        node = Node(value)
        node.prev, node.next = ____, ____
        before.next = node
        after.prev = node
        return node

    def add_last(self, value):
        return self._insert_between(value, ____, self.root)

    def unlink(self, node):
        node.prev.next = ____
        node.next.prev = ____
        return node.value
```

Đáp án (`doubly_linked_list.py`):

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.root = Node(None)
        self.root.prev = self.root
        self.root.next = self.root

    def _insert_between(self, value, before, after):
        node = Node(value)
        node.prev, node.next = before, after
        before.next = node
        after.prev = node
        return node

    def add_first(self, value):
        return self._insert_between(value, self.root, self.root.next)

    def add_last(self, value):
        return self._insert_between(value, self.root.prev, self.root)

    def unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        return node.value

    def __iter__(self):
        current = self.root.next
        while current is not self.root:
            yield current.value
            current = current.next


if __name__ == "__main__":
    tabs = DoublyLinkedList()
    tabs.add_last("email")
    news = tabs.add_last("tin tức")
    tabs.add_last("bản đồ")
    tabs.unlink(news)
    tabs.add_first("lịch")
    print(list(tabs))
```

Kết quả:

```text
['lịch', 'email', 'bản đồ']
```

Không có `if` nào cho danh sách trống, nút đầu hay nút cuối. `add_last` trả về nút để người gọi giữ lại và gỡ sau, không phải
tìm.

## Tự làm (You Do)

1. **`you_do_1_get.py`** — viết `get(linked_list, index)` trả về giá trị ở vị trí `index`, ngoài khoảng thì `IndexError`. Với
   `a b c`, in vị trí 2, rồi thử vị trí 3. Kết quả: `c`, `ngoài khoảng`.
2. **`you_do_2_insert_after.py`** — viết `insert_after(node, value)` cho danh sách đơn. Từ `1 3`, chèn 2 sau nút đầu. Kết quả:
   `[1, 2, 3]`.
3. **`you_do_3_middle.py`** — tìm nút giữa mà chỉ đi một lượt: một biến đi 1 bước, một biến đi 2 bước. Với `1 2 3 4 5` và
   `1 2 3 4`. Kết quả: `3`, `3`.

# Khác ở Java và Node.js

**Java**: `LinkedList` có sẵn và là danh sách đôi. Nhưng `LinkedList.get(i)` là O(n), nên vòng `for (int i...)` với `get(i)` thành
O(n²); hãy dùng `for (String s : list)`. Trong thực tế `ArrayList` hoặc `ArrayDeque` thường nhanh hơn vì phần tử nằm sát nhau
trong bộ nhớ.

**Node.js**: không có danh sách liên kết sẵn. Nút là object thường:

```javascript
const head = { value: 1, next: { value: 2, next: null } };
```

# Lỗi hay gặp

## 1. Bẻ mũi tên cũ trước

Đoạn này không báo lỗi mà làm mất phần sau (`wrong_order.py`):

```python
from linked_list import Node

tail = Node("C")
head = Node("A", tail)

new = Node("B")
head.next = new
new.next = head.next
print(head.next is new, new.next is new)
```

Kết quả:

```text
True True
```

Vì sao: sau `head.next = new`, `head.next` chính là `new`, nên `new` trỏ vào chính nó. Nút C không ai trỏ tới, và duyệt danh sách
sẽ chạy mãi. Cách sửa: `new.next = head.next` trước.

## 2. Đi quá cuối danh sách

Sai (`broken_past_end.py`):

```python
from linked_list import Node

current = Node("A")
while current.value != "Z":
    current = current.next
```

Lỗi thật:

```text
AttributeError: 'NoneType' object has no attribute 'value'
```

Vì sao: không có Z, `current` thành `None`. Cách sửa: `while current is not None and current.value != "Z":`.

## 3. Quên cập nhật `tail`

Xóa nút cuối mà không lùi `tail` thì lần thêm sau nối vào nút đã bỏ, phần tử mới biến mất khi duyệt. Cách kiểm: sau mỗi thao tác,
đi từ `head` tới cuối và xem có trùng với `tail` không.

# Tóm tắt

- Nút gồm giá trị và `next`; danh sách giữ `head`, thêm `tail` để thêm cuối nhanh.
- Chèn: nối mũi tên mới trước. Xóa: cần nút đứng trước.
- Danh sách đôi gỡ một nút đang cầm trong O(1); nút giả xóa các trường hợp riêng.
- Đọc theo vị trí O(n); thêm ở đầu O(1).

Bài tiếp theo: `010-stack-queue-deque-impl` — dựng stack và queue trên hai cấu trúc này.
