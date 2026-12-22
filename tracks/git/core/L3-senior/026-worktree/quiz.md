# Quiz: Worktree

Trả lời mà không mở lại bài.

1. Khi nào worktree hợp hơn `stash`?
2. Hai worktree cùng repo: cái nào chung, cái nào riêng trong số commit, vùng stage, stash, file `.env`?
3. Vì sao Git không cho mở `main` ở hai worktree?
4. Worktree khác clone lần hai ở điểm nào?
5. Tạo worktree xong, ứng dụng báo thiếu cấu hình và thiếu thư viện. Vì sao?
6. Bạn `rm -rf` thư mục worktree. Lệnh `git branch -d` báo lỗi gì, sửa bằng lệnh nào?
7. Hai agent làm ở hai worktree. Loại xung đột nào được tránh, loại nào vẫn còn?
8. Vì sao `git stash pop` nguy hiểm khi có nhiều worktree?

<details><summary>Đáp án gợi ý</summary>

1. Việc xen ngang kéo dài, cần chạy hai bản cùng lúc, hoặc build lại tốn thời gian.
2. Chung: commit, stash. Riêng: vùng stage, `.env`.
3. Commit ở một nơi làm nhánh tiến lên, thư mục kia trông như bị sửa ngược.
4. Không chép lịch sử; commit và nhánh thấy ngay ở mọi worktree.
5. File bị ignore không có trong worktree mới.
6. Nhánh vẫn "đang được dùng". `git worktree prune`.
7. Tránh được đổi nhánh, vùng stage và file đè nhau. Vẫn có thể xung đột khi gộp, và khi dùng chung cổng hoặc database.
8. Stash dùng chung nên có thể lấy nhầm việc của nơi khác.

</details>
