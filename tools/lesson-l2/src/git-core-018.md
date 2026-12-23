title: Revert và cherry-pick: đảo một commit, chép một commit

# Mục tiêu

Sau bài này, người học làm được:

1. Đảo một commit đã push mà không viết lại lịch sử.
2. Mang đúng một commit sang nhánh khác.
3. Đảo một merge commit và biết điều gì xảy ra khi gộp lại nhánh đó.
4. Chọn giữa `revert`, `reset` và `cherry-pick` theo tình huống.

# Giải thích

Bài 017 sửa lịch sử **trước khi** gửi đi. Khi commit đã nằm trên `main` và mọi người đã có, bạn không được xóa nó nữa. Hai lệnh sau chỉ **thêm** commit, nên luôn an toàn với nhánh chung.

- `git revert <id>`: tạo commit mới làm **ngược lại** commit đó. Giống kế toán ghi một bút toán bù, không tẩy xóa sổ.
- `git cherry-pick <id>`: lấy **thay đổi** của một commit và làm lại trên nhánh đang đứng.

Cả hai làm việc với *thay đổi* của một commit (so với cha nó), không phải với toàn bộ nội dung file lúc đó. Vì vậy các commit đến sau vẫn còn.

# Ví dụ

## Ví dụ mẫu (I Do)

### Đảo một commit ở giữa

Commit "đồ uống miễn phí" đã lên `main`, và sau nó còn có commit khác (`demo.sh`):

@@out demo.sh

- Lịch sử dài thêm một commit, không commit nào biến mất.
- Giá trở lại 30000, còn `hours.txt` của commit đến sau vẫn nguyên.
- Đồng nghiệp chỉ cần `pull` như thường.

Khi làm thật, bỏ `--no-edit` và viết **lý do** đảo vào thông điệp.

### Mang bản sửa sang nhánh phát hành

`main` đang có thiết kế mới dang dở. Nhánh `release` chỉ cần bản sửa giá (`cherry_pick.sh`):

@@out cherry_pick.sh

- `release` có bản sửa nhưng không có `design.txt`.
- `-x` ghi lại id gốc trong thông điệp, để sau này biết nó đến từ đâu.
- Commit trên `release` là một commit **khác**, có id khác.

### Đảo một merge

`revert_merge.sh`:

@@out revert_merge.sh

- Merge commit có hai cha, nên Git hỏi: "ngược lại so với cha nào?". `-m 1` nghĩa là giữ phía cha thứ nhất, tức `main`.
- Phần cuối là một cái bẫy: sửa xong trên nhánh rồi gộp lại, `cart.txt` **không** quay về. Với Git, `Add broken cart` đã được gộp từ trước; việc đảo nó là một thay đổi có chủ ý sau đó. Muốn lấy lại, phải **đảo cái commit đảo** trước: `git revert <id của commit Revert>`.

## Cùng làm (We Do): đảo rồi đổi ý

Việc tăng giá bị đảo, hôm sau sếp muốn tăng lại:

```bash
git revert --no-edit HEAD      # undo "Raise price"
git revert --no-edit ____      # bring it back
```

Gợi ý: commit cần đảo lần này là commit nào?

Đáp án (`we_do.sh`):

@@out we_do.sh

## Tự làm (You Do)

1. Bạn lỡ tạo hai commit trên `wrong-branch`, đáng ra phải ở `main`. Chép cả hai bằng **một** lệnh. (`you_do.sh`)
2. Đảo một commit mà dòng đó đã bị sửa tiếp bởi commit sau. Git phản ứng ra sao? Hủy thế nào? (`conflict.sh`)
3. Đảo ba commit liên tiếp nhưng chỉ tạo **một** commit. Gợi ý: tùy chọn `--no-commit`.

Bài 1:

@@out you_do.sh

`A..B` nghĩa là "sau A, tới B". Commit A **không** được tính.

Bài 2:

@@out conflict.sh

Xử lý như mọi xung đột khác: sửa, `add`, `git revert --continue`. Bài 3: `git revert --no-commit HEAD~3..HEAD`, rồi `git commit`.

## Chọn lệnh nào?

| Tình huống | Lệnh |
|---|---|
| commit sai, **đã** push | `revert` |
| commit sai, **chưa** push | `reset` (bài 019) hoặc `rebase -i` |
| cần một commit ở nhánh khác | `cherry-pick` |
| cần **toàn bộ** nhánh khác | `merge` hoặc `rebase` |

# Lỗi hay gặp

1. **Dùng `reset` và `push --force` để bỏ một commit trên `main`.** Người đã `pull` sẽ đưa nó trở lại ở lần push sau. Dùng `revert`.
2. **Tưởng `revert <id>` đưa dự án về thời điểm của commit đó.** Nó chỉ đảo thay đổi của **một** commit.
3. **Cherry-pick thường xuyên giữa hai nhánh sống lâu.** Cùng một thay đổi thành nhiều commit khác id, và lần gộp sau dễ xung đột. Gộp nhánh thì tốt hơn.
4. **Gộp lại nhánh đã bị đảo merge** mà không đảo cái đảo, như ví dụ trên: code cũ âm thầm thiếu mất.

# Tóm tắt

- `revert` thêm một commit làm ngược lại; dùng cho commit đã gửi đi.
- `cherry-pick` chép thay đổi của một commit sang nhánh hiện tại; thêm `-x` để ghi nguồn.
- Đảo merge cần `-m 1`; muốn gộp lại thì đảo cái commit đảo.
- `A..B` không gồm A.

Bài tiếp theo: `019-reset-and-reflog`, lùi con trỏ nhánh và cứu lại commit đã mất.
=====QUIZ
# Quiz: Revert và cherry-pick

Trả lời mà không mở lại bài.

1. Vì sao `revert` an toàn trên nhánh chung còn `reset` thì không?
2. Lịch sử là A, B, C (C mới nhất). Sau `git revert B` có mấy commit? Thay đổi của C còn không?
3. Khi nào cần cherry-pick thay vì merge?
4. `-x` của cherry-pick thêm gì, và để làm gì?
5. `git revert <merge>` báo lỗi. Thiếu gì? Con số 1 nghĩa là gì?
6. Bạn đảo một merge, sửa nhánh, rồi gộp lại, nhưng code cũ không xuất hiện. Giải thích và nêu cách sửa.
7. Điền chỗ trống để chép các commit C và D (đứng sau B): `git cherry-pick ____`.
8. Chọn lệnh: (a) commit có lỗi nằm trên `main` từ hôm qua; (b) commit nháp vừa tạo, chưa push; (c) bản vá trên `main` cần có trong bản phát hành cũ.

<details><summary>Đáp án gợi ý</summary>

1. `revert` chỉ thêm commit; `reset` bỏ commit mà người khác đã có.
2. Bốn. Còn.
3. Khi chỉ cần một vài commit chứ không cần cả nhánh.
4. Dòng `(cherry picked from commit ...)`, để truy ngược về commit gốc.
5. `-m 1`: giữ phía cha thứ nhất, tức nhánh nhận merge.
6. Git coi các commit cũ là đã gộp; phần đảo là thay đổi đến sau. Đảo commit đảo trước khi gộp lại.
7. `B..D`.
8. (a) `revert`; (b) `reset` hoặc `rebase -i`; (c) `cherry-pick`.

</details>
