# Quiz: Cây nhị phân và BST

1. Viết trình tự ba việc của preorder, inorder, postorder.
2. Muốn in giá trị BST tăng dần, dùng thứ tự nào? Giảm dần thì sửa gì?
3. Tính dung lượng một thư mục gồm mọi thư mục con: thứ tự nào, vì sao?
4. Vẽ BST khi thêm lần lượt 8, 3, 10, 1, 6. Cao mấy tầng?
5. Từ cây câu 4, xóa 8. Giá trị nào lên thay? Vẽ lại.
6. Vì sao giá trị nhỏ nhất của nhánh phải không bao giờ có con trái?
7. Thêm 1..1000 tăng dần rồi tìm 1000 tốn mấy bước? Cây cân bằng thì sao?
8. **Tìm lỗi.** Hàm kiểm tra BST chỉ so mỗi nút với hai con. Cho một cây làm nó sai.
9. **Tìm lỗi.** `insert(root, 3)` khi `root` là `None` không tạo ra cây. Vì sao, gọi thế nào cho đúng?
10. Trong Java, khi nào chọn `TreeMap` thay cho `HashMap`?

<details>
<summary>Đáp án gợi ý</summary>

1. Nút-trái-phải; trái-nút-phải; trái-phải-nút.
2. Inorder. Đi phải trước, rồi nút, rồi trái.
3. Postorder: phải biết dung lượng các con trước khi cộng cho cha.
4. Gốc 8; trái 3 (con 1 và 6); phải 10. Ba tầng.
5. 10, nhỏ nhất của nhánh phải. Gốc 10, trái 3 (1, 6), không còn nhánh phải.
6. Nếu có con trái thì con đó còn nhỏ hơn, trái với việc nó nhỏ nhất.
7. 1000 bước; khoảng 10.
8. `5(3(None, 9), 8)`: 9 đúng với 3 nhưng sai với 5.
9. Hàm trả về gốc mới, chỗ gọi phải nhận: `root = insert(root, 3)`.
10. Khi cần duyệt theo thứ tự khóa, hoặc tìm khóa gần nhất, và chấp nhận O(log n) thay cho O(1).

</details>
