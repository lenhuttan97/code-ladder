---
title: "Nhánh: thử việc mới mà không đụng bản chính"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L0-beginner/004-undo-basics
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-switch  # tạo và chuyển nhánh
  - https://git-scm.com/docs/git-branch  # liệt kê, đổi tên, xóa, -d và -D
  - https://git-scm.com/docs/gitglossary  # branch, HEAD
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo, chuyển, đổi tên và xóa nhánh.
- Giải thích nhánh là một cái tên trỏ tới commit, và `HEAD` là gì.
- Chuyển nhánh an toàn khi đang có thay đổi chưa commit.
- Cứu tình huống sửa nhầm trên `main`.

# Giải thích

Tới giờ mọi commit nối thành một hàng trên `main`. Muốn thử một tính năng mất ba ngày, trong khi `main` phải luôn chạy được, thì cần một đường riêng.

## 1. Nhánh là một nhãn dán

Mỗi commit nhớ commit đứng trước nó. **Nhánh** (branch) chỉ là một cái tên trỏ vào **một** commit. Khi bạn commit, nhãn của nhánh hiện tại tự dời sang commit mới. Tạo nhánh là dán thêm một nhãn, nên tức thì và không chép file nào.

**`HEAD`** cho biết bạn đang đứng ở nhánh nào.

```
A --- B          main
       \
        C        add-cake  <- HEAD
```

## 2. Các lệnh

| Việc | Lệnh |
|---|---|
| tạo và chuyển sang | `git switch -c tên` |
| chuyển sang nhánh có sẵn | `git switch tên` |
| quay lại nhánh vừa rời | `git switch -` |
| liệt kê | `git branch` (dấu `*` là nhánh hiện tại) |
| đổi tên | `git branch -m cũ mới` |
| xóa | `git branch -d tên` |

Tài liệu cũ dùng `git checkout -b tên` thay cho `git switch -c tên`; kết quả giống nhau.

## 3. Chuyển nhánh đổi cả thư mục

`git switch` thay file trong thư mục thành bản của nhánh kia. Thay đổi chưa commit thì đi theo bạn nếu không đụng độ. Nếu bị đè mất, Git **từ chối** chuyển.

## 4. Đặt tên

Ngắn, nói lên việc: `add-search`, `fix/login-error`. Dùng chữ thường không dấu, gạch nối thay dấu cách.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, tự tạo repo trong thư mục tạm. Dòng bắt đầu bằng `$` là lệnh.

## Ví dụ mẫu (I Do): thêm món trên nhánh riêng

`demo.sh`: sau khi tạo nhánh, ta thêm dòng `bánh` vào `menu.txt` và commit với thông điệp `Add cake`.

```text
$ git switch -c add-cake
Switched to a new branch 'add-cake'
$ git branch
* add-cake
  main
$ cat menu.txt
trà 30000
bánh 45000
$ git switch main
Switched to branch 'main'
$ cat menu.txt
trà 30000
$ git log --all '--format=%s (%D)'
Add cake (add-cake)
Add menu (HEAD -> main)
```

- `menu.txt` có dòng `bánh` ở nhánh `add-cake`, và không có khi quay về `main`. Cùng một file, hai nội dung, tùy nhánh.
- Lệnh cuối cho thấy hai nhãn trỏ vào hai commit. `HEAD -> main` là chỗ đang đứng.
- Chưa có gì được đưa vào `main`. Việc đó là gộp nhánh, bài 009.

## Ví dụ mẫu, tiếp: Git ngăn mất việc

`dirty.sh`: nhánh `sale` đã đổi giá trà. Ở `main`, ta sửa cùng dòng đó mà chưa commit, rồi thử chuyển.

```text
$ git switch sale
error: Your local changes to the following files would be overwritten by checkout:
	menu.txt

Aborting
$ cat menu.txt
trà 32000
$ git branch --show-current
main
```

Git dừng lại vì chuyển sang `sale` sẽ ghi đè `trà 32000` chưa được lưu ở đâu cả. Ba cách đi tiếp: commit, bỏ thay đổi bằng `git restore`, hoặc cất tạm bằng stash (bài 015).

## Cùng làm (We Do): lỡ sửa trên `main`

Bạn đã sửa file nhưng quên tạo nhánh, và chưa commit. Đưa thay đổi sang nhánh `add-milk` rồi commit ở đó.

```bash
git status --short
git ____ ____ add-milk
git commit -q ____ "Add milk"
```

Gợi ý: nhánh mới bắt đầu từ đúng chỗ đang đứng, nên có gì để đụng độ không?

Đáp án: `switch -c`, `-am`. Kết quả (`wrong_branch.sh`):

```text
$ git status --short
 M menu.txt
$ git switch -c add-milk
Switched to a new branch 'add-milk'
$ git log --all '--format=%s (%D)'
Add milk (HEAD -> add-milk)
Add menu (main)
```

Thay đổi đi theo sang nhánh mới, `main` vẫn sạch. Làm việc này càng sớm càng tốt: đã commit trên `main` rồi thì phải thêm bước (câu 9 của quiz).

## Tự làm (You Do)

1. Tạo repo có một commit, tạo nhánh `fix-typo` sửa `post.txt` và commit. Từ `main`, xem commit nào chỉ có trên nhánh kia, xem khác biệt, rồi đổi tên nhánh thành `fix-greeting`. So với `you_do.sh`:

```text
$ git log --format=%s main..fix-typo
Fix greeting
$ git diff --stat main fix-typo
 post.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git branch -m fix-typo fix-greeting
$ git branch
  fix-greeting
* main
```

2. Dùng `git switch -` hai lần liên tiếp. Bạn đang ở đâu?
3. Tạo ba nhánh từ `main`, xóa cả ba. Thư mục có thay đổi gì không, vì sao?

# Lỗi hay gặp

## 1. Xóa nhánh chưa gộp

`delete.sh` xóa hai nhánh: `done-work` đã gộp vào `main`, `experiment` thì chưa.

```text
$ git branch -d done-work
Deleted branch done-work (was 1bc3ecb).
$ git branch -d experiment
error: the branch 'experiment' is not fully merged
$ git branch
  experiment
* main
```

Vì sao: xóa `experiment` thì không còn nhãn nào trỏ tới commit của nó, coi như mất. `-d` kiểm tra giúp bạn. `-D` xóa bằng mọi giá; chỉ dùng khi chắc chắn bỏ. Dòng `was ...` ghi mã commit cũ, đủ để tạo lại nhánh nếu hối hận: `git branch done-work <mã>`.

## 2. Tạo nhánh từ nhầm chỗ

`git switch -c new` bắt đầu từ nhánh **đang đứng**. Đang ở `add-cake` mà tạo nhánh mới thì nó mang theo mọi commit của `add-cake`. Cách sửa: ghi rõ điểm bắt đầu, `git switch -c new main`.

## 3. Để nhánh sống quá lâu

Càng lâu, `main` càng đi xa, lúc gộp càng nhiều xung đột. Cách sửa: chia nhỏ việc, gộp trong vài ngày, xóa nhánh sau khi gộp.

# Tóm tắt

- Nhánh là nhãn trỏ tới một commit; `HEAD` là nhánh đang đứng.
- `git switch -c` tạo, `git switch` chuyển, `git branch -d` xóa an toàn.
- Chuyển nhánh đổi nội dung thư mục; Git từ chối nếu sẽ mất việc chưa lưu.
- Lỡ sửa trên `main` mà chưa commit: chỉ cần `git switch -c`.

Bài tiếp theo: `009-merge` — đưa nhánh về `main`.
