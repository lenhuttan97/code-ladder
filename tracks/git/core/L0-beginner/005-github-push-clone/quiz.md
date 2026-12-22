# Quiz: Đưa code lên GitHub

1. Remote là gì? `origin` có phải từ khóa đặc biệt của Git không?
2. Khóa nào đưa cho GitHub, khóa nào giữ lại? Nhận ra chúng qua tên file thế nào?
3. Vì sao khi tạo repo trên GitHub để nhận code có sẵn, ta không thêm README?
4. `-u` trong `git push -u origin main` giúp gì cho các lần sau?
5. **Đoán kết quả.** Bạn tạo ba commit sau lần push cuối. `git status` nói gì về `origin/main`?
6. `git clone` tải về những gì? Có phải chạy `git init` hay `git remote add` nữa không?
7. **Tìm lỗi.** Bạn commit xong, mở GitHub không thấy gì mới. Thiếu bước nào?
8. **Tìm lỗi.** `git push -u origin main` báo `src refspec main does not match any`. Nêu hai nguyên nhân.
9. **Tìm lỗi.** `ssh -T git@github.com` báo `Permission denied (publickey)`. Bạn kiểm tra những gì?
10. Bạn gõ sai địa chỉ khi `git remote add origin …`. Sửa bằng lệnh nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Một repo ở nơi khác mà repo của bạn biết địa chỉ. `origin` chỉ là tên theo thói quen, đặt tên khác vẫn được.
2. Đưa khóa công khai, file có đuôi `.pub`. Khóa riêng cùng tên, không có đuôi, giữ trên máy.
3. README tạo ra một commit trên GitHub mà máy bạn không có, nên lần push đầu bị từ chối.
4. Git nhớ `main` đi với `origin/main`, nên chỉ cần gõ `git push`, và `git status` so được hai bên.
5. `Your branch is ahead of 'origin/main' by 3 commits.`
6. Mọi file và toàn bộ lịch sử. Không: clone đã tạo repo và đặt sẵn `origin`.
7. `git push`. Sai thường gặp: nghĩ `git commit` tự gửi lên GitHub.
8. Chưa có commit nào, hoặc nhánh tên khác, ví dụ `master`.
9. Đã thêm khóa vào GitHub chưa, có đúng nội dung file `.pub` không, địa chỉ có đúng `git@github.com` không.
10. `git remote set-url origin <địa chỉ đúng>`.

</details>
