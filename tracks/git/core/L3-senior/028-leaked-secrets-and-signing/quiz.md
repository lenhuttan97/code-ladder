# Quiz: Lộ bí mật và ký commit

Trả lời mà không mở lại bài.

1. Khóa API vừa bị push lên repo công khai. Việc đầu tiên là gì? Vì sao không phải là xóa commit?
2. `git rm .env && git commit` rồi push. Bí mật còn ở đâu? Viết lệnh tìm nó.
3. Sau `git filter-repo` và force push, kể ba nơi bí mật vẫn có thể còn.
4. Khi nào thật sự cần viết lại lịch sử?
5. Vì sao đồng nghiệp phải clone lại sau khi lịch sử bị viết lại?
6. Bạn commit bí mật nhưng chưa push, rồi `git reset --hard HEAD~1`. Đã an toàn chưa?
7. Commit ghi tác giả là giám đốc. Có tin được không? Kiểm tra bằng gì?
8. Commit có chữ ký hợp lệ thì có chắc code an toàn không?

<details><summary>Đáp án gợi ý</summary>

1. Thu hồi khóa. Coi như đã bị đọc; xóa commit không vô hiệu hóa bản sao.
2. Trong commit cũ. `git log --all -p -S'<chuỗi>'`.
3. Bản clone của đồng nghiệp, fork, pull request cũ và bộ nhớ đệm của GitHub, log của CI.
4. Khi thứ bị lộ không thu hồi được, như dữ liệu cá nhân.
5. Các commit có mã mới; gộp nhánh cũ sẽ mang lịch sử cũ trở lại.
6. Chưa. `reflog` còn giữ. Cần hết hạn reflog và `gc`, hoặc thu hồi cho chắc.
7. Không, tên là tự khai. `git verify-commit` hoặc `%G?`.
8. Không. Chữ ký chỉ cho biết ai ký.

</details>
