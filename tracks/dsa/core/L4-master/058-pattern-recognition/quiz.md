# Quiz: Nhận diện dạng bài

Trả lời mà không mở lại bài.

1. Đề cho n ≤ 20. Độ phức tạp nào chấp nhận được, và nó gợi ý pattern gì?
2. n = 100 000. Vì sao loại được O(n²) ngay?
3. Cửa sổ trượt cần điều kiện gì? Cho một mảng khiến nó đếm sai tổng.
4. Đề hỏi "tốc độ ăn nhỏ nhất để ăn hết trong H giờ". Pattern nào? Điều kiện của nó phát biểu ra sao?
5. Khi nào BFS **không** cho đường đi tốt nhất? Thay bằng gì?
6. Trong lời giải tổng tiền tố, bỏ `{0: 1}` thì đoạn con nào bị đếm thiếu?
7. Đề: "mỗi môn học có môn tiên quyết, xếp được lịch không?" Nêu pattern và trường hợp trả lời "không".
8. Vì sao ôn trộn dạng khó chịu hơn nhưng có ích hơn làm 10 bài cùng dạng?

<details><summary>Đáp án gợi ý</summary>

1. O(2ⁿ), khoảng một triệu trường hợp: quay lui, tập con, hoặc DP trên bitmask.
2. 10¹⁰ phép tính, vượt xa mức 10⁷–10⁸ mỗi giây.
3. Thêm phần tử thì đại lượng theo dõi đi một chiều, bớt thì đi chiều ngược lại. Với `[3, -1, 1, 2]` và tổng 3, cửa sổ chỉ thấy 2 trong 3 đoạn.
4. Tìm nhị phân trên đáp án. Tốc độ x ăn kịp thì mọi tốc độ lớn hơn cũng kịp.
5. Khi các cạnh có giá khác nhau. Dùng Dijkstra nếu giá không âm. Sai thường gặp: nghĩ ít cạnh nhất là rẻ nhất.
6. Những đoạn bắt đầu từ chỉ số 0.
7. Sắp xếp topo; trả lời "không" khi đồ thị có vòng.
8. Làm cùng dạng thì đã biết trước phải dùng gì. Trộn dạng buộc phải chọn, đúng việc cần làm khi gặp đề lạ.

</details>
