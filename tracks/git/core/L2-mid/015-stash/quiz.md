# Quiz: Stash

Trả lời mà không mở lại bài.

1. Mô tả tình huống cần stash. Vì sao không commit luôn?
2. `pop` và `apply` khác nhau ở đâu?
3. Bạn vừa tạo `new.txt` (chưa `add`) rồi chạy `git stash`. File đó ở đâu?
4. `git stash pop` báo `CONFLICT`. Stash còn trong danh sách không? Các bước tiếp theo là gì?
5. Xem nội dung của `stash@{1}` mà không lấy ra bằng lệnh nào?
6. Đồng nghiệp có thấy stash của bạn sau khi bạn `push` không?
7. Điền chỗ trống: chỉ cất một file: `git stash push ____ config.js`.
8. Vì sao `git stash clear` nguy hiểm hơn `git stash drop`?

<details><summary>Đáp án gợi ý</summary>

1. Đang làm dở mà phải chuyển việc gấp. Code chưa chạy được nên chưa đáng thành commit.
2. `pop` xóa khỏi danh sách sau khi lấy ra thành công; `apply` giữ lại.
3. Vẫn ở thư mục làm việc: file chưa theo dõi không được cất nếu thiếu `-u`.
4. Còn. Sửa file, `git add`, rồi `git stash drop`.
5. `git stash show -p stash@{1}`.
6. Không, stash chỉ ở máy bạn.
7. `--`.
8. `clear` xóa mọi mục, không hỏi lại.

</details>
