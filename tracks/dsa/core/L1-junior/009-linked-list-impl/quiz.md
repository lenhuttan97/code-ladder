# Quiz: Danh sách liên kết

1. Vẽ các mũi tên trước và sau khi chèn X giữa A và B. Bước nào phải làm trước?
2. Vì sao xóa một nút trong danh sách đơn cần biết nút đứng trước?
3. `tail` giúp thao tác nào nhanh hơn? Khi nào phải cập nhật nó?
4. Danh sách đôi được gì, mất gì so với danh sách đơn?
5. Nút giả loại bỏ những trường hợp riêng nào?
6. Đọc phần tử thứ 500 của danh sách 1000 phần tử tốn mấy bước? Mảng động thì sao?
7. **Đoán output.** `Node` như trong bài:
   ```python
   a = Node(1)
   b = Node(2, a)
   c = Node(3, b)
   print(c.next.next.value)
   ```
8. **Tìm lỗi.** Đếm số nút nhưng luôn thiếu 1:
   ```python
   count = 0
   current = head
   while current.next is not None:
       count += 1
       current = current.next
   ```
   Danh sách trống thì còn hỏng thế nào?
9. **Tìm lỗi.** Trong Java, duyệt `LinkedList` 100000 phần tử bằng `list.get(i)` rất chậm. Vì sao?
10. Chọn cấu trúc: (a) đọc ngẫu nhiên nhiều; (b) thêm và bớt ở đầu liên tục; (c) gỡ một mục đang cầm sẵn khỏi giữa danh sách.

<details>
<summary>Đáp án gợi ý</summary>

1. `X.next = B` trước, rồi `A.next = X`.
2. Phải sửa `next` của nút trước, mà từ một nút không quay lại được.
3. Thêm cuối. Cập nhật khi thêm cuối, khi xóa nút cuối, khi danh sách từ trống thành có hoặc ngược lại.
4. Gỡ một nút O(1) và đi được hai chiều; tốn thêm một mũi tên mỗi nút và phải sửa nhiều mũi tên hơn.
5. Danh sách trống, chèn/xóa ở đầu, chèn/xóa ở cuối.
6. Khoảng 500 bước; mảng động 1 bước.
7. `1`.
8. Dừng ở nút cuối mà chưa đếm nó. Trống thì `head` là `None`, `head.next` báo `AttributeError`. Dùng
   `while current is not None:`.
9. Mỗi `get(i)` đi lại từ đầu (hoặc cuối), tổng O(n²). Dùng vòng for-each.
10. (a) Mảng động; (b) danh sách liên kết hoặc deque; (c) danh sách đôi.

</details>
