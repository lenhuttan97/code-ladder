# Quiz: Rebase

Trả lời mà không mở lại bài.

1. Nhánh `feature` có commit C, D tách từ A; `main` có thêm B. Vẽ lịch sử sau `git merge main` và sau `git rebase main`.
2. Vì sao commit sau rebase có id khác dù nội dung như cũ?
3. Phát biểu quy tắc vàng, và nói điều gì xảy ra với đồng nghiệp nếu vi phạm.
4. Đang rebase thì gặp xung đột. Viết ba lệnh tiếp theo sau khi sửa file.
5. Trong xung đột khi rebase, phần `HEAD` là của ai?
6. `git pull --rebase` khác `git pull` thường ở đâu?
7. Bạn đang ở giữa một rebase rối rắm và muốn quay về ban đầu. Dùng lệnh gì?
8. Nhánh `release` có năm người cùng đẩy lên. Cập nhật nó theo `main` bằng cách nào?

<details><summary>Đáp án gợi ý</summary>

1. Merge: A–C–D và A–B gặp nhau ở commit M. Rebase: A–B–C'–D'.
2. Id tính cả commit cha, mà cha đã đổi.
3. Không rebase commit người khác đang dùng. Họ sẽ có cả bản cũ lẫn bản mới, commit bị trùng.
4. `git add <file>`, `git rebase --continue`; không có lệnh `git commit`. Muốn chắc thì xem `git status` trước.
5. Của nhánh bạn đang rebase **lên** (`main`).
6. Nó làm lại commit chưa push của bạn trên bản vừa tải, không tạo commit nối.
7. `git rebase --abort`.
8. Merge.

</details>
