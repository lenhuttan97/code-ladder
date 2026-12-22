# Quiz: Đồ thị, BFS và DFS

1. Đồ thị 1 triệu đỉnh, mỗi đỉnh khoảng 10 cạnh. Danh sách kề và ma trận kề cần cỡ bao nhiêu ô? Chọn cái nào?
2. Vì sao cây không cần `visited` mà đồ thị thì cần?
3. BFS dùng cấu trúc nào, DFS dùng cấu trúc nào?
4. Vì sao lần đầu BFS gặp một đỉnh là đường ít cạnh nhất?
5. Đồ thị `A: [B, C]`, `B: [A, D]`, `C: [A, D]`, `D: [B, C]`. Viết thứ tự thăm của BFS và DFS từ A.
6. Dùng `came_from = {A: None, B: A, C: A, D: B}`, dựng đường từ A tới D.
7. Vì sao đánh dấu đã thăm ngay khi cho vào queue?
8. **Tìm lỗi.** Dùng DFS để tìm đường ngắn nhất. Cho một đồ thị 3 đỉnh làm nó sai.
9. **Tìm lỗi.** `KeyError: 'D'` khi duyệt, dù có cạnh C–D. Vì sao?
10. Chọn BFS hay DFS: (a) số lượt chuyển xe ít nhất; (b) mê cung có lối ra không; (c) đếm nhóm bạn tách rời.

<details>
<summary>Đáp án gợi ý</summary>

1. Khoảng 10–20 triệu so với một nghìn tỷ. Danh sách kề.
2. Cây không có vòng và mỗi nút chỉ có một đường từ cha xuống; đồ thị có thể quay lại.
3. Queue; stack hoặc đệ quy.
4. Nó thăm hết các đỉnh cách k cạnh rồi mới tới k + 1.
5. BFS: A, B, C, D. DFS: A, B, D, C.
6. D ← B ← A, đảo lại: A, B, D.
7. Để một đỉnh không vào queue nhiều lần do nhiều hàng xóm cùng thêm.
8. Tam giác A–B, B–C, A–C với `A: [B, C]`: DFS tới C qua B (2 cạnh) thay vì đi thẳng (1 cạnh).
9. Chỉ ghi cạnh một chiều, D không phải khóa trong dict. Ghi cả hai chiều.
10. (a) BFS; (b) cả hai đều được; (c) cả hai đều được.

</details>
