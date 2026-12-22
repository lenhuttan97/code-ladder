# Quiz: Sắp xếp

1. Mô tả bằng lời một bước của insertion sort với `[2, 5, 9 | 4, 1]`.
2. Mảng đã sắp sẵn: selection sort và insertion sort tốn bao nhiêu lần so? Vì sao khác nhau?
3. Vì sao merge sort là O(n log n)? `log n` và `n` đến từ đâu?
4. Khi nào quick sort thành O(n²)? Cách phòng?
5. Sắp xếp ổn định là gì? Cho một tình huống cần nó.
6. Trộn `[1, 4, 6]` và `[2, 4]`: viết thứ tự lấy, ghi rõ số 4 nào ra trước.
7. **Đoán output.** Sau `partition` với chốt là phần tử cuối: `[7, 2, 9, 4, 5]`.
8. **Tìm lỗi.** Trong `merge`, đổi `<=` thành `<`. Kết quả còn đúng thứ tự không? Mất gì?
9. **Tìm lỗi.** Trong JavaScript, `[3, 20, 100].sort()` cho `[100, 20, 3]`. Vì sao?
10. Dữ liệu lớn hơn bộ nhớ, đọc từng phần từ đĩa. Thuật toán nào hợp nhất, vì sao?

<details>
<summary>Đáp án gợi ý</summary>

1. Cất 4 ra, dời 9 và 5 sang phải, đặt 4 sau 2: `[2, 4, 5, 9 | 1]`.
2. Selection: khoảng n²/2, vì luôn quét hết phần còn lại. Insertion: n − 1, vì mỗi phần tử chỉ so một lần.
3. Chia đôi được log n tầng; mỗi tầng trộn tổng cộng n phần tử.
4. Chốt luôn là nhỏ nhất hoặc lớn nhất, ví dụ mảng đã sắp mà lấy phần tử cuối. Chọn chốt ngẫu nhiên.
5. Phần tử bằng nhau giữ thứ tự cũ. Sắp theo tên, rồi theo lớp: trong lớp tên vẫn có thứ tự.
6. 1, 2, 4 (trái), 4 (phải), 6.
7. `[2, 4, 5, 7, 9]`: nhỏ hơn 5 là 2, 4 được dồn lên đầu, rồi chốt đổi chỗ với 9. Theo từng bước: `[2,7,9,4,5]`, `[2,4,9,7,5]`, đổi chốt thành
   `[2,4,5,7,9]`.
8. Vẫn đúng thứ tự, nhưng phần tử bằng nhau bên phải ra trước: mất tính ổn định.
9. So theo chuỗi: `"100" < "20" < "3"`. Đưa hàm so `(a, b) => a - b`.
10. Merge sort: trộn chỉ cần đọc lần lượt từ đầu mỗi dãy.

</details>
