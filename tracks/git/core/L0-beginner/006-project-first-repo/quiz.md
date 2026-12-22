# Quiz: Mini-project repo đầu tiên

1. README của một bài tập nhỏ cần trả lời ba câu nào?
2. `git commit -am "…"` làm thay lệnh nào, và bỏ qua những file nào?
3. Làm sao biết một bước đã đủ nhỏ để thành một commit?
4. Viết lại từ trí nhớ dãy lệnh đưa một repo có sẵn commit lên một repo GitHub trống.
5. **Đoán kết quả.** Repo có `a.txt` đã theo dõi và vừa sửa, `b.txt` vừa tạo. Sau `git commit -am "Update"`, `git status --short` in gì?
6. **Tìm lỗi.** Lịch sử có năm commit: `update`, `update 2`, `fix`, `fix again`, `done`. `check_repo.sh` báo đạt hết. Repo này còn thiếu gì?
7. **Tìm lỗi.** Một bạn đã viết xong chương trình, tạo bốn commit đổi dấu cách cho đủ năm. Sai ở đâu?
8. Hai commit cuối đều sai ghi chú và chưa push. Với những gì đã học, bạn sửa được commit nào?
9. Người khác clone repo của bạn nhưng chạy báo thiếu file. `git status` trên máy bạn có `?? data.csv`. Chuyện gì đã xảy ra?

<details>
<summary>Đáp án gợi ý</summary>

1. Đây là gì; chạy thế nào; ví dụ gõ gì ra gì.
2. Thay `git add` cho file đang được theo dõi. Bỏ qua file mới tạo.
3. Làm xong một việc, chương trình vẫn chạy, và ghi chú viết được bằng một câu không cần chữ "và".
4. `git remote add origin <địa chỉ>`, `git push -u origin main`.
5. `?? b.txt`. Sai thường gặp: không in gì.
6. Ghi chú không nói đã đổi gì. Chương trình kiểm tra chỉ đếm được số commit và xem có trùng không.
7. Commit phải ghi lại một việc có nghĩa. Nên chia chương trình thành từng phần và đưa vào lần lượt.
8. Chỉ commit cuối, bằng `git commit --amend -m "…"`.
9. `data.csv` chưa được `add` nên không có trong repo. Sửa: `git add data.csv`, commit, push.

</details>
