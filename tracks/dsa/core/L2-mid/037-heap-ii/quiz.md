# Quiz: Heap nâng cao

Trả lời mà không mở lại bài.

1. Vì sao giữ `k` số lớn nhất lại dùng **min**-heap?
2. Một luồng số vô hạn, lúc nào cũng cần biết 100 số lớn nhất. So sánh heap với sắp xếp lại.
3. Độ phức tạp của mẫu "giữ `k` phần tử" là bao nhiêu? Khi `k` bằng `n` thì so với sắp xếp ra sao?
4. Tính tay `least_interval(["A", "A", "B", "B"], 2)`.
5. Trộn 5 danh sách, mỗi danh sách một triệu phần tử. Heap chứa tối đa mấy phần tử?
6. Sau `heapify([5, 1, 4])`, phần tử nào chắc chắn đúng vị trí?
7. `heappush(heap, (priority, task))` đôi khi báo `TypeError`. Khi nào, và sửa thế nào?
8. Bài Task Scheduler: vì sao ưu tiên loại việc còn nhiều nhất?

<details><summary>Đáp án gợi ý</summary>

1. Khi thừa phải bỏ số nhỏ nhất trong nhóm, và min-heap cho số đó ngay ở đỉnh.
2. Heap 100 phần tử: mỗi số mới O(log 100). Sắp lại thì phải nhớ mọi số và càng lúc càng chậm.
3. O(n log k). Khi `k = n` thì O(n log n), không hơn sắp xếp.
4. `A B _ A B`: 5.
5. 5, mỗi danh sách góp một phần tử đầu.
6. Chỉ phần tử nhỏ nhất, ở vị trí 0.
7. Khi hai `priority` bằng nhau và `task` không so được. Chèn số thứ tự vào giữa.
8. Nó cần nhiều khoảng cách nhất; để dồn về cuối thì phải chờ rỗi nhiều.

</details>
