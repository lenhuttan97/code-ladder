# Quiz: Mini-project làm việc nhóm

1. Hai quy tắc của GitHub flow là gì?
2. Vì sao người gộp sau là người xử lý xung đột?
3. Xử lý xung đột trên nhánh, không phải trên `main`. Lợi ích?
4. Viết ba lệnh đầu tiên khi bắt đầu một việc mới.
5. `git config user.name` có và không có `--global` khác nhau thế nào?
6. `git log --first-parent main` cho thấy gì?
7. Sau khi xử lý xung đột, kiểm tra thế nào để chắc không làm mất việc của người khác?
8. **Tình huống.** PR của bạn báo xung đột trên GitHub. Liệt kê các bước ở máy bạn.
9. **Tình huống.** Đồng nghiệp đẩy `.env` lên nhánh, PR chưa gộp. Bạn khuyên làm gì, theo thứ tự nào?
10. Khi nào nên tách một việc thành hai PR?

<details>
<summary>Đáp án gợi ý</summary>

1. `main` luôn chạy được; mọi thay đổi vào `main` qua nhánh ngắn và PR.
2. Họ có cả hai phần thay đổi trong tay lúc cần ghép.
3. `main` không lúc nào dở dang, và kết quả ghép được review, chạy test trước khi vào `main`.
4. `git switch main`, `git pull`, `git switch -c tên-việc`.
5. Không `--global`: chỉ cho repo đó. Có: cho mọi repo của bạn.
6. Mỗi PR đã gộp một dòng, không lẫn commit nhỏ bên trong.
7. `git diff origin/main` chỉ có thay đổi của mình; chạy test.
8. `git fetch`; ở nhánh của mình `git merge origin/main`; sửa file; `git diff --check`; chạy thử; `add`, `commit`, `push`.
9. Hủy khóa ngay (nhánh đã lên máy chủ là đã lộ); bỏ file khỏi Git và thêm `.gitignore`; rồi mới tính chuyện xóa khỏi lịch sử.
10. Khi mô tả cần chữ "và", hoặc khi phần chuẩn bị gộp trước được mà không ảnh hưởng gì.

</details>
