# Quiz: Cài Git và commit đầu tiên

1. Kể ba vùng mà một file đi qua, và lệnh nào chuyển nó từ vùng này sang vùng kia.
2. Vì sao Git cần tên và email trước khi commit?
3. Có staging để làm gì, sao không commit thẳng mọi file đã sửa?
4. `git status --short` in ` M a.txt`, `M  b.txt`, `?? c.txt`. Mỗi file đang ở trạng thái nào?
5. **Đoán kết quả.** Bạn viết `so.txt` là `1`, `git add so.txt`, sửa thành `2`, rồi `git commit -m "Add number"`. Trong commit, `so.txt` là số mấy? `git status --short` in gì?
6. **Tìm lỗi.** Bạn tạo `a.txt` rồi gõ ngay `git commit -m "Add a"`. Git nói `nothing added to commit but untracked files present`. Thiếu gì?
7. `git status` báo `fatal: not a git repository`. Nên làm gì trước? Vì sao không nên gõ `git init` ngay?
8. `working tree clean` nghĩa là gì?
9. Vì sao mã commit trên máy bạn khác mã trong bài dù nội dung file giống hệt?
10. Bạn sửa `menu.txt` và `gia.txt` cho hai việc khác nhau. Viết các lệnh để có hai commit.

<details>
<summary>Đáp án gợi ý</summary>

1. Thư mục làm việc, `git add` đưa sang staging, `git commit` đưa vào lịch sử.
2. Mỗi commit ghi lại người tạo.
3. Để chọn đúng phần thuộc một việc. Sửa nhiều file vẫn chia được thành nhiều commit.
4. `a.txt`: đã sửa, chưa `add`. `b.txt`: phần sửa đã ở staging. `c.txt`: chưa được theo dõi.
5. Số `1`; ` M so.txt`. Sai thường gặp: số `2`. `add` chụp nội dung lúc gõ lệnh.
6. Thiếu `git add a.txt`.
7. Kiểm tra đang đứng ở thư mục nào (`pwd`) rồi `cd` vào dự án. `git init` ở chỗ sai tạo ra một repo mới trống, không phải repo bạn cần.
8. Không có thay đổi nào chưa commit, và không có file lạ chưa theo dõi.
9. Mã tính từ cả tên người, thời gian, ghi chú và commit trước, không chỉ từ nội dung file.
10. `git add menu.txt`, `git commit -m "…"`, `git add gia.txt`, `git commit -m "…"`.

</details>
