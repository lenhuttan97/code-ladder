# Quiz: Toán và ma trận

Trả lời mà không mở lại bài.

1. Hai bước để xoay ma trận 90 độ theo chiều kim đồng hồ là gì? Ngược chiều thì sao?
2. Khi chuyển vị, vì sao `col` chạy từ `row + 1`?
3. Tính `x¹⁰` bằng bình phương liên tiếp. Những lũy thừa nào được nhân vào kết quả?
4. Đọc xoắn ốc ma trận `[[1, 2], [3, 4], [5, 6]]`.
5. Ma trận nào làm lộ lỗi thiếu hai câu `if` trong `spiral_order`?
6. Đổi hàng và cột thành 0 ngay khi gặp số 0 thì sai thế nào?
7. Chữ số `a[i]` nhân `b[j]` (đếm từ trái) rơi vào những ô nào của mảng dài `len(a) + len(b)`?
8. Trong Java, `Math.abs(Integer.MIN_VALUE)` cho kết quả gì? Nó ảnh hưởng bài 50 ra sao?

<details><summary>Đáp án gợi ý</summary>

1. Chuyển vị rồi đảo từng hàng. Ngược chiều: chuyển vị rồi đảo thứ tự các hàng.
2. Để mỗi cặp ô đối xứng chỉ đổi chỗ một lần.
3. 10 = 8 + 2, nên nhân `x²` và `x⁸`.
4. `[1, 2, 4, 6, 5, 3]`.
5. Ma trận chỉ còn một hàng hoặc một cột ở vòng cuối, ví dụ `[[1, 2, 3]]`.
6. Số 0 vừa ghi bị coi là số 0 gốc và tiếp tục lan.
7. `i + j + 1` (hàng đơn vị) và `i + j` (nhớ).
8. Vẫn là số âm đó, vì tràn. Đổi dấu số mũ phải làm ở kiểu `long`.

</details>
