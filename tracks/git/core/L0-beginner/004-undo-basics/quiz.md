# Quiz: Hoàn tác an toàn

1. Trong ba lệnh của bài, lệnh nào có thể làm mất nội dung không lấy lại được? Vì sao Git không giữ được phần đó?
2. `git restore --staged a.txt` làm gì với file `a.txt` trên máy?
3. Trước khi gõ `git restore a.txt`, nên gõ lệnh nào? Để làm gì?
4. `git commit --amend` lấy nội dung từ đâu để tạo commit mới?
5. Vì sao mã commit đổi sau `--amend`? Điều đó gây rắc rối khi nào?
6. **Đoán kết quả.** `so.txt` đã commit là `1`. Bạn sửa thành `2`, `git add so.txt`, sửa thành `3`, rồi `git restore so.txt`. File là số mấy?
7. **Chọn lệnh.** (a) Đã push hôm qua, ghi chú sai chính tả. (b) Lỡ `add` file mật khẩu, chưa commit. (c) Thử nghiệm hỏng trong `app.py`, chưa `add`.
8. **Tìm lỗi.** Bạn muốn rút `menu.txt` khỏi staging, gõ `git restore menu.txt`. Hậu quả là gì?
9. Bạn commit xong mới nhớ còn thiếu `anh.png`. Chưa push. Viết hai lệnh.
10. Bạn thấy `git checkout -- a.txt` trong một bài viết cũ. Lệnh mới tương đương là gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `git restore <file>`. Phần sửa đó chưa từng được `add` hay commit nên Git không có bản nào của nó.
2. Không làm gì. Nó chỉ đổi staging.
3. `git diff a.txt`, để biết sắp bỏ những dòng nào.
4. Commit cuối, cộng với những gì đang ở staging.
5. Mã tính từ nội dung, ghi chú và thời gian, nên commit mới có mã mới. Rắc rối khi commit cũ đã push hoặc người khác đã tải về.
6. `2`. `restore` lấy từ staging. Sai thường gặp: `1`.
7. (a) Không `--amend`; để nguyên. (b) `git restore --staged <file>`. (c) Xem `git diff app.py`, rồi `git restore app.py`.
8. Phần sửa chưa `add` của `menu.txt` mất, còn staging không đổi. Đúng ra phải có `--staged`.
9. `git add anh.png`, `git commit --amend --no-edit`.
10. `git restore a.txt`.

</details>
