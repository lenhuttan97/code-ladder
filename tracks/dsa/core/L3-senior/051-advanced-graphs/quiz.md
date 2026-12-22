# Quiz: Đồ thị nâng cao

Trả lời mà không mở lại bài.

1. Chọn thuật toán cho mỗi đề:
   a) ít lần đổi tàu nhất;
   b) quãng đường ngắn nhất, đường dài khác nhau;
   c) vé rẻ nhất với tối đa 2 điểm dừng;
   d) kéo cáp nối mọi tòa nhà, ít tốn cáp nhất.
2. Vì sao Dijkstra được phép chốt nút vừa lấy khỏi heap? Lập luận hỏng ở đâu khi có cạnh âm?
3. Chốt nút lúc **đẩy** vào heap. Cho một đồ thị 3 nút làm lộ lỗi.
4. Bellman-Ford giới hạn số cạnh: vì sao cần bản sao ở mỗi vòng?
5. k điểm dừng thì lặp mấy vòng?
6. Prim và Dijkstra cùng chọn nút "rẻ nhất". Rẻ nhất tính theo gì ở mỗi bên?
7. Bài 778: đổi phép toán nào trong Dijkstra, và vì sao vẫn đúng?
8. Từ `["wrt", "wrf"]` rút ra được gì về bảng chữ cái? Từ `["abc", "ab"]` thì sao?
9. Đi tham lam theo chữ cái trong bài 332 hỏng ở trường hợp nào?

<details><summary>Đáp án gợi ý</summary>

1. a) BFS. b) Dijkstra. c) Bellman-Ford. d) Prim hoặc Kruskal.
2. Mọi đường khác đi qua nút xa hơn, và cạnh không âm chỉ làm dài thêm. Cạnh âm có thể làm tổng nhỏ lại sau khi đã chốt.
3. 1→2 giá 10, 1→3 giá 1, 3→2 giá 1: nút 2 bị ghi 10 thay vì 2.
4. Cập nhật tại chỗ khiến một vòng đi được nhiều cạnh liên tiếp.
5. k + 1.
6. Prim: giá tới cụm đã nối. Dijkstra: tổng từ điểm xuất phát.
7. `+` thành `max`. `max` cũng không bao giờ làm giá giảm.
8. `t` đứng trước `f`. Trường hợp sau là vô lý, không có thứ tự nào.
9. Khi nơi nhỏ nhất là ngõ cụt mà còn vé chưa dùng.

</details>
