# Quiz: Stack, queue, deque

1. Vì sao đỉnh stack đặt ở cuối mảng, không ở đầu?
2. Mảng vòng tránh dời phần tử bằng cách nào?
3. `capacity = 6`, `head = 4`, `size = 5`. Phần tử thứ 0, 2, 4 nằm ở ô nào?
4. `_grow` của mảng vòng vì sao không chép thẳng mảng cũ?
5. `-1 % 8` trong Python bằng bao nhiêu? Trong Java và JavaScript thì sao, và sửa thế nào?
6. **Đoán output.**
   ```python
   from collections import deque
   d = deque([1, 2, 3])
   d.appendleft(0)
   d.pop()
   d.append(9)
   print(d.popleft(), list(d))
   ```
7. **Tìm lỗi.** Chương trình đúng với 100 phần tử, chậm hẳn với 200000. Trong code có `queue.pop(0)`. Giải thích và sửa.
8. Queue bằng hai stack: vì sao một lần lấy có thể tốn O(n) mà khấu hao vẫn O(1)?
9. Chọn cấu trúc: (a) hoàn tác Ctrl+Z; (b) hàng chờ in; (c) giữ 10 thông báo mới nhất.
10. Trong Java nên dùng lớp nào cho stack? Vì sao không dùng `Stack`?

<details>
<summary>Đáp án gợi ý</summary>

1. Thêm và lấy ở cuối mảng động là O(1); ở đầu phải dời mọi phần tử.
2. Giữ nguyên phần tử, đổi chỉ số `head`; đi quá cuối thì quay về ô 0.
3. Ô 4, ô 0, ô 2.
4. Phần quay vòng ở đầu mảng cũ sẽ đứng trước phần tử đầu hàng; phải xếp lại theo thứ tự hàng.
5. `7`. Java và JavaScript cho `-1`; viết `(head - 1 + capacity) % capacity`.
6. `0 [1, 2, 9]`.
7. Mỗi `pop(0)` dời cả danh sách, tổng O(n²). Dùng `deque` và `popleft()`.
8. Mỗi phần tử chỉ bị đổ từ `inbox` sang `outbox` đúng một lần, tổng 2n thao tác cho n phần tử.
9. (a) Stack; (b) queue; (c) deque có giới hạn.
10. `ArrayDeque`. `Stack` là lớp cũ, tài liệu Java khuyên thay bằng `Deque`.

</details>
