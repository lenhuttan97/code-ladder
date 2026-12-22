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
