---
title: "Revert và cherry-pick: đảo một commit, chép một commit"
track: git/core
level: L2
prereqs:
  - tracks/git/core/L1-junior/011-fetch-and-pull
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-revert
  - https://git-scm.com/docs/git-cherry-pick
video:
  youtube: null
  tiktok: null
---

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

```
$ git log --oneline
12cf0d2 Add opening hours
05359ab Free drinks for everyone
bcb9da3 Add menu
$ git revert --no-edit HEAD~1
[main eb8d3cb] Revert "Free drinks for everyone"
 Date: Sun Mar 1 14:31:40 2026 +0700
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline
eb8d3cb Revert "Free drinks for everyone"
12cf0d2 Add opening hours
05359ab Free drinks for everyone
bcb9da3 Add menu
$ cat menu.txt
trà 30000
$ ls
hours.txt
menu.txt
```

- Lịch sử dài thêm một commit, không commit nào biến mất.
- Giá trở lại 30000, còn `hours.txt` của commit đến sau vẫn nguyên.
- Đồng nghiệp chỉ cần `pull` như thường.

Khi làm thật, bỏ `--no-edit` và viết **lý do** đảo vào thông điệp.

### Mang bản sửa sang nhánh phát hành

`main` đang có thiết kế mới dang dở. Nhánh `release` chỉ cần bản sửa giá (`cherry_pick.sh`):

```
$ git log --oneline
fd09337 Fix wrong price
379ee2f Start new design
bcb9da3 Add menu
$ git switch -q release
$ git cherry-pick -x fd09337
[release 1066091] Fix wrong price
 Date: Sun Mar 1 14:29:40 2026 +0700
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --format=%s%n%b -1
Fix wrong price
(cherry picked from commit fd0933719620f306cfc08ea8201eed3dab4351b1)

$ ls
menu.txt
```

- `release` có bản sửa nhưng không có `design.txt`.
- `-x` ghi lại id gốc trong thông điệp, để sau này biết nó đến từ đâu.
- Commit trên `release` là một commit **khác**, có id khác.

### Đảo một merge

`revert_merge.sh`:

```
$ git revert --no-edit HEAD
error: commit ab1aad6f790e418d44ba9a098ecca12da8e61119 is a merge but no -m option was given.
fatal: revert failed
$ git revert --no-edit -m 1 HEAD
[main 907958d] Revert "Merge feature"
 Date: Sun Mar 1 14:32:40 2026 +0700
 1 file changed, 1 deletion(-)
 delete mode 100644 cart.txt
$ ls
hours.txt
menu.txt
--- fix on the branch, then merge again
$ git merge -q -m 'Merge feature again' feature
$ ls
hours.txt
menu.txt
repair.txt
```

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

```
$ git revert --no-edit HEAD
[main 6ca9f55] Revert "Raise price"
 Date: Sun Mar 1 14:29:40 2026 +0700
 1 file changed, 1 deletion(-)
 delete mode 100644 price.txt
$ git revert --no-edit HEAD
[main 76c499c] Reapply "Raise price"
 Date: Sun Mar 1 14:30:40 2026 +0700
 1 file changed, 1 insertion(+)
 create mode 100644 price.txt
$ cat price.txt
35000
$ git log --format=%s
Reapply "Raise price"
Revert "Raise price"
Raise price
Add menu
```

## Tự làm (You Do)

1. Bạn lỡ tạo hai commit trên `wrong-branch`, đáng ra phải ở `main`. Chép cả hai bằng **một** lệnh. (`you_do.sh`)
2. Đảo một commit mà dòng đó đã bị sửa tiếp bởi commit sau. Git phản ứng ra sao? Hủy thế nào? (`conflict.sh`)
3. Đảo ba commit liên tiếp nhưng chỉ tạo **một** commit. Gợi ý: tùy chọn `--no-commit`.

Bài 1:

```
$ git switch -q main
$ git cherry-pick wrong-branch~2..wrong-branch
[main b0bc573] Add cart
 Date: Sun Mar 1 14:28:40 2026 +0700
 1 file changed, 1 insertion(+)
 create mode 100644 cart.txt
[main 1d41497] Add coupon
 Date: Sun Mar 1 14:29:40 2026 +0700
 1 file changed, 1 insertion(+)
 create mode 100644 coupon.txt
$ git log --format=%s
Add coupon
Add cart
Add menu
```

`A..B` nghĩa là "sau A, tới B". Commit A **không** được tính.

Bài 2:

```
$ git revert --no-edit HEAD~1
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
error: could not revert 7b37a0f... Raise price
$ git status --short
UU menu.txt
$ cat menu.txt
<<<<<<< HEAD
trà sen 35000
=======
trà 30000
>>>>>>> parent of 7b37a0f (Raise price)
$ git revert --abort
$ git status --short
```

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
