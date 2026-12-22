# Quiz: Git thu nhỏ và dạy lại

Trả lời mà không mở lại bài.

1. Kể theo thứ tự những gì `commit` của bản thu nhỏ ghi xuống đĩa.
2. Vì sao phải ghi tree của thư mục con trước tree cha?
3. Vì sao ref được ghi cuối cùng?
4. Chương trình của bạn ghi và đọc lại commit không lỗi. Vì sao vẫn chưa đủ để nói nó đúng?
5. Bản thu nhỏ bỏ qua index. Người dùng mất khả năng gì?
6. Giải thích trong hai câu vì sao push bị từ chối sau khi rebase nhánh đã push.
7. `patch-id` của commit trước và sau rebase giống nhau, mã commit thì khác. Mỗi con số nói lên điều gì?
8. Sửa lời khuyên "đừng bao giờ rebase" cho đúng.

<details><summary>Đáp án gợi ý</summary>

1. Blob của các file, tree từ dưới lên, commit trỏ tới tree gốc và cha, cuối cùng là ref của nhánh.
2. Tree cha chứa mã của tree con, mà mã chỉ có khi nội dung con đã xong.
3. Nếu hỏng giữa chừng, lịch sử cũ vẫn nguyên; chỉ thừa vài đối tượng không ai trỏ tới.
4. Cùng một hiểu lầm có thể nằm trong cả hàm ghi lẫn hàm đọc. Phải cho Git thật đọc, ví dụ `git fsck`.
5. Chọn chỉ một phần thay đổi để commit.
6. Rebase tạo commit mới vì cha đổi. Nhánh của bạn không còn chứa commit mà remote đang giữ, nên push thường sẽ làm mất nó.
7. `patch-id` tính từ nội dung thay đổi: cùng thay đổi. Mã commit gồm cả cha và thời gian: hai commit khác nhau.
8. Rebase thoải mái trên nhánh riêng; đừng rebase commit mà người khác đang dựa vào.

</details>
