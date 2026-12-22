# Quiz: Git hook

Trả lời mà không mở lại bài.

1. Git làm gì khi `pre-commit` thoát với mã 1?
2. Vì sao hook trong `.git/hooks` không tới được đồng nghiệp? Cách chia sẻ?
3. Vì sao Git không tự bật hook sau khi clone?
4. Bạn stage `a.py` rồi sửa tiếp. Lệnh nào đọc đúng bản sắp được commit?
5. `pre-commit` chạy `python3 -m py_compile *.py`. Kể hai điểm sai.
6. Đồng nghiệp nói: "Đã có hook quét bí mật nên không cần quét ở máy chủ". Trả lời thế nào?
7. Hook mới viết không chạy, chỉ có một dòng nhắc. Kiểm tra gì trước?
8. Việc nào để ở `pre-commit`, việc nào để ở CI: kiểm tra cú pháp, test tích hợp 5 phút, tìm khóa API?

<details><summary>Đáp án gợi ý</summary>

1. Không tạo commit.
2. `.git` không được commit. Đặt hook vào thư mục thường và dùng `core.hooksPath`.
3. Clone repo lạ sẽ chạy code của người lạ.
4. `git show ":a.py"`.
5. Đọc file trong thư mục thay vì vùng stage; kiểm tra cả file không liên quan.
6. `--no-verify` bỏ qua được, và người mới có thể chưa bật. Hook chỉ giúp phát hiện sớm.
7. Quyền thực thi, rồi `core.hooksPath`.
8. Cú pháp và tìm khóa ở `pre-commit` (và lặp lại ở CI); test 5 phút ở CI.

</details>
