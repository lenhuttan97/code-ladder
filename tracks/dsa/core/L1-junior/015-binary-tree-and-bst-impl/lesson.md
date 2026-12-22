---
title: "Tự cài cây nhị phân và cây tìm kiếm"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/005-trees
  - tracks/dsa/core/L1-junior/014-recursion-and-divide-conquer
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # binary tree, BST, traversal order
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/TreeMap.html  # cây cân bằng của Java
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Duyệt cây theo ba thứ tự preorder, inorder, postorder và nói được khi nào dùng cái nào.
- Cài BST có tìm, thêm, xóa.
- Xử lý đủ ba trường hợp khi xóa một nút.
- Giải thích vì sao BST có thể suy biến thành danh sách.

# Giải thích

Bài 005 giới thiệu cây và **cây nhị phân tìm kiếm** (BST): mọi giá trị bên trái nhỏ hơn nút, mọi giá trị bên phải lớn hơn nút. Cây là cấu trúc đệ quy: mỗi nhánh
của cây lại là một cây. Vì vậy hầu hết code về cây chỉ vài dòng đệ quy.

## 1. Ba thứ tự duyệt

Mỗi lời gọi làm ba việc: xử lý nút, đi trái, đi phải. Chỉ khác lúc xử lý nút:

| Thứ tự | Trình tự | Dùng khi |
|---|---|---|
| preorder | **nút**, trái, phải | chép cây, in thư mục (cha trước con) |
| inorder | trái, **nút**, phải | BST: ra giá trị **tăng dần** |
| postorder | trái, phải, **nút** | tính từ con lên cha: dung lượng thư mục, xóa cây |

Trường hợp cơ sở là cây rỗng (`None`).

## 2. Tìm và thêm

Ở mỗi nút, so một lần rồi bỏ hẳn một nhánh, giống binary search. Số bước bằng **chiều cao** `h` của cây, không phải số nút. Thêm là đi tìm, tới chỗ trống thì đặt
nút mới vào.

## 3. Xóa: ba trường hợp

- Không có con: bỏ đi.
- Một con: đưa con đó lên thay.
- Hai con: chép giá trị **nhỏ nhất của nhánh phải** vào nút, rồi xóa giá trị đó ở nhánh phải. Số này lớn hơn mọi thứ bên trái và nhỏ hơn phần còn lại bên phải, nên
  luật BST vẫn đúng. Nó không có con trái, nên lần xóa sau rơi vào hai trường hợp đầu.

## 4. Suy biến

Thêm 1, 2, 3, 4, 5 theo thứ tự thì cây chỉ có nhánh phải, cao bằng `n`: tìm kiếm thành O(n). Thêm theo thứ tự ngẫu nhiên thì chiều cao cỡ log n. **Cây tự cân
bằng** (như loại Java dùng trong `TreeMap`) xoay nút khi thêm và xóa để chiều cao luôn O(log n).

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `bst.py`

```python
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


def contains(node, value):
    while node is not None and node.value != value:
        node = node.left if value < node.value else node.right
    return node is not None


def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


if __name__ == "__main__":
    root = None
    for value in [50, 30, 70, 20, 40, 80]:
        root = insert(root, value)
    print("pre ", preorder(root))
    print("in  ", inorder(root))
    print("post", postorder(root))
    print(contains(root, 40), contains(root, 45), "cao", height(root))
```

Cây được tạo ra:

```
        50
       /  \
     30    70
    /  \     \
  20    40    80
```

Kết quả:

```text
pre  [50, 30, 20, 40, 70, 80]
in   [20, 30, 40, 50, 70, 80]
post [20, 40, 30, 80, 70, 50]
True False cao 3
```

Vì sao viết thế này?

- `insert` trả về gốc của cây sau khi thêm. Cách này gộp được cả trường hợp cây rỗng: `root = insert(None, 50)`.
- `node.left = insert(node.left, value)`: gán lại nhánh, dù phần lớn trường hợp là chính nó.
- Giá trị đã có thì không vào nhánh nào, cây giữ nguyên, không có số trùng.
- `contains` chỉ đi một đường nên viết bằng vòng lặp cho gọn stack.
- Nối list ở mỗi nút tiện để đọc nhưng chép nhiều lần; với cây lớn nên truyền một list chung vào.

## Cùng làm (We Do): `we_do_delete.py`

Yêu cầu: viết `delete(node, value)` trả về gốc mới sau khi xóa, theo ba trường hợp ở mục 3.

Điền các chỗ trống. Gợi ý: trường hợp "không con" có thể gộp vào "một con".

```python
def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = ____
    elif value > node.value:
        node.right = ____
    elif node.left is None:
        return ____
    elif node.right is None:
        return ____
    else:
        successor = node.right
        while ____:
            successor = successor.left
        node.value = ____
        node.right = delete(node.right, ____)
    return node
```

Đáp án (`we_do_delete.py`):

```python
from bst import Node, inorder, insert, preorder


def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    elif node.left is None:
        return node.right
    elif node.right is None:
        return node.left
    else:
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.value = successor.value
        node.right = delete(node.right, successor.value)
    return node


if __name__ == "__main__":
    root = None
    for value in [50, 30, 70, 20, 40, 60, 80]:
        root = insert(root, value)
    for value in [20, 50]:
        root = delete(root, value)
        print(f"xóa {value}:", preorder(root))
    print(inorder(root))
```

Kết quả:

```text
xóa 20: [50, 30, 40, 70, 60, 80]
xóa 50: [60, 30, 40, 70, 80]
[30, 40, 60, 70, 80]
```

Xóa 20 là xóa lá, các nút khác giữ nguyên. Xóa 50 là trường hợp hai con: 60 là nhỏ nhất của nhánh phải nên lên
làm gốc. Inorder vẫn tăng dần, tức là luật BST còn đúng.

## Tự làm (You Do)

1. **`you_do_1_min_max.py`** — viết `minimum(root)` và `maximum(root)` không duyệt cả cây. Dùng cây ở ví dụ mẫu. Kết quả: `20 80`.
2. **`you_do_2_is_bst.py`** — viết `is_bst(node, low, high)` kiểm tra cây có đúng luật BST. Thử cây `5(3, 8)` và cây `5(3(None, 9), 8)`. Kết quả: `True`, `False`.
3. **`you_do_3_heights.py`** — in chiều cao BST khi thêm 1..500 theo thứ tự tăng dần, và khi xáo trộn (seed 15) thì chiều cao có dưới 30 không. Kết quả: `500`, `True`.

# Khác ở Java và Node.js

**Java**: có sẵn cây cân bằng: `TreeMap` và `TreeSet`, thêm/tìm/xóa O(log n), duyệt theo thứ tự tăng dần, và có `floorKey`, `ceilingKey` để tìm giá trị gần nhất.

**Python và Node.js**: không có cây tìm kiếm trong thư viện chuẩn. Python thường dùng list đã sắp cùng `bisect` (tìm O(log n), chèn O(n)). `Map` của JavaScript giữ
thứ tự **thêm vào**, không phải thứ tự lớn nhỏ.

# Lỗi hay gặp

## 1. Kiểm tra BST chỉ so với con trực tiếp

Đoạn này chấp nhận cây sai (`wrong_is_bst.py`):

```python
from bst import Node


def is_bst(node):
    if node is None:
        return True
    if node.left and node.left.value >= node.value:
        return False
    if node.right and node.right.value <= node.value:
        return False
    return is_bst(node.left) and is_bst(node.right)


print(is_bst(Node(5, Node(3, None, Node(9)), Node(8))))
```

Kết quả:

```text
True
```

Vì sao: 9 nằm trong nhánh trái của 5 nhưng lớn hơn 5; nó chỉ được so với 3. Cách sửa: truyền khoảng cho phép `(low, high)` xuống từng nhánh.

## 2. Quên gán lại nhánh

Đoạn này không thêm được gì (`wrong_lost_insert.py`):

```python
from bst import Node, inorder


def insert(node, value):
    if node is None:
        node = Node(value)
    elif value < node.value:
        insert(node.left, value)
    else:
        insert(node.right, value)


root = Node(5)
insert(root, 3)
print(inorder(root))
```

Kết quả:

```text
[5]
```

Vì sao: `node = Node(value)` chỉ đổi biến cục bộ; nút cha không biết có con mới. Cách sửa: `return` nút và `node.left = insert(node.left, value)`.

## 3. Nghĩ BST luôn O(log n)

Chỉ đúng khi cây cân bằng. Dữ liệu đã sắp sẵn (mã tăng dần, ngày tháng) là trường hợp rất thường gặp và làm cây suy biến.

# Tóm tắt

- Cây là đệ quy: cơ sở là `None`, rồi trái và phải.
- Inorder của BST cho thứ tự tăng dần.
- Tìm, thêm, xóa tốn O(h); h từ log n tới n.
- Xóa nút hai con: thay bằng giá trị nhỏ nhất của nhánh phải.

Bài tiếp theo: `016-heap-impl` — cây nằm gọn trong một mảng.
