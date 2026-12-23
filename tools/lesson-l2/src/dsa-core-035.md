title: Duyệt cây theo tầng và cây nhị phân tìm kiếm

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

## Ví dụ mẫu (I Do)

### 102. Binary Tree Level Order Traversal

Đề (tóm tắt): trả về giá trị các nút, mỗi tầng một danh sách. Đề gốc: @@lc 102

@@func solutions.py level_order

`range(len(queue))` được tính **một lần** trước khi lặp, nên các nút con vừa thêm không bị tính vào tầng hiện
tại. Thời gian O(n), bộ nhớ O(w) với `w` là tầng rộng nhất.

Bài **199. Binary Tree Right Side View** (@@lc 199) hỏi các nút nhìn thấy từ bên phải. Đó là nút cuối mỗi tầng:

@@func solutions.py right_side_view

### 98. Validate Binary Search Tree

Đề (tóm tắt): kiểm tra cây có phải BST không. Đề gốc: @@lc 98

So mỗi nút với hai con là chưa đủ. Mỗi nút phải nằm trong một **khoảng** do mọi tổ tiên quy định. Rẽ trái thì
cận trên hạ xuống, rẽ phải thì cận dưới nâng lên.

@@func solutions.py is_valid_bst

### 235. Lowest Common Ancestor of a BST

Đề (tóm tắt): tìm nút thấp nhất có cả `p` và `q` bên dưới (một nút được tính là tổ tiên của chính nó). Đề gốc:
@@lc 235

Đi từ gốc. Còn cùng phía thì đi tiếp; nút đầu tiên mà `p` và `q` **tách ra hai phía**, hoặc trùng một trong
hai, là đáp án.

@@func solutions.py lowest_common_ancestor

Thời gian O(h) với `h` là chiều cao. Lời giải nhận giá trị thay vì nút để test gọn hơn.

## Cùng làm (We Do): 1448. Count Good Nodes in Binary Tree

Đề (tóm tắt): một nút là "tốt" nếu trên đường từ gốc tới nó không có giá trị nào lớn hơn nó. Đếm số nút tốt.
Đề gốc: @@lc 1448

```python
def count(node, highest):
    if node is None:
        return ____
    highest = ____
    return (____) + count(node.left, highest) + count(node.right, highest)
```

Gợi ý: sau khi cập nhật `highest`, dấu hiệu nào cho biết nút này không thua ai phía trên?

Đáp án:

@@func solutions.py good_nodes

## Tự làm (You Do)

1. **230. Kth Smallest Element in a BST** (@@lc 230): dừng ngay khi đếm đủ `k`, không duyệt hết cây.
2. **105. Construct Binary Tree from Preorder and Inorder** (@@lc 105): giá trị đầu tiên của preorder là gì?
   Vị trí của nó trong inorder chia cây thế nào?
3. Trả về trung bình của mỗi tầng. Sửa dòng nào trong `level_order`?

Lời giải bài 1 và 2:

@@func solutions.py kth_smallest,build_tree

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

@@out misconceptions.py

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
=====QUIZ
# Quiz: BFS trên cây và BST

Trả lời mà không mở lại bài.

1. Trong duyệt theo tầng, vì sao phải lấy `len(queue)` trước khi thêm nút con?
2. DFS hay BFS tốn ít bộ nhớ hơn trên cây rất rộng nhưng thấp? Vì sao?
3. Cho một cây 4 nút mà nút nào cũng đúng thứ tự với con của nó nhưng không phải BST.
4. Nút nằm ở nhánh: gốc 10, rẽ trái, rẽ phải qua nút 4. Khoảng giá trị được phép của nó là gì?
5. Trong BST, tổ tiên chung của 3 và 7 có thể có giá trị 9 không? Vì sao?
6. Duyệt inorder một BST cho dãy có tính chất gì? Dùng nó để kiểm tra BST thế nào?
7. Preorder `[8, 3, 1, 6]`, inorder `[1, 3, 6, 8]`. Vẽ cây.
8. Vì sao chỉ biết preorder thì chưa dựng lại được cây nhị phân bất kỳ?

<details><summary>Đáp án gợi ý</summary>

1. Hàng đợi dài ra khi thêm con, nên không còn biết tầng hiện tại dừng ở đâu.
2. DFS: bộ nhớ theo chiều cao. BFS phải giữ cả tầng rộng nhất.
3. Gốc 5, trái 3, phải 8, con phải của 3 là 9.
4. Lớn hơn 4 và nhỏ hơn 10.
5. Không phải tổ tiên chung **thấp nhất**: 3 và 7 cùng nhỏ hơn 9 nên còn đi sang trái được.
6. Tăng dần nghiêm ngặt. Duyệt và so mỗi giá trị với giá trị trước.
7. Gốc 8, con trái 3; 3 có con trái 1 và con phải 6.
8. `[1, 2]` có thể là 2 nằm bên trái hoặc bên phải 1.

</details>
