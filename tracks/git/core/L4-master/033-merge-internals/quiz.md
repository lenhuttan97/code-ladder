# Quiz: Bên trong merge

Trả lời mà không mở lại bài.

1. Vì sao chỉ có hai phiên bản thì không merge tự động được?
2. Phát biểu quy tắc merge ba chiều bằng ba gạch đầu dòng.
3. Gốc `x`, main `y`, feature `y`. Kết quả? Có xung đột không?
4. Main xóa file, feature sửa file đó. Git làm gì?
5. Trong lúc xung đột, `git show :2:menu.txt` cho gì? Còn `:1:`?
6. Merge không xung đột nhưng chương trình hỏng. Kể một tình huống và cách phát hiện.
7. Bạn revert một commit merge, sửa lỗi trên nhánh rồi merge lại. Vì sao phần lớn thay đổi của nhánh không quay lại?
8. `-X ours` khác `-s ours` thế nào?
9. Pull request hiển thị `main...feature`. Ba dấu chấm so với phiên bản nào của main?

<details><summary>Đáp án gợi ý</summary>

1. Thấy hai bên khác nhau nhưng không biết bên nào đã đổi. Cần gốc chung.
2. Một bên đổi: lấy bên đó. Hai bên đổi giống nhau: lấy thay đổi đó. Hai bên đổi khác nhau: xung đột.
3. `y`, không xung đột.
4. Báo xung đột (modify/delete) và để bạn chọn.
5. `:2:` là bản của nhánh hiện tại, `:1:` là bản ở merge base.
6. Một bên đổi tên hàm, bên kia thêm chỗ gọi tên cũ. Chạy test trên kết quả merge.
7. Lịch sử vẫn ghi nhánh đã merge, nên merge base là đầu cũ của nhánh; chỉ commit mới được ghép. Phải revert commit revert.
8. `-X ours` chỉ chọn bên mình ở chỗ xung đột. `-s ours` bỏ toàn bộ thay đổi của bên kia.
9. Với merge base của hai nhánh, không phải đầu mới nhất của main.

</details>
