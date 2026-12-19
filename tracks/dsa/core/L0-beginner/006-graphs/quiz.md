# Quiz: Đồ thị

1. Đồ thị khác cây ở những điểm nào? Khi nào một đồ thị là cây?
2. Cho hai ví dụ ngoài đời: một đồ thị vô hướng và một đồ thị có hướng.
3. Đồ thị ở mục 2 có 8 đỉnh, 8 cạnh. Danh sách kề có tổng cộng bao nhiêu mục? Ma
   trận kề có bao nhiêu ô?
4. Mạng xã hội 100 triệu người, mỗi người nối trung bình 200 người. Nên lưu bằng
   danh sách kề hay ma trận kề? Vì sao?
5. BFS dùng cấu trúc dữ liệu nào để chọn đỉnh xét tiếp? Nếu thay bằng stack thì
   còn chắc tìm ra đường ít chặng nhất không?
6. Chạy BFS trên đồ thị ở mục 2 từ Lạng Sơn tới Thanh Hóa. Đường ít chặng nhất
   là gì, mấy chặng?
7. Liệt kê các lớp BFS khi xuất phát từ Lào Cai.
8. Viết ma trận kề cho 4 đỉnh Hà Nội, Hải Phòng, Ninh Bình, Lào Cai (chỉ xét
   cạnh giữa 4 đỉnh này).
9. Điều gì xảy ra nếu BFS không đánh dấu đỉnh "đã thấy" trên đồ thị ở mục 2?
10. BFS tốn bao nhiêu thời gian? Giải thích từng phần của công thức.
11. Mỗi tuyến xe có số km khác nhau. Đường BFS tìm ra có chắc ngắn nhất theo km
    không?

<details>
<summary>Đáp án gợi ý</summary>

1. Đồ thị được có vòng, không có gốc, một đỉnh không bị giới hạn "một cha". Đồ
   thị là cây khi nó liên thông (đi được giữa mọi cặp đỉnh) và không có chu trình.
2. Vô hướng: đường xe khách hai chiều giữa các tỉnh, quan hệ bạn bè hai chiều. Có
   hướng: "theo dõi" trên mạng xã hội, đường phố một chiều, môn A phải học trước
   môn B.
3. Đồ thị vô hướng nên mỗi cạnh ghi hai lần: 16 mục. Ma trận 8 × 8 = 64 ô.
4. Danh sách kề. Ma trận cần (10⁸)² = 10¹⁶ ô, gần như toàn số 0. Danh sách kề chỉ
   cần khoảng 10⁸ + 2 × 10¹⁰ mục (mỗi cạnh ghi ở hai đầu), nhỏ hơn rất nhiều.
5. Queue (vào trước ra trước). Thay bằng stack thì thành DFS: vẫn đi hết đồ thị
   nhưng lần đầu gặp đích không chắc là đường ít chặng nhất.
6. Lạng Sơn → Quảng Ninh → Hải Phòng → Ninh Bình → Thanh Hóa: 4 chặng. (Queue lần
   lượt: [Lạng Sơn] → [Quảng Ninh] → [Hải Phòng] → [Hà Nội, Ninh Bình] → [Ninh
   Bình, Lào Cai] → lấy Ninh Bình ra thì gặp Thanh Hóa.)
7. Lớp 0: Lào Cai. Lớp 1: Hà Nội. Lớp 2: Hải Phòng, Ninh Bình. Lớp 3: Quảng Ninh,
   Thanh Hóa. Lớp 4: Lạng Sơn, Vinh.
8. Thứ tự hàng/cột: Hà Nội, Hải Phòng, Ninh Bình, Lào Cai.

   ```
              HN  HP  NB  LC
   Hà Nội      0   1   1   1
   Hải Phòng   1   0   1   0
   Ninh Bình   1   1   0   0
   Lào Cai     1   0   0   0
   ```

   Ma trận đối xứng qua đường chéo vì đồ thị vô hướng.
9. Đồ thị có vòng Hà Nội → Hải Phòng → Ninh Bình → Hà Nội, nên các đỉnh cứ cho
   nhau vào queue mãi: BFS không dừng.
10. `O(V + E)`: mỗi đỉnh vào và ra queue một lần (`V`), mỗi cạnh được xét khi
    duyệt danh sách hàng xóm (`E`).
11. Không. BFS chỉ tối ưu số chặng; một đường nhiều chặng ngắn có thể ít km hơn
    một đường ít chặng dài. Cần thuật toán cho đồ thị có trọng số (Dijkstra).

</details>
