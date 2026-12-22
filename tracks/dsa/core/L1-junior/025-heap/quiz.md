# Quiz: Heap

1. Khi nào heap hơn sắp xếp? Khi nào `max()` là đủ?
2. Vì sao `k` phần tử lớn nhất giữ bằng **min**-heap?
3. Độ phức tạp tìm `k` lớn nhất trong `n` số bằng heap cỡ `k`? So với sắp xếp khi `n` = 1 tỷ, `k` = 10.
4. `KthLargest(2, [5])` rồi `add(3)`, `add(9)`. Trả về gì mỗi lần?
5. Theo dõi heap (số thật) của `last_stone([5, 3, 4])`.
6. **Đoán output.**
   ```python
   import heapq
   h = [-3, -8, -5]
   heapq.heapify(h)
   print(-heapq.heappop(h), -h[0])
   ```
7. **Tìm lỗi.** `heappop` trả về số không phải nhỏ nhất, không có lỗi báo. Kiểm tra gì trước?
8. **Tìm lỗi.** Java: `new PriorityQueue<>((a, b) -> b - a)` sai với số rất lớn và rất nhỏ. Vì sao?
9. Bài nối dây: vì sao luôn nối hai sợi ngắn nhất?
10. Tìm **trung vị** khi số đến dần: có thể dùng mấy heap, mỗi heap giữ gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Khi lấy và thêm xen kẽ, hoặc chỉ cần `k` nhỏ. Lấy một lần thì `max()`.
2. Cần bỏ nhanh phần tử yếu nhất trong nhóm, tức là nhỏ nhất.
3. O(n log k), bộ nhớ O(k). Sắp xếp cần chứa cả tỷ số và O(n log n).
4. `3`, `5`.
5. 5, 4, 3 → đập 5 và 4 còn 1 → 3, 1 → còn 2.
6. `8 5`.
7. Đã gọi `heapify` chưa, hoặc có ai sửa list trực tiếp không.
8. Hiệu tràn `int` thành số trái dấu. Dùng `Integer.compare(b, a)`.
9. Sợi nối trước sẽ bị tính lại ở mọi lần nối sau, nên để sợi ngắn chịu việc đó.
10. Hai: max-heap giữ nửa nhỏ, min-heap giữ nửa lớn; trung vị nằm ở hai gốc.

</details>
