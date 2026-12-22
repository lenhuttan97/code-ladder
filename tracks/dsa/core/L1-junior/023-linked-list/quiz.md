# Quiz: Danh sách liên kết

1. Đảo danh sách cần ba biến nào, mỗi biến giữ gì?
2. Viết đúng thứ tự bốn phép gán trong vòng lặp đảo.
3. Nút giả loại bỏ trường hợp riêng nào khi ghép?
4. Vì sao con nhanh và con chậm chắc chắn gặp nhau nếu có vòng? Con nhanh có thể nhảy qua con chậm không?
5. Ghép danh sách dài `m` và `n`: thời gian và bộ nhớ thêm? So với trộn hai list.
6. Sau khi đảo `1 -> 2 -> 3`, biến `head` cũ trỏ tới đâu, `head.next` là gì?
7. **Tìm lỗi.** `while fast is not None:` với `fast = fast.next.next`. Hỏng với danh sách lẻ hay chẵn?
8. **Tìm lỗi.** Hàm ghép trả về `dummy`. Kết quả có gì thừa?
9. **Tìm lỗi.** Trong Java, dùng `slow.val == fast.val` để phát hiện vòng. Cho ví dụ báo nhầm.
10. Xóa nút đầu tiên của danh sách bằng nút giả: viết hai dòng quan trọng.

<details>
<summary>Đáp án gợi ý</summary>

1. Phần đã đảo, nút đang xét, phần chưa đảo.
2. `rest = current.next`; `current.next = done`; `done = current`; `current = rest`.
3. Nút đầu tiên của kết quả, và danh sách trống.
4. Trong vòng, mỗi lượt khoảng cách giảm đúng 1 nên phải về 0; không nhảy qua được.
5. O(m + n), O(1) vì dùng lại nút. Trộn list cần O(m + n) bộ nhớ.
6. Nút 1, giờ là nút cuối; `head.next` là `None`.
7. Lẻ: `fast` dừng ở nút cuối rồi đọc `None.next`. Chẵn thì `fast` thành `None` và dừng.
8. Nút giả ở đầu. Trả về `dummy.next`.
9. `1 -> 1` không có vòng nhưng hai nút cùng giá trị.
10. `dummy = ListNode(None, head)`; `dummy.next = head.next`, rồi trả về `dummy.next`.

</details>
