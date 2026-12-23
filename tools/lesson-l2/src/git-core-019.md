title: Reset và reflog: lùi lại, và cứu thứ đã mất

# Mục tiêu

Sau bài này, người học làm được:

1. Dự đoán ba vùng (commit, staging, file) thay đổi thế nào sau `reset --soft`, `--mixed`, `--hard`.
2. Chọn đúng kiểu reset cho từng việc.
3. Tìm lại commit, nhánh đã mất bằng `git reflog`.
4. Nói được thứ gì cứu được và thứ gì không.

# Giải thích

Bài 004 dùng `restore` để bỏ thay đổi trong file. Bài này lùi cả **nhánh**.

Nhánh chỉ là một cái tên trỏ tới một commit (bài 008). `git reset <commit>` dời cái tên đó sang commit khác. Các tùy chọn quyết định hai vùng còn lại có bị đổi theo không:

| Lệnh | Nhánh | Staging | File |
|---|---|---|---|
| `reset --soft` | dời | giữ | giữ |
| `reset --mixed` (mặc định) | dời | dọn | giữ |
| `reset --hard` | dời | dọn | **ghi đè** |

Mỗi mức làm thêm một việc so với mức trước.

## Reflog: nhật ký di chuyển

Commit không còn nhánh nào trỏ tới **chưa** bị xóa ngay. Git ghi lại mỗi lần `HEAD` di chuyển vào **reflog**. Tìm được id trong đó là lấy lại được.

Reflog chỉ có trên máy bạn, và có hạn: mặc định mục không còn thuộc nhánh nào được giữ 30 ngày, các mục khác 90 ngày.

# Ví dụ

## Ví dụ mẫu (I Do)

### Ba kiểu reset

Mỗi lần đều bắt đầu với hai commit, rồi lùi một (`demo.sh`):

@@out demo.sh

- `--soft`: `A` nghĩa là `cart.txt` còn nằm trong staging, sẵn sàng commit lại. Hợp để gộp hoặc viết lại commit cuối.
- `--mixed`: `??` nghĩa là file còn nhưng chưa `add`. Hợp để chọn lại từng phần.
- `--hard`: file biến mất khỏi thư mục.

### Cứu commit sau `--hard`

`reflog.sh`:

@@out reflog.sh

Đọc reflog từ trên xuống, mới nhất trước. `HEAD@{1}` là "nơi `HEAD` đứng trước lần di chuyển vừa rồi", tức ngay trước lúc reset nhầm.

### Cứu nhánh đã xóa

`deleted_branch.sh`:

@@out deleted_branch.sh

Khi xóa, Git in luôn id (`was ...`). Không còn dòng đó thì tìm trong reflog.

### Thứ chưa commit

`uncommitted.sh`: một file chỉ sửa, một file đã `add`.

@@out uncommitted.sh

- Dòng thêm vào `menu.txt` chưa từng được `add`: **mất hẳn**. Git chưa bao giờ biết tới nó.
- `notes.txt` đã `add` nên nội dung còn trong repo; `fsck` tìm được, nhưng mất tên file.

Đó là lý do nên commit sớm: thứ đã commit gần như luôn cứu được.

## Cùng làm (We Do): commit nhầm vào main

Bạn vừa commit lên `main`, đáng ra phải ở nhánh `feature`. Chưa push. Điền lệnh:

```bash
git branch ____             # keep the commit under a new name
git reset ____ HEAD~1       # move main back
git switch feature
```

Gợi ý: phải làm bước nào **trước** để commit luôn có một nhánh giữ nó? Thư mục đang sạch thì `--hard` có làm mất gì không?

Đáp án (`we_do.sh`):

@@out we_do.sh

## Tự làm (You Do)

Làm trong repo thử.

1. Rebase xong thì thấy kết quả không như ý. Đưa nhánh về như trước khi rebase. Gợi ý: Git để lại một tên đặc biệt là `ORIG_HEAD`. (`you_do.sh`)
2. Bạn lỡ `git commit --amend` và mất thông điệp cũ. Tìm lại commit cũ thế nào?
3. Chạy `git reset --hard` hai lần rồi tìm commit từ ba bước trước. Dùng `HEAD@{n}` nào?

Bài 1:

@@out you_do.sh

`ORIG_HEAD` được ghi trước mỗi lần `reset`, `merge`, `rebase`. Bài 2: `git reflog`; `amend` tạo commit mới, commit cũ là `HEAD@{1}`.

# Lỗi hay gặp

1. **`git reset --hard` khi còn thay đổi chưa commit.** Không có cách cứu chắc chắn. Chạy `git status` trước, và `git stash -u` nếu không chắc.
2. **Reset nhánh đã push rồi `push --force`.** Người khác đang có các commit đó. Dùng `revert` (bài 018).
3. **Hoảng rồi gõ thêm nhiều lệnh.** Mỗi lệnh thêm một mục vào reflog và làm khó tìm hơn. Dừng lại, đọc `git reflog`, rồi tạo **nhánh** trỏ vào commit cần cứu trước khi làm gì tiếp.
4. **Clone lại repo để "làm mới".** Bản clone mới có reflog trống. Commit chưa push chỉ có trong thư mục cũ, nên đừng xóa nó.

# Tóm tắt

- `soft` giữ tất cả, `mixed` dọn staging, `hard` ghi đè cả file.
- `git reflog` liệt kê những nơi `HEAD` từng đứng; `HEAD@{1}` là ngay trước đó.
- Đã commit thì cứu được; chưa `add` thì không.
- Cứu bằng cách đặt một nhánh vào commit tìm thấy.

Bài tiếp theo: `020-blame-and-bisect`, tìm commit gây ra lỗi.
=====QUIZ
# Quiz: Reset và reflog

Trả lời mà không mở lại bài.

1. Điền vào bảng: sau `--soft`, `--mixed`, `--hard`, thay đổi của commit bị lùi nằm ở đâu?
2. Muốn gộp ba commit cuối thành một, dùng kiểu reset nào?
3. Bạn vừa `git reset --hard HEAD~3` nhầm. Viết lệnh quay lại.
4. Reflog có được đẩy lên GitHub không? Đồng nghiệp có dùng nó để cứu commit của bạn được không?
5. Sửa file cả buổi, chưa `add`, rồi `git reset --hard`. Cứu được không?
6. Commit nhầm lên `main`, chưa push. Nêu các bước chuyển nó sang nhánh mới.
7. `ORIG_HEAD` dùng để làm gì?
8. Vì sao nên tạo nhánh ở commit tìm thấy trong reflog thay vì chỉ `git switch --detach` tới nó?

<details><summary>Đáp án gợi ý</summary>

1. Soft: trong staging. Mixed: trong thư mục, chưa `add`. Hard: không còn ở đâu, chỉ còn trong commit cũ.
2. `--soft HEAD~3` rồi `git commit`.
3. `git reset --hard HEAD@{1}`, sau khi xem `git reflog`.
4. Không, và không: nó chỉ ở máy bạn.
5. Không bằng Git. Có thể trình soạn thảo còn lịch sử riêng.
6. `git branch feature`; `git reset --hard HEAD~1`; `git switch feature`.
7. Vị trí trước lần `reset`, `merge` hoặc `rebase` gần nhất, để quay lại.
8. Không có nhánh giữ thì commit lại thành mồ côi và cuối cùng bị dọn.

</details>
