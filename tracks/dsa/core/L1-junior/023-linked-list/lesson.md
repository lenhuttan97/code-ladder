---
title: "Danh sách liên kết: đảo, nối, phát hiện vòng"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/009-linked-list-impl
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/reverse-linked-list/
  - https://leetcode.com/problems/merge-two-sorted-lists/
  - https://leetcode.com/problems/linked-list-cycle/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đảo một danh sách tại chỗ bằng ba con trỏ.
- Dùng nút giả để ghép danh sách mà không cần xử lý riêng nút đầu.
- Phát hiện vòng bằng con trỏ nhanh và chậm, và giải thích vì sao chúng gặp nhau.
- Giải LeetCode 206, 21, 141.

# Giải thích

Bài 009 đã tự cài danh sách liên kết. Bài LeetCode chỉ đưa bạn `head`, không có lớp bao ngoài. Ba kỹ thuật dưới đây giải được phần lớn bài Easy.

## 1. Cất trước khi bẻ

Đổi `current.next` là mất đường tới phần còn lại. Luôn cất `next_node = current.next` trước. Đảo danh sách cần ba biến: phần đã đảo, nút đang xét, phần chưa đảo.

## 2. Nút giả

Khi **dựng** một danh sách mới, nút đầu tiên là trường hợp riêng: chưa có ai để nối vào. Tạo một nút giả `dummy`, nối mọi thứ sau nó, cuối cùng trả về `dummy.next`.

## 3. Nhanh và chậm

Một con trỏ đi 1 bước, một con đi 2 bước. Không có vòng: con nhanh chạm cuối. Có vòng: cả hai vào vòng, và mỗi lượt khoảng cách giữa chúng giảm đúng 1, nên chắc chắn gặp nhau. O(1) bộ nhớ, không cần `set`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 206. Reverse Linked List

Đề (tóm tắt): đảo chiều danh sách, trả về nút đầu mới. Đề gốc: https://leetcode.com/problems/reverse-linked-list/

File `reverse_list.py`:

```python
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def from_list(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


def reverse(head):
    done = None
    current = head
    while current is not None:
        rest = current.next
        current.next = done
        done = current
        current = rest
    return done


if __name__ == "__main__":
    print(to_list(reverse(from_list([1, 2, 3]))), to_list(reverse(None)))
```

Kết quả:

```text
[3, 2, 1] []
```

Theo dõi với `1 -> 2 -> 3`:

| Sau vòng | `done` | `current` |
|---|---|---|
| 1 | `1` | `2 -> 3` |
| 2 | `2 -> 1` | `3` |
| 3 | `3 -> 2 -> 1` | `None` |

- Thứ tự bốn dòng trong vòng lặp là bắt buộc: cất, bẻ, tiến `done`, tiến `current`.
- Trả về `done`; lúc này `current` là `None`, còn `head` là nút **cuối**.

O(n) thời gian, O(1) bộ nhớ.

## Cùng làm (We Do): 21. Merge Two Sorted Lists

Đề (tóm tắt): ghép hai danh sách tăng dần thành một danh sách tăng dần, dùng lại các nút. Đề gốc: https://leetcode.com/problems/merge-two-sorted-lists/

Điền các chỗ trống. Gợi ý: giống bước trộn ở bài 013; phần còn lại của danh sách liên kết nối vào chỉ tốn một phép gán.

```python
def merge(a, b):
    dummy = ____
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next = a
            ____
        else:
            tail.next = b
            ____
        tail = ____
    tail.next = ____
    return ____
```

Đáp án (`we_do_merge.py`):

```python
from reverse_list import ListNode, from_list, to_list


def merge(a, b):
    dummy = ListNode(None)
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


if __name__ == "__main__":
    print(to_list(merge(from_list([1, 4, 6]), from_list([2, 4]))))
    print(to_list(merge(None, from_list([0]))))
```

Kết quả:

```text
[1, 2, 4, 4, 6]
[0]
```

`dummy` lo luôn trường hợp một trong hai danh sách trống.

## Tự làm (You Do)

1. **`you_do_1_cycle.py`** — LeetCode 141, Linked List Cycle: danh sách có vòng không, dùng O(1) bộ nhớ. Thử `1 -> 2 -> 3 -> 2...` và `1 -> 2`. Kết quả: `True`, `False`. Đề gốc:
   https://leetcode.com/problems/linked-list-cycle/
2. **`you_do_2_remove.py`** — xóa mọi nút có giá trị `value`, kể cả nút đầu. Dùng nút giả. `[6, 1, 6, 6, 2]`, xóa 6. Kết quả: `[1, 2]`.
3. **`you_do_3_palindrome.py`** — danh sách có đối xứng không, O(1) bộ nhớ: tìm giữa bằng nhanh/chậm, đảo nửa sau, rồi so. `[1, 2, 2, 1]` và `[1, 2]`. Kết quả: `True`, `False`.

# Khác ở Java và Node.js

**Java**: so hai nút bằng `==` (cùng một đối tượng), đúng thứ bài phát hiện vòng cần. LeetCode đặt tên lớp là `ListNode` với trường `val`, `next`.

**Node.js**: `null` là hết danh sách; `head?.next` trả về `undefined` khi `head` là `null`, gọn cho điều kiện của con trỏ nhanh. Đừng trộn `null` với `undefined` khi so bằng `===`.

# Lỗi hay gặp

## 1. Bẻ mũi tên trước khi cất

Đoạn này chỉ còn một nút (`wrong_no_save.py`):

```python
from reverse_list import from_list, to_list

done = None
current = from_list([1, 2, 3])
while current is not None:
    current.next = done
    done = current
    current = current.next
print(to_list(done))
```

Kết quả:

```text
[1]
```

Vì sao: sau `current.next = done`, `current.next` là `None`, vòng lặp dừng ngay. Nút 2 và 3 bị mất. Cách sửa: cất `rest` trước.

## 2. Con trỏ nhanh đi quá cuối

Sai (`broken_fast.py`):

```python
from reverse_list import from_list

slow = fast = from_list([1, 2, 3])
while fast is not None:
    slow = slow.next
    fast = fast.next.next
```

Lỗi thật:

```text
AttributeError: 'NoneType' object has no attribute 'next'
```

Vì sao: `fast` đang ở nút cuối, `fast.next` là `None`. Cách sửa: `while fast is not None and fast.next is not None`.

## 3. So giá trị thay vì so nút

Phát hiện vòng bằng `slow.val == fast.val` sẽ báo nhầm với `1 -> 1`. Cách sửa: `slow is fast`.

# Tóm tắt

- Đảo: cất, bẻ, tiến; trả về phần đã đảo.
- Dựng danh sách mới: nút giả, trả về `dummy.next`.
- Nhanh/chậm: tìm giữa, phát hiện vòng, O(1) bộ nhớ.
- Kiểm tra với danh sách 0, 1, 2 nút.

Bài tiếp theo: `024-trees-dfs` — đệ quy trên cây.
