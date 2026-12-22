# Quiz: fetch và pull

1. `main` và `origin/main` khác nhau thế nào? Cả hai nằm ở đâu?
2. Vì sao nói `git fetch` luôn an toàn?
3. `git pull` gồm hai bước nào?
4. `## main...origin/main [ahead 2, behind 1]` nghĩa là gì?
5. Vì sao máy chủ từ chối push của bạn khi người khác đã đẩy trước?
6. `--rebase` và `--no-rebase` cho lịch sử khác nhau thế nào?
7. Viết lệnh xem các commit trên máy chủ mà bạn chưa có, không thay đổi file nào.
8. **Tìm lỗi.** Đồng nghiệp nói đã đẩy nhánh `x`, bạn gõ `git switch x` và Git báo không có. Thiếu bước nào?
9. **Tìm lỗi.** Sau khi bạn `push --force`, commit của Minh biến mất khỏi GitHub. Giải thích và cách cứu.
10. Buổi sáng mở máy, bạn nên gõ gì trước khi bắt đầu làm?

<details>
<summary>Đáp án gợi ý</summary>

1. `main` là nhánh của bạn; `origin/main` là bản ghi nhớ về máy chủ. Cả hai ở máy bạn.
2. Chỉ tải commit và cập nhật `origin/...`, không đụng tới file hay nhánh của bạn.
3. `fetch`, rồi ghép (merge hoặc rebase).
4. Bạn có 2 commit chưa đẩy, máy chủ có 1 commit bạn chưa ghép.
5. Nhận thì sẽ bỏ mất commit của người kia; push phải là fast-forward.
6. `--rebase`: thẳng một hàng, commit của bạn nằm sau. `--no-rebase`: có merge commit.
7. `git fetch` rồi `git log main..origin/main`.
8. `git fetch`.
9. Bản của bạn ghi đè lịch sử trên máy chủ. Minh vẫn còn commit ở máy: ghép với bản mới rồi đẩy lại.
10. `git switch main` và `git pull`, hoặc `git fetch` rồi `git status`.

</details>
