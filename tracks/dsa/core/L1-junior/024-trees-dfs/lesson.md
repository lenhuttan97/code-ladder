---
title: "Cây nhị phân và DFS"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/015-binary-tree-and-bst-impl
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/invert-binary-tree/
  - https://leetcode.com/problems/maximum-depth-of-binary-tree/
  - https://leetcode.com/problems/diameter-of-binary-tree/
  - https://leetcode.com/problems/balanced-binary-tree/
  - https://leetcode.com/problems/same-tree/
  - https://leetcode.com/problems/subtree-of-another-tree/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết hàm đệ quy trên cây theo khuôn "hỏi hai con, ghép lại".
- Phân biệt thứ hàm **trả về** cho cha với thứ **ghi lại** làm đáp án.
- Giải LeetCode 226, 104, 100, 543, 110, 572.
- Tránh cách làm O(n²) khi tính chiều cao lặp lại.

# Giải thích

Bài 015 đã duyệt cây theo ba thứ tự. Bài LeetCode về cây hầu hết là postorder: hỏi hai con trước, rồi mới trả lời cho nút.

## 1. Khuôn

```
def solve(node):
    if node is None: return <đáp án của cây rỗng>
    left = solve(node.left)
    right = solve(node.right)
    return <ghép left, right và node>
```

Hai câu cần nghĩ: cây rỗng trả lời gì, và ghép thế nào. Cây rỗng cao 0; cây rỗng là cân bằng; hai cây rỗng là giống nhau.

## 2. Trả về một thứ, ghi lại thứ khác

Bài **đường kính**: đường dài nhất giữa hai nút bất kỳ, có thể không qua gốc. Tại mỗi nút, đường dài nhất **đi qua nó** là chiều cao trái cộng chiều cao phải. Nhưng nút cha không dùng được con số đó; cha cần **chiều cao**. Vì vậy hàm trả về chiều
cao, đồng thời cập nhật đáp án vào một biến bên ngoài.

## 3. Đừng tính lại

Kiểm tra cân bằng bằng cách gọi `height` ở mọi nút: mỗi lần gọi lại đi khắp nhánh, cây suy biến thành O(n²). Gộp lại một lượt: vừa tính chiều cao, vừa kiểm tra.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Cây được viết dạng tuple `(giá trị, trái, phải)` rồi đổi thành nút.

## Ví dụ mẫu (I Do): 104 và 543

- 104, Maximum Depth: số nút trên đường dài nhất từ gốc tới lá. Đề gốc: https://leetcode.com/problems/maximum-depth-of-binary-tree/
- 543, Diameter: số **cạnh** của đường dài nhất giữa hai nút. Đề gốc: https://leetcode.com/problems/diameter-of-binary-tree/

File `depth_and_diameter.py`:

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree(spec):
    if spec is None:
        return None
    if not isinstance(spec, tuple):
        return TreeNode(spec)
    value, left, right = spec
    return TreeNode(value, tree(left), tree(right))


def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))


def diameter(root):
    best = 0

    def depth(node):
        nonlocal best
        if node is None:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best


if __name__ == "__main__":
    root = tree((1, (2, (3, 4, None), (5, None, 6)), 7))
    print(max_depth(root), diameter(root))
```

Cây:

```
        1
       / \
      2   7
     / \
    3   5
   /     \
  4       6
```

Kết quả:

```text
4 4
```

Vì sao viết thế này?

- Đường kính là 4-3-2-5-6, bốn cạnh, **không** đi qua gốc 1. Tính `chiều cao trái + chiều cao phải` chỉ ở gốc cũng ra 3 + 1 = 4 ở đây, nhưng là may; lỗi số 1 cho cây làm nó sai.
- `nonlocal best` cho hàm bên trong gán vào biến của hàm bao ngoài.
- Chiều cao đếm nút, đường kính đếm cạnh: `left + right` tự ra số cạnh, không cộng thêm 1.

O(n) thời gian, O(h) bộ nhớ cho call stack.

## Cùng làm (We Do): 110. Balanced Binary Tree

Đề (tóm tắt): mọi nút đều có chiều cao hai bên lệch nhau không quá 1? Đề gốc: https://leetcode.com/problems/balanced-binary-tree/

Điền các chỗ trống. Gợi ý: hàm phụ trả về chiều cao, hoặc `-1` khi đã phát hiện mất cân bằng.

```python
def is_balanced(root):
    def height_or_fail(node):
        if node is None:
            return ____
        left = height_or_fail(node.left)
        right = height_or_fail(node.right)
        if left == -1 or right == -1 or ____:
            return ____
        return ____

    return height_or_fail(root) != -1
```

Đáp án (`we_do_balanced.py`):

```python
from depth_and_diameter import tree


def is_balanced(root):
    def height_or_fail(node):
        if node is None:
            return 0
        left = height_or_fail(node.left)
        right = height_or_fail(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height_or_fail(root) != -1


if __name__ == "__main__":
    print(is_balanced(tree((1, (2, 3, None), 4))))
    print(is_balanced(tree((1, (2, (3, 4, None), None), 5))))
```

Kết quả:

```text
True
False
```

`-1` truyền thẳng lên gốc: một chỗ hỏng thì cả cây hỏng. Mỗi nút được thăm đúng một lần, O(n).

## Tự làm (You Do)

1. **`you_do_1_invert.py`** — 226, Invert Binary Tree: đổi trái phải ở mọi nút. Đề gốc: https://leetcode.com/problems/invert-binary-tree/. Với `(1, 2, (3, 4, None))`, in preorder. Kết quả:
   `[1, 3, 4, 2]`.
2. **`you_do_2_same.py`** — 100, Same Tree: hai cây giống hệt nhau? Đề gốc: https://leetcode.com/problems/same-tree/. So `(1, 2, None)` với `(1, 2, None)` và `(1, None, 2)`. Kết quả: `True`, `False`.
3. **`you_do_3_subtree.py`** — 572, Subtree of Another Tree: có nút nào mà cây tại đó giống hệt cây kia? Dùng lại bài 2. Đề gốc: https://leetcode.com/problems/subtree-of-another-tree/. Cây
   `(3, (4, 1, 2), 5)` chứa `(4, 1, 2)`; cây `(3, (4, 1, (2, 0, None)), 5)` thì không. Kết quả: `True`, `False`.

# Khác ở Java và Node.js

**Java**: hàm lồng nhau không có; dùng trường của lớp (`private int best;`) để ghi đáp án và nhớ đặt lại về 0 ở đầu mỗi lần gọi. LeetCode có thể dùng lại một đối tượng cho nhiều test.

**Node.js**: hàm lồng nhau gán được biến ngoài khai báo bằng `let`, không cần từ khóa riêng.

# Lỗi hay gặp

## 1. Chỉ tính đường kính tại gốc

Đoạn này sai với cây lệch (`wrong_root_only.py`):

```python
from depth_and_diameter import diameter, max_depth, tree

root = tree((1, (2, (3, (4, 5, None), None), (6, (7, 8, None), None)), None))
print("Tại gốc:", max_depth(root.left) + max_depth(root.right))
print("Đúng:", diameter(root))
```

Kết quả:

```text
Tại gốc: 4
Đúng: 6
```

Vì sao: đường dài nhất rẽ ở nút 2: ba cạnh xuống 5, ba cạnh xuống 8. Cách sửa: cập nhật ở mọi nút.

## 2. Quên cây rỗng

Sai (`broken_no_base.py`):

```python
from depth_and_diameter import tree


def max_depth(node):
    return 1 + max(max_depth(node.left), max_depth(node.right))


max_depth(tree(1))
```

Lỗi thật:

```text
AttributeError: 'NoneType' object has no attribute 'left'
```

Vì sao: con của lá là `None`. Cách sửa: `if node is None: return 0` ở dòng đầu.

## 3. So cây con bằng giá trị gốc

Bài 572: thấy hai gốc cùng giá trị rồi kết luận luôn là sai; cùng gốc mà bên dưới khác thì phải tìm tiếp ở nơi khác. Cách sửa: `same(node, sub) or tìm bên trái or tìm bên phải`.

# Tóm tắt

- Khuôn: cây rỗng trả lời gì, hỏi hai con, ghép.
- Phân biệt thứ trả về cho cha và đáp án ghi lại ở mỗi nút.
- Gộp nhiều phép tính vào một lượt để giữ O(n).

Bài tiếp theo: `025-heap` — lấy phần tử lớn nhất hoặc nhỏ nhất liên tục.
