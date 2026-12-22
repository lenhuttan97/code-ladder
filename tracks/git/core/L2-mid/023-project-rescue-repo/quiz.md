# Quiz: Cứu repo

Trả lời mà không mở lại bài.

1. Bốn bước của quy trình cứu hộ là gì? Vì sao không sửa ngay?
2. `git branch backup` tốn bao nhiêu dung lượng, và cứu được bạn thế nào?
3. Hai commit chưa push nằm nhầm trên `main`. Vì sao ở đây được dùng `reset`?
4. Commit gây lỗi đã có người dùng. Vì sao không `rebase -i` để bỏ nó?
5. Viết điều kiện kiểm tra cho `bisect run` khi lỗi là "tổng của 100 và 3 phải là 300".
6. Tìm lại nhánh đã xóa ba ngày trước, không nhớ id. Các bước?
7. Đồng nghiệp đề nghị clone lại từ GitHub cho sạch. Trong bốn vấn đề, cái nào sẽ mất vĩnh viễn nếu xóa thư mục cũ?
8. Vì sao viết `verify.sh` thay vì chỉ nhìn `git log`?

<details><summary>Đáp án gợi ý</summary>

1. Nhìn, tạo đường lùi, sửa từng việc, kiểm tra. Lệnh vội có thể làm mất thêm và làm rối reflog.
2. Gần như không: chỉ là một cái tên. `git reset --hard backup` đưa về ban đầu.
3. Chưa ai khác có hai commit đó.
4. Mọi commit phía sau đổi id, và mọi người phải xử lý lịch sử mới. `revert` chỉ thêm một commit.
5. `[[ "$(bash total.sh 100 3)" == 300 ]]`.
6. `git reflog`, tìm dòng `commit:` hoặc `checkout: moving from <nhánh>`, rồi `git branch <tên> <id>`.
7. Nhánh `coupon`, stash và hai commit `loyalty`: tất cả chỉ có trên máy này.
8. Kiểm tra được đủ mọi điều kiện, lặp lại được, và không bỏ sót.

</details>
