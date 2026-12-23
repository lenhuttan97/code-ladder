title: Stash: cất tạm việc đang làm dở

# Mục tiêu

Sau bài này, người học làm được:

1. Cất thay đổi chưa commit, làm việc khác, rồi lấy lại.
2. Phân biệt `pop` với `apply`, và đặt tên để không lẫn các lần cất.
3. Cất cả file mới bằng `-u`.
4. Xử lý khi lấy lại bị xung đột, và cứu một stash lỡ xóa.

# Giải thích

Bài 008 dạy chuyển nhánh. Đang viết dở một trang thì có lỗi gấp cần sửa. Bạn chưa muốn commit vì code chưa chạy được, nhưng phải có thư mục sạch để chuyển sang việc khác.

**Stash** là cái ngăn kéo bên cạnh bàn. Bạn gom giấy tờ trên bàn vào ngăn, bàn sạch, làm việc gấp, rồi mở ngăn lấy ra làm tiếp.

- `git stash push -m "ghi chú"`: cất thay đổi, đưa thư mục về như commit cuối.
- `git stash list`: xem trong ngăn có gì. Lần cất mới nhất là `stash@{0}`.
- `git stash pop`: lấy ra **và xóa** khỏi ngăn.
- `git stash apply`: lấy ra nhưng **giữ lại** bản trong ngăn.

Stash nằm trên máy bạn, không được `push` lên remote. Nó dành cho vài phút tới vài giờ. Việc kéo dài nhiều ngày thì commit vào một nhánh riêng.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, tự tạo repo trong thư mục tạm. Chạy bằng `bash demo.sh`; dòng bắt đầu bằng `$` là lệnh.

## Ví dụ mẫu (I Do): sửa lỗi gấp giữa chừng

`demo.sh`:

@@out demo.sh

- Sau `stash push`, `git status` không in gì: thư mục sạch, dòng `sữa` biến mất khỏi file.
- Ghi chú `-m` xuất hiện trong danh sách. Không có nó, bạn chỉ thấy `WIP on main`, và tuần sau không nhớ là gì.
- Giữa hai lần gọi stash có một commit mới. `pop` vẫn chạy được, vì nó áp **thay đổi** chứ không chép đè cả file.

## File mới cần `-u`

`untracked.sh` tạo một file chưa từng `add`:

@@out untracked.sh

Lần đầu Git nói không có gì để cất: file chưa được theo dõi thì bị **bỏ lại**. Thêm `-u` (untracked) thì nó mới được cất cùng.

## Khi lấy lại bị xung đột

`conflict.sh`: trong lúc cất, cùng dòng đó đã đổi trên nhánh.

@@out conflict.sh

Dấu xung đột đọc như bài 010: phần trên là bản trong nhánh, phần dưới là bản từ stash. Để ý dòng `The stash entry is kept`: có xung đột thì `pop` **không** xóa bản trong ngăn. Sửa xong, bạn tự `drop`.

## Cùng làm (We Do): sửa tiêu đề trên nhánh khác

Đang viết dở trên `main`, cần sửa tiêu đề ở nhánh `fix-title` rồi quay lại. Điền lệnh:

```bash
git stash ____ -m "trang mới"
git switch -c fix-title
# edit, add, commit
git switch ____
git stash ____
```

Gợi ý: quay về đúng nhánh trước khi lấy ra. Bạn còn cần giữ bản trong ngăn không?

Đáp án (`we_do.sh`):

@@out we_do.sh

## Tự làm (You Do)

Làm trong một repo thử, rồi so với `code/`.

1. Hai file đang sửa, chỉ muốn cất `a.txt`. Gợi ý: đọc phần `[--] <pathspec>` của `git stash push`.
2. Thay đổi trong stash nên thành một nhánh riêng. Lệnh nào vừa tạo nhánh vừa lấy stash ra?
3. Lỡ `git stash drop` nhầm. Làm lại được không? (`drop_rescue.sh`)

Bài 1 và 2 (`you_do.sh`):

@@out you_do.sh

Bài 3:

@@out drop_rescue.sh

Mỗi stash thật ra là một commit. `drop` chỉ xóa tên của nó, còn nội dung vẫn nằm trong repo một thời gian. `git fsck` tìm ra các commit không còn tên. Khi vừa `drop`, Git cũng in luôn id: hãy chép lại nó.

# Lỗi hay gặp

1. **Tưởng stash cất luôn file mới.** `No local changes to save` khi chỉ có file mới. Dùng `-u`.
2. **Lấy ra ở nhầm nhánh.** Stash không nhớ phải về nhánh nào; nó áp vào nơi bạn đang đứng. Xem `git branch --show-current` trước khi `pop`.
3. **Dùng `git stash clear` để dọn cho gọn.** Nó xóa **tất cả**, không hỏi. Xóa từng cái bằng `git stash drop stash@{n}` sau khi xem `git stash show -p stash@{n}`.
4. **Để stash chất đống.** Mười mục không tên thì không ai dám xóa. Việc dài thì commit lên nhánh.

# Tóm tắt

- `stash push -m` cất, `stash pop` lấy ra và xóa, `stash apply` lấy ra và giữ lại.
- File mới cần `-u`.
- Xung đột khi `pop` thì stash vẫn còn; sửa xong tự `drop`.
- Stash chỉ ở máy bạn, dành cho việc ngắn.

Bài tiếp theo: `016-rebase`, đặt lại các commit của bạn lên trên bản mới nhất.
=====QUIZ
# Quiz: Stash

Trả lời mà không mở lại bài.

1. Mô tả tình huống cần stash. Vì sao không commit luôn?
2. `pop` và `apply` khác nhau ở đâu?
3. Bạn vừa tạo `new.txt` (chưa `add`) rồi chạy `git stash`. File đó ở đâu?
4. `git stash pop` báo `CONFLICT`. Stash còn trong danh sách không? Các bước tiếp theo là gì?
5. Xem nội dung của `stash@{1}` mà không lấy ra bằng lệnh nào?
6. Đồng nghiệp có thấy stash của bạn sau khi bạn `push` không?
7. Điền chỗ trống: chỉ cất một file: `git stash push ____ config.js`.
8. Vì sao `git stash clear` nguy hiểm hơn `git stash drop`?

<details><summary>Đáp án gợi ý</summary>

1. Đang làm dở mà phải chuyển việc gấp. Code chưa chạy được nên chưa đáng thành commit.
2. `pop` xóa khỏi danh sách sau khi lấy ra thành công; `apply` giữ lại.
3. Vẫn ở thư mục làm việc: file chưa theo dõi không được cất nếu thiếu `-u`.
4. Còn. Sửa file, `git add`, rồi `git stash drop`.
5. `git stash show -p stash@{1}`.
6. Không, stash chỉ ở máy bạn.
7. `--`.
8. `clear` xóa mọi mục, không hỏi lại.

</details>
