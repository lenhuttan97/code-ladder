# Quiz: Commit và thông điệp

1. Dấu hiệu nào cho thấy một commit nên tách đôi?
2. Nêu ba lợi ích của commit nhỏ.
3. Chọn loại: (a) thêm nút tìm kiếm; (b) đổi tên biến cho dễ đọc; (c) nâng phiên bản thư viện; (d) tổng tiền bị sai khi có mã giảm giá.
4. Dấu `!` trong `feat!: ...` báo điều gì?
5. Phần thân nên viết gì mà diff không cho thấy?
6. `git diff` và `git diff --staged` khác nhau thế nào?
7. Trong một file có hai thay đổi không liên quan. Commit riêng bằng cách nào?
8. **Tìm lỗi.** Chỉ ra ba vấn đề của: `Fixed the login bug and updated README and changed colors.`
9. Vì sao không `--amend` commit đã push?
10. Viết tiêu đề và thân cho: giới hạn tên người dùng còn 50 ký tự vì cột trong cơ sở dữ liệu chỉ chứa được chừng đó.

<details>
<summary>Đáp án gợi ý</summary>

1. Phải dùng chữ "và" để mô tả.
2. Hoàn tác gọn, review nhanh, dễ tìm commit gây lỗi.
3. (a) `feat`; (b) `refactor`; (c) `chore`; (d) `fix`.
4. Thay đổi làm hỏng cách dùng cũ.
5. Lý do, bối cảnh, phương án đã bỏ.
6. Chưa `add` so với đã `add` (sắp commit).
7. `git add -p`, chọn `y`/`n` từng đoạn.
8. Ba việc trong một commit; không theo quy ước; thì quá khứ và có dấu chấm cuối.
9. Nó thay commit cũ bằng commit mới; người đã lấy bản cũ về sẽ bị lệch lịch sử.
10. `fix(user): limit name to 50 characters` / `The database column holds 50 characters, longer names failed to save.`

</details>
