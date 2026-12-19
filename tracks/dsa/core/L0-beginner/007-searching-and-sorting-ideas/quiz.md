# Quiz: Tìm kiếm và sắp xếp

1. Tìm nhị phân cần hai điều kiện gì? Vì sao không dùng được trên danh sách liên
   kết?
2. Danh sách 1.000.000 tên đã sắp xếp. Tìm nhị phân cần khoảng bao nhiêu lần so?
   Tìm lần lượt xấu nhất bao nhiêu?
3. Selection sort làm gì ở mỗi lượt? Vì sao nó tốn `O(n²)` kể cả khi dãy đã sắp
   xếp sẵn?
4. Insertion sort nhanh nhất với dãy thế nào, chậm nhất với dãy thế nào?
5. Ba bước của chia để trị là gì? Trường hợp cơ sở của quicksort là gì?
6. Chạy selection sort với `[7, 3, 9, 1, 5]`. Ghi dãy sau mỗi lượt.
7. Chạy quicksort với `[4, 7, 2, 9, 1, 6]`, lấy phần tử đầu làm mốc. Vẽ cây chia.
8. Tìm 18 trong `[3, 10, 18, 29, 33, 42, 55, 71]` bằng tìm nhị phân (lấy phần tử
   giữa bên trái khi có hai phần tử giữa). Ghi các phần tử đã so.
9. Quicksort lấy phần tử đầu làm mốc chạy với dãy `[1, 2, 3, 4, 5, 6, 7, 8]` thì
   cây chia có mấy tầng? Vì sao chậm? Chữa thế nào?
10. Cần tra 10.000 lần trên cùng một danh sách 1.000.000 số. Nên sắp xếp trước rồi
    tìm nhị phân, hay tìm lần lượt mỗi lần? Còn nếu chỉ tra 1 lần?
11. Trong JavaScript, `[10, 9, 1, 100].sort()` cho ra gì? Vì sao?

<details>
<summary>Đáp án gợi ý</summary>

1. Dữ liệu đã sắp xếp, và nhảy thẳng được tới phần tử giữa. Danh sách liên kết
   phải đi từng nút từ `head` mới tới giữa, tốn `O(n)`.
2. Khoảng 20 lần (2²⁰ ≈ 1.000.000). Tìm lần lượt xấu nhất 1.000.000 lần.
3. Tìm phần tử nhỏ nhất trong phần chưa xếp và đưa nó lên đầu phần đó. Lượt nào
   cũng phải xét hết phần còn lại mới chắc ai nhỏ nhất, nên luôn khoảng `n²/2` lần
   so, dù dãy đã xếp hay chưa.
4. Nhanh nhất với dãy đã sắp xếp (`O(n)`: mỗi phần tử so một lần). Chậm nhất với
   dãy xếp ngược (`O(n²)`: mỗi phần tử phải đi về tận đầu).
5. Chia, trị (giải các bài nhỏ bằng đệ quy), gộp. Trường hợp cơ sở của quicksort:
   dãy rỗng hoặc 1 phần tử, trả về ngay.
6. Lượt 1: `[1, 3, 9, 7, 5]`. Lượt 2: `[1, 3, 9, 7, 5]` (3 đã đúng chỗ). Lượt 3:
   `[1, 3, 5, 7, 9]`. Lượt 4: `[1, 3, 5, 7, 9]`.
7. Kết quả `[1, 2, 4, 6, 7, 9]`:

   ```
   [4, 7, 2, 9, 1, 6]      mốc 4
   ├── trái  [2, 1]        mốc 2
   │   ├── trái  [1]       xong
   │   └── phải  []        xong
   └── phải  [7, 9, 6]     mốc 7
       ├── trái  [6]       xong
       └── phải  [9]       xong
   ```

8. So 29 (18 < 29, giữ nửa trái `[3, 10, 18]`), so 10 (18 > 10, giữ `[18]`), so
   18: thấy. 3 lần so.
9. 7 tầng. Mốc nào cũng là số nhỏ nhất nên phe trái rỗng, phe phải chỉ bớt một
   phần tử; mỗi tầng tốn `O(n)`, khoảng `n` tầng: `O(n²)`. Chữa: chọn mốc ngẫu
   nhiên.
10. Tra 10.000 lần: sắp xếp một lần (`n log n` ≈ 2 × 10⁷ bước) rồi mỗi lần tìm
    khoảng 20 bước, rẻ hơn nhiều so với 10.000 × 1.000.000 = 10¹⁰ bước tìm lần
    lượt. Tra 1 lần: tìm lần lượt (`O(n)`) rẻ hơn sắp xếp (`O(n log n)`).
11. `[1, 10, 100, 9]`. Mặc định `sort()` đổi số thành chuỗi rồi so theo thứ tự ký
    tự: `"10"` đứng trước `"9"` vì `"1"` < `"9"`. Phải viết
    `sort((a, b) => a - b)`.

</details>
