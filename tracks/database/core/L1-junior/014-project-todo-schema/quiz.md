# Quiz: Mini-project app việc cần làm

1. Vì sao `tasks` không có cột `user_id`? Lấy chủ của một việc bằng cách nào?
2. `UNIQUE (user_id, name)` khác gì `UNIQUE (name)`?
3. Lợi ích của `done_at` so với cột đúng/sai `is_done`?
4. Vẽ lại từ trí nhớ ba bảng và hai khóa ngoại.
5. Vì sao màn hình chính dùng `LEFT JOIN`? Đổi thành `JOIN` thì mất gì?
6. `t.done_at IS NULL` đặt trong `ON` hay `WHERE`? Hậu quả khi đặt sai?
7. Xóa một dòng trong `lists` thì những dòng nào ở bảng khác bị ảnh hưởng? Do đâu?
8. **Tìm lỗi.** API trả việc theo `SELECT * FROM tasks WHERE id = ?` với `id` lấy từ địa chỉ
   trang web. Người dùng khác có thể làm gì? Sửa truy vấn thế nào?
9. Cần thêm "người được giao việc", có thể chưa giao cho ai. Thêm cột gì, ở bảng nào, ràng buộc
   nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Suy ra được qua `lists`; lưu hai nơi có thể mâu thuẫn. `JOIN lists ON lists.id =
   tasks.list_id` rồi đọc `lists.user_id`.
2. Cặp không trùng: hai người khác nhau vẫn cùng có "Nhà". `UNIQUE (name)` cấm cả hệ thống.
3. Biết cả thời điểm xong, trả lời được "tuần này xong mấy việc".
4. `users(id, email)`; `lists(id, user_id → users, name)`;
   `tasks(id, list_id → lists, title, due_on, done_at)`.
5. Để danh sách trống vẫn hiện với số 0. `JOIN` làm mất "Du lịch".
6. Trong `ON`. Đặt ở `WHERE` thì danh sách đã xong hết việc biến mất.
7. Các `tasks` của danh sách đó bị xóa, do `ON DELETE CASCADE`.
8. Đổi số `id` để đọc việc của người khác. Nối `lists` và thêm điều kiện
   `lists.user_id = <người đang đăng nhập>`.
9. `assignee_id INTEGER REFERENCES users (id) ON DELETE SET NULL` trong `tasks`, cho phép
   `NULL`.

</details>
