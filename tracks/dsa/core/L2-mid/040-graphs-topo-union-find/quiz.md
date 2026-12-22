# Quiz: Topo và Union-Find

Trả lời mà không mở lại bài.

1. Mô tả thuật toán Kahn bằng ba bước. Làm sao biết có chu trình?
2. Đồ thị nào không có thứ tự topo? Một đồ thị có thể có nhiều thứ tự topo không?
3. Với cặp `[a, b]` nghĩa là "học b trước a", mũi tên trong danh sách `unlocks` đi từ đâu tới đâu?
4. `find` và `union` làm gì? Vì sao `union` phải gọi `find` trước?
5. Thêm các cạnh 1-2, 3-4, 2-3, 1-4 theo thứ tự. Cạnh nào tạo ra vòng?
6. Đồ thị vô hướng 5 đỉnh, 4 cạnh. Có chắc là cây không?
7. Vì sao "gặp lại đỉnh đã thăm" chưa đủ để kết luận có chu trình trong đồ thị có hướng?
8. Danh sách bạn bè được thêm liên tục, và cần trả lời nhanh "hai người này có quen nhau qua ai đó không?". Dùng gì?

<details><summary>Đáp án gợi ý</summary>

1. Đếm điều kiện thiếu; lấy các đỉnh thiếu 0; trừ 1 cho đỉnh phụ thuộc và lấy tiếp. Lấy được ít hơn tổng số đỉnh là có chu trình.
2. Đồ thị có chu trình. Có, khi nhiều đỉnh cùng sẵn sàng.
3. Từ `b` tới `a`.
4. `find` trả về đại diện của nhóm, `union` gộp hai nhóm. Phải nối đại diện với đại diện, nếu không sẽ làm đứt nhóm cũ.
5. 1-4: khi đó 1, 2, 3, 4 đã cùng nhóm.
6. Không: còn phải liên thông. Một vòng 4 đỉnh cộng một đỉnh rời cũng có 4 cạnh.
7. Hai đường khác nhau có thể cùng dẫn tới một đỉnh mà không có vòng (hình thoi).
8. Union-Find.

</details>
