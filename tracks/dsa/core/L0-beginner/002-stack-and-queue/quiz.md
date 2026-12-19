# Quiz: Stack và queue

1. LIFO và FIFO là viết tắt của gì? Cấu trúc nào ứng với mỗi cái?
2. Kể các thao tác chính của stack và của queue. Chi phí Big-O của chúng là bao
   nhiêu?
3. Underflow và overflow là gì? Cho một ví dụ của mỗi lỗi.
4. Call stack là gì? Khi hàm `A` gọi `B`, rồi `B` gọi `C`, hàm nào xong trước?
   Vì sao?
5. Vì sao đệ quy không có điểm dừng dẫn tới lỗi stack overflow?
6. Stack rỗng. Làm lần lượt: `push(A)`, `push(B)`, `pop()`, `push(C)`,
   `push(D)`, `pop()`, `pop()`. Các phần tử ra theo thứ tự nào? Stack còn gì?
7. Làm lại dãy ở câu 6 với queue (`push` → `enqueue`, `pop` → `dequeue`).
   Các phần tử ra theo thứ tự nào? Queue còn gì?
8. Dùng stack kiểm tra `( [ ] )` và `( [ ) ]`. Mô tả từng bước và cho biết
   chuỗi nào hợp lệ.
9. Dựng queue trên mảng mà mỗi lần `dequeue` lại dời mọi phần tử lên một ô thì
   sai ở đâu? Mảng vòng sửa chuyện đó thế nào?
10. Chọn stack hay queue: (a) nút Back của trình duyệt; (b) hàng lệnh in của
    máy in văn phòng; (c) Ctrl+Z; (d) tổng đài chăm sóc khách hàng.
11. Python: vì sao không nên dùng `list.pop(0)` để làm queue? Nên dùng gì?

<details>
<summary>Đáp án gợi ý</summary>

1. LIFO: *Last In, First Out*, vào sau ra trước, là stack. FIFO: *First In,
   First Out*, vào trước ra trước, là queue.
2. Stack: `push`, `pop`, `peek`. Queue: `enqueue`, `dequeue`, `peek`. Tất cả
   đều `O(1)`.
3. Underflow: lấy ra từ cấu trúc rỗng (ví dụ `pop` stack rỗng). Overflow: thêm
   vào cấu trúc dựng trên mảng cố định đã đầy.
4. Call stack là stack máy tính dùng để nhớ các hàm đang chạy dở và chỗ quay
   về. `C` xong trước, rồi `B`, rồi `A`: hàm gọi sau cùng nằm trên đỉnh nên
   được `pop` trước (LIFO).
5. Mỗi lần gọi hàm `push` một hộp lên call stack. Không có điểm dừng thì hộp
   chồng mãi, tới khi hết bộ nhớ dành cho stack.
6. Ra theo thứ tự `B`, `D`, `C`. Stack còn `[A]`.
7. Ra theo thứ tự `A`, `B`, `C`. Queue còn `[D]`.
8. Gặp ngoặc mở thì `push`; gặp ngoặc đóng thì `pop` và so có cùng loại không.
   `( [ ] )`: push `(`, push `[`, gặp `]` pop ra `[` khớp, gặp `)` pop ra `(`
   khớp, stack rỗng: hợp lệ. `( [ ) ]`: push `(`, push `[`, gặp `)` pop ra `[`
   không khớp: không hợp lệ.
9. Mỗi lần `dequeue` phải dời `n` phần tử: `O(n)`. Mảng vòng giữ chỉ số `head`
   và `tail`, chỉ tăng chỉ số chứ không dời ai; tới cuối mảng thì quay về ô
   đầu. `dequeue` còn `O(1)`.
10. (a) Stack. (b) Queue. (c) Stack. (d) Queue.
11. `list.pop(0)` phải dời mọi phần tử còn lại lên một ô: `O(n)` mỗi lần. Dùng
    `collections.deque` với `append` và `popleft`, đều `O(1)`.

</details>
