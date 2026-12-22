# Quiz: .gitignore và bí mật

1. Hai nhóm file nào không nên đưa lên Git? Cho ví dụ mỗi nhóm.
2. `build/` và `*.log` khớp với những gì?
3. File đã commit, giờ thêm vào `.gitignore`. Git có ngừng theo dõi không?
4. `git rm --cached a.txt` khác `git rm a.txt` thế nào?
5. Bạn vừa đẩy khóa API lên GitHub công khai. Việc **đầu tiên** cần làm là gì? Vì sao không phải xóa file?
6. **Đoán kết quả.** `.gitignore` có `*.txt` rồi `!readme.txt`. Trong `a.txt`, `readme.txt`, `docs/b.txt`, file nào hiện trong `git status`?
7. **Tìm lỗi.** `.gitignore` có `data/` và `!data/sample.csv`, nhưng `sample.csv` vẫn bị bỏ qua. Sửa.
8. Một file không hiện trong `git status` và bạn không biết vì sao. Lệnh nào giúp?
9. `.env.example` để làm gì? Nó chứa gì và không chứa gì?
10. Vì sao `node_modules/` không đưa lên Git mà người khác vẫn chạy được dự án?

<details>
<summary>Đáp án gợi ý</summary>

1. File sinh ra (`node_modules/`, `build/`) và bí mật (`.env`).
2. Thư mục tên `build` cùng nội dung; mọi file đuôi `.log` ở mọi cấp.
3. Không. Đáp án sai thường gặp: có.
4. `--cached` chỉ bỏ khỏi Git, file còn trên máy.
5. Hủy khóa ở nơi cấp. Xóa file không xóa lịch sử, và khóa có thể đã bị đọc.
6. Chỉ `readme.txt`.
7. Đổi `data/` thành `data/*`.
8. `git check-ignore -v <file>`.
9. Cho biết cần những biến nào; có tên biến, không có giá trị thật.
10. File khai báo (như `package.json` và lockfile) có trong repo; người khác cài lại từ đó.

</details>
