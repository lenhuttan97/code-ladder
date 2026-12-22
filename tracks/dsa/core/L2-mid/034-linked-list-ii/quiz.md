# Quiz: Danh sách liên kết nâng cao

Trả lời mà không mở lại bài.

1. Nút giả giải quyết vấn đề gì? Vì sao trả về `dummy.next` chứ không phải `head`?
2. Muốn xóa nút thứ `n` từ cuối, con trỏ sau phải dừng ở đâu? Vì sao không phải ở chính nút đó?
3. Kể ba bước của Reorder List.
4. Vì sao LRU cache cần danh sách liên kết **đôi**, không phải đơn?
5. Vì sao mỗi nút trong LRU phải lưu cả `key`?
6. LRU sức chứa 2: `put(1)`, `put(2)`, `get(1)`, `put(3)`. Mục nào bị bỏ?
7. Điều kiện `while a or b` (thiếu `carry`) cho kết quả gì với `5 + 5`?
8. Trong bài 287, vì sao dãy `0, nums[0], nums[nums[0]], ...` chắc chắn có vòng?

<details><summary>Đáp án gợi ý</summary>

1. Nút đầu cũng có nút đứng trước nên không phải xử lý riêng. `head` có thể đã bị xóa.
2. Ở nút ngay trước nút cần xóa, vì phải sửa `next` của nút trước.
3. Tìm giữa rồi cắt, đảo nửa sau, trộn xen kẽ.
4. Gỡ một nút trong O(1) cần biết nút trước nó. Danh sách đơn phải duyệt để tìm.
5. Khi bỏ nút cũ nhất phải xóa khóa của nó khỏi bảng băm.
6. Mục 2, vì mục 1 vừa được đọc. Sai hay gặp: mục 1.
7. `0` thay vì `10`: mất chữ số nhớ cuối cùng.
8. Có hữu hạn chỉ số và mỗi bước luôn đi tiếp được, nên phải quay lại một chỉ số đã gặp. Không giá trị nào
   bằng 0 nên không quay về điểm xuất phát.

</details>
