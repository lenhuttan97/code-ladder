# Quiz: Duyệt đồ thị

Trả lời mà không mở lại bài.

1. Duyệt cây không cần tập đã thăm, vì sao duyệt đồ thị thì cần?
2. Vì sao BFS cho đường ngắn nhất còn DFS thì không? Điều kiện về "giá" của mỗi bước là gì?
3. Đánh dấu khi đưa vào và khi lấy ra khác nhau thế nào? Kết quả có sai không?
4. Lưới có 1000 cổng. Tính khoảng cách từ mỗi ô tới cổng gần nhất bằng mấy lần BFS?
5. Bài Surrounded Regions: vì sao xuất phát từ biên dễ hơn xuất phát từ từng vùng?
6. Trong `clone_graph`, chuyển dòng ghi vào `copies` xuống sau khi sao chép các đỉnh kề thì sao?
7. `grid = [[0] * 3] * 3; grid[1][2] = 7; print(grid)`. Kết quả là gì?
8. Rotting Oranges trả về gì khi không có quả tươi nào? Vì sao không phải -1?

<details><summary>Đáp án gợi ý</summary>

1. Cây không có đường quay lại nút cũ. Đồ thị có vòng, nên không nhớ thì lặp mãi.
2. BFS thăm theo thứ tự số bước tăng dần. Chỉ đúng khi mọi bước có giá như nhau.
3. Khi lấy ra: một đỉnh có thể nằm trong hàng đợi nhiều lần. Kết quả thường vẫn đúng nhưng tốn thời gian và bộ nhớ hơn nhiều.
4. Một lần: đưa cả 1000 cổng vào hàng đợi từ đầu.
5. Vùng chạm biên chắc chắn an toàn; mọi vùng còn lại bị lật. Đi từ từng vùng thì phải đi hết mới biết nó có chạm biên không.
6. Hai đỉnh kề nhau gọi lẫn nhau mãi: `RecursionError`.
7. `[[0, 0, 7], [0, 0, 7], [0, 0, 7]]`.
8. 0: không có quả nào cần hỏng thêm.

</details>
