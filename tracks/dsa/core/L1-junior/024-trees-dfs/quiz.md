# Quiz: Cây nhị phân và DFS

1. Viết khuôn đệ quy trên cây từ trí nhớ.
2. Cây rỗng trả về gì cho: chiều cao, số nút, tổng giá trị, "có cân bằng không", "hai cây giống nhau"?
3. Bài đường kính: hàm trả về gì, ghi lại gì? Vì sao không trả về đường kính?
4. Đếm số lá: viết hàm. Cẩn thận với nút chỉ có một con.
5. Kiểm tra cân bằng bằng cách gọi `height` ở mọi nút tốn bao nhiêu với cây suy biến?
6. Đường kính của cây một nút là bao nhiêu? Của `(1, 2, 3)`?
7. **Tìm lỗi.** Hàm so hai cây viết `if a is None and b is None: return True`, rồi đọc ngay `a.val`. Khi nào hỏng?
8. **Tìm lỗi.** Bản Java chạy đúng test đầu, test sau ra số quá lớn. Biến `best` là trường của lớp. Nguyên nhân?
9. Độ phức tạp của bài 572 với cây `m` nút và cây con `n` nút?
10. "Tổng lớn nhất từ gốc tới một lá": viết phần ghép. Vì sao nút có một con cần chú ý?

<details>
<summary>Đáp án gợi ý</summary>

1. Rỗng thì trả lời; hỏi trái; hỏi phải; ghép.
2. 0; 0; 0; có; giống nhau.
3. Trả về chiều cao, ghi lại `trái + phải` lớn nhất. Cha cần chiều cao để tính tiếp, không dùng được đường kính của con.
4. ```python
   def count_leaves(node):
       if node is None:
           return 0
       if node.left is None and node.right is None:
           return 1
       return count_leaves(node.left) + count_leaves(node.right)
   ```
5. O(n²).
6. 0; 2.
7. Khi đúng một bên là `None`. Thêm `if a is None or b is None: return False`.
8. Không đặt lại `best = 0` giữa các lần gọi.
9. O(m × n) xấu nhất.
10. `node.val + max(trái, phải)`, nhưng nếu một con là `None` thì phải lấy con còn lại, vì nút đó không phải lá.

</details>
