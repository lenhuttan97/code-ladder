# Quiz: Binary search

1. Phát biểu bất biến của bản tìm chính xác. Từ đó giải thích `high` bắt đầu là `len(a) - 1`.
2. Vì sao điều kiện là `low <= high`?
3. Mảng 1000 phần tử cần tối đa mấy lần nhìn? Một triệu thì sao?
4. `lower_bound([2, 4, 4, 8], 4)`, `(…, 5)`, `(…, 9)` trả về gì?
5. Trong `lower_bound`, vì sao `high = mid` chứ không phải `mid - 1`?
6. Liệt kê các ô được xem khi tìm 12 trong `[5, 8, 12, 20, 35, 50, 90]`.
7. **Tìm lỗi.** `low = mid` khi `a[mid] < target`. Cho một ví dụ làm nó lặp mãi.
8. **Tìm lỗi.** Bản JavaScript viết `mid = (low + high) / 2` và luôn trả về -1 với một số mảng. Vì sao?
9. Bạn cần tìm đúng **một lần** trong mảng chưa sắp xếp. Có nên sắp rồi binary search không?
10. Bạn sẽ thử những mảng nào để tin là code đúng biên?

<details>
<summary>Đáp án gợi ý</summary>

1. Nếu có, `target` nằm trong `low..high` tính cả hai đầu. Ô cuối là `len(a) - 1`.
2. `low == high` nghĩa là còn một ô chưa xem.
3. 10; 20.
4. `1`, `3`, `4`.
5. `a[mid] >= target` thì chính `mid` có thể là đáp án, không được loại.
6. Ô 3 (20), ô 1 (8), ô 2 (12).
7. `low = 0`, `high = 1`, tìm phần tử ở ô 1: `mid = 0`, `low` mãi bằng 0.
8. `mid` thành số lẻ, `a[2.5]` là `undefined`. Dùng `Math.floor`.
9. Không: sắp xếp O(n log n) đắt hơn duyệt O(n).
10. Mảng 0, 1, 2 phần tử; tìm mọi phần tử có mặt; tìm số nhỏ hơn hết, lớn hơn hết, và nằm giữa; mảng có số trùng.

</details>
