---
title: "Duyệt cây theo tầng và cây nhị phân tìm kiếm"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/024-trees-dfs
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
  - https://leetcode.com/problems/binary-tree-level-order-traversal/
  - https://leetcode.com/problems/binary-tree-right-side-view/
  - https://leetcode.com/problems/count-good-nodes-in-binary-tree/
  - https://leetcode.com/problems/validate-binary-search-tree/
  - https://leetcode.com/problems/kth-smallest-element-in-a-bst/
  - https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Duyệt cây theo từng tầng bằng hàng đợi và biết tầng kết thúc ở đâu.
2. Truyền thông tin từ trên xuống qua tham số đệ quy.
3. Kiểm tra BST đúng cách bằng khoảng cho phép.
4. Dùng thứ tự của BST để tìm tổ tiên chung và phần tử nhỏ thứ `k` mà không duyệt cả cây.

# Giải thích

Bài 024 dùng DFS và gom kết quả **từ dưới lên**: chiều cao của cây lấy từ chiều cao hai cây con. Bài này thêm
hai cách nhìn.

## BFS: theo tầng

DFS đi hết một nhánh rồi mới sang nhánh khác. **BFS** đi hết tầng này rồi mới sang tầng sau, nhờ hàng đợi. Lúc
bắt đầu một tầng, hàng đợi chứa **đúng** các nút của tầng đó, nên `len(queue)` cho biết cần lấy ra bao nhiêu
nút.

## Truyền thông tin từ trên xuống

Có những câu hỏi mà một nút không tự trả lời được, vì phụ thuộc vào các nút phía trên. Khi đó, tham số của
hàm đệ quy mang theo thông tin của đường đi: giá trị lớn nhất đã gặp, hoặc khoảng giá trị còn được phép.

## BST: mọi nút bên trái nhỏ hơn

Trong BST, **cả cây con trái** nhỏ hơn gốc, và cả cây con phải lớn hơn gốc. Hai hệ quả:

- Duyệt inorder (trái, gốc, phải) cho dãy tăng dần.
- So với gốc là biết phải đi bên nào, nên mỗi bước bỏ được một nửa cây nếu cây cân bằng.

# Ví dụ

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 102. Binary Tree Level Order Traversal

Đề (tóm tắt): trả về giá trị các nút, mỗi tầng một danh sách. Đề gốc: https://leetcode.com/problems/binary-tree-level-order-traversal/

```python
def level_order(root: TreeNode | None) -> list[list[int]]:
    levels = []
    queue = deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            queue.extend(child for child in (node.left, node.right) if child)
        levels.append(level)
    return levels
```

`range(len(queue))` được tính **một lần** trước khi lặp, nên các nút con vừa thêm không bị tính vào tầng hiện
tại. Thời gian O(n), bộ nhớ O(w) với `w` là tầng rộng nhất.

Bài **199. Binary Tree Right Side View** (https://leetcode.com/problems/binary-tree-right-side-view/) hỏi các nút nhìn thấy từ bên phải. Đó là nút cuối mỗi tầng:

```python
def right_side_view(root: TreeNode | None) -> list[int]:
    return [level[-1] for level in level_order(root)]
```

### 98. Validate Binary Search Tree

Đề (tóm tắt): kiểm tra cây có phải BST không. Đề gốc: https://leetcode.com/problems/validate-binary-search-tree/

So mỗi nút với hai con là chưa đủ. Mỗi nút phải nằm trong một **khoảng** do mọi tổ tiên quy định. Rẽ trái thì
cận trên hạ xuống, rẽ phải thì cận dưới nâng lên.

```python
def is_valid_bst(root: TreeNode | None) -> bool:
    def within(node: TreeNode | None, low: float, high: float) -> bool:
        if node is None:
            return True
        return (
            low < node.val < high
            and within(node.left, low, node.val)
            and within(node.right, node.val, high)
        )

    return within(root, float("-inf"), float("inf"))
```

### 235. Lowest Common Ancestor of a BST

Đề (tóm tắt): tìm nút thấp nhất có cả `p` và `q` bên dưới (một nút được tính là tổ tiên của chính nó). Đề gốc:
https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

Đi từ gốc. Còn cùng phía thì đi tiếp; nút đầu tiên mà `p` và `q` **tách ra hai phía**, hoặc trùng một trong
hai, là đáp án.

```python
def lowest_common_ancestor(root: TreeNode, p: int, q: int) -> TreeNode:
    node = root
    while True:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node
```

Thời gian O(h) với `h` là chiều cao. Lời giải nhận giá trị thay vì nút để test gọn hơn.

## Cùng làm (We Do): 1448. Count Good Nodes in Binary Tree

Đề (tóm tắt): một nút là "tốt" nếu trên đường từ gốc tới nó không có giá trị nào lớn hơn nó. Đếm số nút tốt.
Đề gốc: https://leetcode.com/problems/count-good-nodes-in-binary-tree/

```python
def count(node, highest):
    if node is None:
        return ____
    highest = ____
    return (____) + count(node.left, highest) + count(node.right, highest)
```

Gợi ý: sau khi cập nhật `highest`, dấu hiệu nào cho biết nút này không thua ai phía trên?

Đáp án:

```python
def good_nodes(root: TreeNode | None) -> int:
    def count(node: TreeNode | None, highest: float) -> int:
        if node is None:
            return 0
        highest = max(highest, node.val)
        return (node.val == highest) + count(node.left, highest) + count(node.right, highest)

    return count(root, float("-inf"))
```

## Tự làm (You Do)

1. **230. Kth Smallest Element in a BST** (https://leetcode.com/problems/kth-smallest-element-in-a-bst/): dừng ngay khi đếm đủ `k`, không duyệt hết cây.
2. **105. Construct Binary Tree from Preorder and Inorder** (https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/): giá trị đầu tiên của preorder là gì?
   Vị trí của nó trong inorder chia cây thế nào?
3. Trả về trung bình của mỗi tầng. Sửa dòng nào trong `level_order`?

Lời giải bài 1 và 2:

```python
def kth_smallest(root: TreeNode | None, k: int) -> int:
    path: list[TreeNode] = []
    node = root
    while True:
        while node:
            path.append(node)
            node = node.left
        node = path.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    position = {value: i for i, value in enumerate(inorder)}
    values = iter(preorder)

    def build(low: int, high: int) -> TreeNode | None:
        if low > high:
            return None
        root = TreeNode(next(values))
        middle = position[root.val]
        root.left = build(low, middle - 1)
        root.right = build(middle + 1, high)
        return root

    return build(0, len(inorder) - 1)
```

Trong `build_tree`, `position` tra vị trí trong O(1). Gọi `inorder.index(...)` ở mỗi nút sẽ thành O(n²). Phải
dựng cây con trái **trước**, vì preorder liệt kê hết bên trái rồi mới tới bên phải.

# Khác ở Java và Node.js

**Java**: dùng `ArrayDeque` làm hàng đợi; nó không nhận `null`, nên phải kiểm tra trước khi thêm. Với bài 98,
dùng `Long.MIN_VALUE` và `Long.MAX_VALUE`, vì giá trị nút có thể bằng `Integer.MIN_VALUE`. Trong vòng `for`, lưu
`int size = queue.size()` trước: viết `i < queue.size()` thì cận thay đổi khi thêm nút con.

**Node.js**: `queue.shift()` trên mảng phải dời các phần tử còn lại. Với cây lớn, dựng mảng `next` cho tầng sau
rồi thay cả hàng đợi. Lỗi `i < queue.length` giống Java.

# Lỗi hay gặp

Cây có gốc 5, con trái 3, và 9 là con phải của 3:

```
children only: True
with bounds:   False
```

1. **Chỉ so nút với hai con** (`bst_checks_children_only`): 9 lớn hơn 3 nên lọt qua, dù nó nằm bên trái 5. Sửa:
   truyền khoảng cho phép.
2. **Cho phép giá trị bằng nhau.** Đề 98 yêu cầu lớn hơn hoặc nhỏ hơn hẳn, nên dùng `<`, không dùng `<=`.
3. **Dùng `list.pop(0)` làm hàng đợi.** Kết quả đúng nhưng mỗi lần lấy ra tốn O(n). Dùng `deque.popleft()`.

# Tóm tắt

- BFS theo tầng: chốt `len(queue)` trước, rồi lấy ra đúng chừng đó nút.
- Thông tin từ tổ tiên đi xuống qua tham số đệ quy.
- BST là điều kiện trên cả cây con, nên phải kiểm tra bằng khoảng.
- Inorder của BST tăng dần: dùng cho phần tử nhỏ thứ `k`.
- Preorder cho biết gốc, inorder cho biết bên trái gồm những ai.

Bài tiếp theo: `036-tries`, một loại cây mà mỗi cạnh là một chữ cái.
