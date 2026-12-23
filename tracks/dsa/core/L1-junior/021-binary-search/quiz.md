# Quiz: Tìm kiếm nhị phân

1. Điều kiện thật sự để dùng binary search là gì? "Đã sắp xếp" là trường hợp nào của nó?
2. Dãy `F F T T T`: `first_true` hỏi những vị trí nào?
3. Bảng 4 hàng 5 cột: phần tử có chỉ số 13 nằm ở hàng, cột nào (mọi chỉ số đánh từ 0)?
4. Vì sao phải thử bảng không vuông?
5. Tìm trong bảng 1000 × 1000 cần tối đa mấy lần nhìn?
6. Mảng xoay `[4, 5, 1, 2, 3]`: ô giữa là 1, ô cuối là 3. Nhỏ nhất nằm bên nào, tính cả ô giữa không?
7. **Tìm lỗi.** `while low <= high` cùng `high = middle` khi điều kiện đúng. Chuyện gì xảy ra?
8. **Tìm lỗi.** Câu hỏi "ngày này có mưa không?" trên 30 ngày; tìm ngày mưa đầu tiên bằng binary search. Vì sao sai?
9. Viết câu hỏi đúng/sai cho bài: tải trọng nhỏ nhất của tàu để chở hết hàng trong `d` ngày.
10. Bảng mà mỗi hàng tăng và mỗi cột tăng, nhưng đầu hàng sau **không** lớn hơn cuối hàng trước. Cách gập có dùng được không?

<details>
<summary>Đáp án gợi ý</summary>

1. Nhìn vào giữa biết chắc bỏ nửa nào. Mảng tăng dần là một trường hợp.
2. 2 (T), 1 (F), kết luận 2.
3. Hàng 2, cột 3.
4. Hàng và cột bằng nhau thì chia nhầm vẫn ra đúng.
5. 20.
6. 1 < 3 nên nửa phải tăng dần; nhỏ nhất ở bên trái, tính cả ô giữa.
7. Khi `low == high == middle` và đúng, `high` không đổi: lặp mãi.
8. Hôm nay mưa không có nghĩa mai cũng mưa; câu trả lời không "đúng mãi".
9. "Tải trọng `w` có chở hết trong `d` ngày không?" Đủ với `w` thì đủ với mọi số lớn hơn.
10. Không, nối lại không tăng dần. Cần cách khác, ví dụ đi từ góc trên phải.

</details>
