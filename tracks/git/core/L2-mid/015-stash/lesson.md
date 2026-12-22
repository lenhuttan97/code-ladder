---
title: "Stash: cất tạm việc đang làm dở"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L1-junior/008-branches
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-stash
video:
  youtube: null
  tiktok: null
---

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

```
$ git status --short
 M menu.txt
$ git stash push -m 'thêm sữa'
Saved working directory and index state On main: thêm sữa
$ git status --short
$ cat menu.txt
trà 30000
bánh 45000
$ git stash list
stash@{0}: On main: thêm sữa
$ git stash pop -q
$ git status --short
 M menu.txt
$ tail -1 menu.txt
sữa 25000
```

- Sau `stash push`, `git status` không in gì: thư mục sạch, dòng `sữa` biến mất khỏi file.
- Ghi chú `-m` xuất hiện trong danh sách. Không có nó, bạn chỉ thấy `WIP on main`, và tuần sau không nhớ là gì.
- Giữa hai lần gọi stash có một commit mới. `pop` vẫn chạy được, vì nó áp **thay đổi** chứ không chép đè cả file.

## File mới cần `-u`

`untracked.sh` tạo một file chưa từng `add`:

```
$ git stash push
No local changes to save
$ git stash push -u -q -m 'file nháp'
$ ls
menu.txt
$ git stash show --include-untracked --stat
 draft.txt | 1 +
 1 file changed, 1 insertion(+)
```

Lần đầu Git nói không có gì để cất: file chưa được theo dõi thì bị **bỏ lại**. Thêm `-u` (untracked) thì nó mới được cất cùng.

## Khi lấy lại bị xung đột

`conflict.sh`: trong lúc cất, cùng dòng đó đã đổi trên nhánh.

```
$ git stash push -q -m 'tăng giá'
$ git stash pop
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
On branch main
Unmerged paths:
	both modified:   menu.txt

no changes added to commit
The stash entry is kept in case you need it again.
$ cat menu.txt
<<<<<<< Updated upstream
trà 28000
=======
trà 35000
>>>>>>> Stashed changes
$ git stash list
stash@{0}: On main: tăng giá
$ git add menu.txt
$ git stash drop -q
$ git stash list
```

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

```
$ git stash push -q -m 'trang mới'
$ git switch -q -c fix-title
$ git switch -q main
$ git stash pop -q
$ git status --short --branch
## main
 M page.txt
```

## Tự làm (You Do)

Làm trong một repo thử, rồi so với `code/`.

1. Hai file đang sửa, chỉ muốn cất `a.txt`. Gợi ý: đọc phần `[--] <pathspec>` của `git stash push`.
2. Thay đổi trong stash nên thành một nhánh riêng. Lệnh nào vừa tạo nhánh vừa lấy stash ra?
3. Lỡ `git stash drop` nhầm. Làm lại được không? (`drop_rescue.sh`)

Bài 1 và 2 (`you_do.sh`):

```
$ git stash push -q -m 'chỉ file a' -- a.txt
$ git status --short
 M b.txt
$ git stash branch try-a
Switched to a new branch 'try-a'
M	b.txt
On branch try-a
Changes not staged for commit:
	modified:   a.txt
	modified:   b.txt

no changes added to commit
Dropped refs/stash@{0} (7cdfce71fc2c27dc6c81bbd5e51b53957977a917)
$ git branch --show-current
try-a
$ git status --short
 M a.txt
 M b.txt
```

Bài 3:

```
$ git stash push -q -m 'quan trọng'
$ git stash drop
Dropped refs/stash@{0} (249f2b15d1b7f89eab3036b81bc2e45cfd6a0a51)
id found by fsck: 249f2b1
$ git stash apply -q 249f2b15d1b7f89eab3036b81bc2e45cfd6a0a51
$ git diff --stat
 a.txt | 1 +
 1 file changed, 1 insertion(+)
```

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
