title: Rebase: đặt lại commit của mình lên bản mới nhất

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ lịch sử trước và sau khi `merge`, và trước và sau khi `rebase`.
2. Rebase nhánh của mình lên `main`, xử lý xung đột, hoặc hủy giữa chừng.
3. Giải thích vì sao id của commit thay đổi sau rebase.
4. Áp dụng quy tắc: không rebase nhánh mà người khác đang dùng.

# Giải thích

Bài 009 gộp nhánh bằng merge. Khi nhánh của bạn sống vài ngày, `main` đã đi tiếp. Bạn cần đưa thay đổi mới của `main` vào nhánh mình. Có hai cách.

- **Merge** tạo thêm một commit nối hai dòng lịch sử. Không sửa gì của quá khứ.
- **Rebase** lấy từng commit của bạn và **làm lại** nó trên đầu `main`, như thể bạn vừa mới bắt đầu nhánh hôm nay.

## Vì sao id thay đổi

Id của commit tính từ nội dung, thông điệp, thời gian và **commit cha**. Rebase đổi cha, nên mỗi commit được làm lại là một commit **mới** với id mới. Bản cũ không bị sửa; nó chỉ không còn nhánh nào trỏ tới.

## Quy tắc vàng

Người khác đang giữ các commit cũ. Nếu bạn thay chúng bằng bản mới rồi đẩy lên, máy họ có cả hai bộ. Vì vậy: **chỉ rebase những commit chưa ai khác dùng**. Nhánh riêng của bạn thì được. `main` và nhánh làm chung thì không.

# Ví dụ

Tình huống chung: nhánh `feature` có hai commit, và `main` có thêm một commit trong lúc đó.

## Ví dụ mẫu (I Do)

### Cách merge

`merge_way.sh`:

@@out merge_way.sh

Lịch sử đúng sự thật nhưng có thêm một commit nối. Mười lần cập nhật là mười commit như vậy.

### Cách rebase

`demo.sh`:

@@out demo.sh

So hai hình:

- Trước: hai nhánh tách ra từ `Add menu`.
- Sau: `Add cart` và `Add checkout` đứng **trên** `Fix typo`, và id của cả hai đã đổi.
- Lịch sử là đường thẳng, nên gộp vào `main` chỉ là fast-forward.

### Xung đột khi rebase

`conflict.sh`: `main` đổi tên món, còn bạn đổi giá trên cùng dòng.

@@out conflict.sh

- Git làm lại từng commit, và dừng ở commit gặp xung đột.
- Sửa file, `git add`, rồi `git rebase --continue`. **Không** `git commit`.
- Phần `HEAD` ở đây là bản của `main`, phần dưới là commit của bạn. Ngược với cảm giác khi merge, vì lúc này bạn đang đứng trên `main` và đặt lại từng commit của mình.

## Cùng làm (We Do): push bị từ chối

Lan và Minh cùng làm trên `main`. Minh push trước. Lan có một commit chưa push và bị từ chối. Điền lệnh để lịch sử vẫn thẳng:

```bash
git push                # rejected
git pull ____
git push
```

Gợi ý: commit của Lan chưa ai khác có. Quy tắc vàng cho phép làm gì với nó?

Đáp án (`we_do.sh`):

@@out we_do.sh

Muốn mọi lần `pull` đều như vậy: `git config --global pull.rebase true`.

## Tự làm (You Do)

1. Bắt đầu một rebase có xung đột rồi đổi ý. Lệnh nào đưa mọi thứ về như trước?
2. Vẽ lịch sử của `main` và `feature` trong `demo.sh` ra giấy, trước và sau rebase, có ghi id.
3. Nhánh của bạn đã push và **chỉ mình bạn** dùng. Rebase xong thì `git push` có được không? Bài 017 trả lời.

Bài 1 (`you_do.sh`):

@@out you_do.sh

Dòng `## HEAD (no branch)` cho biết đang ở giữa một rebase.

## Chọn cách nào?

| Tình huống | Nên dùng |
|---|---|
| cập nhật nhánh riêng theo `main` | rebase |
| gộp nhánh đã xong vào `main` | merge, hoặc nút gộp trên pull request |
| nhánh nhiều người cùng làm | merge |

Nhóm đã có quy ước thì theo quy ước của nhóm.

# Lỗi hay gặp

## 1. Rebase nhánh mà người khác đang dùng

`shared_branch.sh`: Lan rebase nhánh chung rồi đẩy đè. Minh, đang có bản cũ, kéo về:

@@out shared_branch.sh

`Add cart` xuất hiện **hai lần**: bản cũ trong máy Minh và bản làm lại của Lan. Với hai mươi commit thì lịch sử thành một mớ rối, và xung đột cũ quay lại.

## 2. Chạy `git commit` khi đang rebase

Bạn tạo thêm một commit ngoài ý muốn, rồi `--continue` lại có thêm commit nữa. Sau khi sửa xung đột chỉ cần `git add` và `git rebase --continue`.

## 3. Hoảng khi thấy id đổi

Đó là hành vi đúng. Nội dung vẫn vậy, và bản cũ còn tìm lại được bằng `git reflog` (bài 019).

# Tóm tắt

- Merge nối hai dòng lịch sử; rebase làm lại commit của bạn trên đầu nhánh kia.
- Commit được làm lại có id mới.
- Xung đột: sửa, `add`, `rebase --continue`; đổi ý thì `rebase --abort`.
- Không rebase commit mà người khác đang dùng.

Bài tiếp theo: `017-interactive-rebase`, dọn các commit của mình trước khi gửi đi.
=====QUIZ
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
