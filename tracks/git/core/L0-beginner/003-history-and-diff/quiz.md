# Quiz: Xem lịch sử và khác biệt

1. `git log` in commit theo thứ tự nào? Làm sao thoát khi nó mở trình xem?
2. Trong diff, một dòng bị sửa hiện ra thế nào?
3. `git diff` và `git diff --staged` khác nhau ở chỗ so cái gì với cái gì?
4. Bạn muốn biết commit `f9429c2` đã đổi gì. Gõ lệnh nào?
5. Repo có năm commit. `HEAD~3` là commit thứ mấy tính từ commit đầu tiên?
6. **Đoán kết quả.** `gia.txt` đã commit với nội dung `10`. Bạn sửa thành `12`, `git add gia.txt`, rồi sửa tiếp thành `15`. `git diff` hiện dòng `-` và `+` nào? `git diff --staged` thì sao?
7. **Tìm lỗi.** Bạn tạo `ghi-chu.txt`, gõ `git diff`, không thấy gì, và kết luận "Git bị hỏng". Giải thích.
8. **Tìm lỗi.** Bạn muốn xem từ hôm qua đến nay thêm gì, gõ `git diff HEAD HEAD~1`, và thấy mọi thứ vừa thêm lại mang dấu `-`. Vì sao?
9. Làm sao chỉ liệt kê các commit đụng tới `menu.txt`?
10. Ngay trước khi commit, vì sao nên gõ `git diff --staged` thay vì `git diff`?

<details>
<summary>Đáp án gợi ý</summary>

1. Mới nhất trước. Bấm `q`.
2. Một dòng `-` (bản cũ) và một dòng `+` (bản mới).
3. `git diff`: staging với thư mục làm việc. `--staged`: commit cuối với staging.
4. `git show f9429c2`.
5. Thứ hai: `HEAD` là thứ năm, lùi ba bước là thứ hai.
6. `git diff`: `-12`, `+15`. `git diff --staged`: `-10`, `+12`. Sai thường gặp: `git diff` là `-10`, `+15`; nó so với staging, không so với commit.
7. File mới chưa được theo dõi nên không có gì để so. `git status` mới hiện nó.
8. Bản cũ phải đứng trước: `git diff HEAD~1 HEAD`.
9. `git log --oneline -- menu.txt`.
10. Nó hiện đúng những gì sẽ vào commit. `git diff` chỉ hiện phần bị bỏ lại.

</details>
