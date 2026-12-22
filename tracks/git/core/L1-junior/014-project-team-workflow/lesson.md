---
title: "Mini-project: hai người, một repo"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L1-junior/007-gitignore-and-secrets
  - tracks/git/core/L1-junior/010-merge-conflicts
  - tracks/git/core/L1-junior/013-pull-requests
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/get-started/using-github/github-flow  # quy trình nhánh ngắn và PR
  - https://git-scm.com/docs/git-merge
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đi trọn quy trình nhóm: nhánh, đẩy, PR, xung đột, gộp, dọn dẹp.
- Xử lý xung đột ở nhánh của mình trước khi gộp vào `main`.
- Đọc lịch sử `main` như danh sách các PR đã gộp.
- Tự tập một mình bằng hai bản clone.

# Giải thích

Bài này khép lại L1. Quy trình dưới đây tên là **GitHub flow**, chỉ có hai quy tắc: `main` luôn chạy được, và mọi thay đổi vào `main` đều qua nhánh ngắn cùng PR.

## 1. Tập một mình được

Tạo một repo trên GitHub, clone **hai lần** vào hai thư mục `lan/` và `minh/`. Trong mỗi thư mục đặt tên khác nhau, chỉ cho repo đó:

```bash
git config user.name "Lan"
```

Mở hai cửa sổ terminal, mỗi cửa sổ một người.

## 2. Kịch bản

| Bước | Ai | Việc |
|---|---|---|
| 1 | Minh | thêm `.gitignore`, đẩy lên `main` khi repo còn mới |
| 2 | Minh | nhánh `feat/hours`: thêm dòng giờ mở cửa vào đầu `menu.txt` |
| 3 | Lan | nhánh `fix/tea-price`: sửa giá trà trong cùng file |
| 4 | — | PR #1 của Minh được gộp trước |
| 5 | Lan | cập nhật nhánh từ `main`, gặp xung đột, xử lý, đẩy lại |
| 6 | — | PR #2 của Lan được gộp |
| 7 | Minh | cập nhật `main`, xem kết quả |

## 3. Ai xử lý xung đột?

Người gộp **sau**. Họ đang có cả hai phần trong tay. Làm ở nhánh của mình, để `main` không lúc nào dở dang.

# Ví dụ

## Ví dụ mẫu (I Do): trọn quy trình

`project.sh` mô phỏng kịch bản trên bằng máy chủ giả lập. Hai dòng `# merge the ... pull request` ứng với việc bấm nút gộp trên GitHub.

```text
# minh
$ git switch -q -c feat/hours
$ git push -q -u origin feat/hours
# lan
$ git pull -q
$ git switch -q -c fix/tea-price
$ git push -q -u origin fix/tea-price
# merge the first pull request
$ git switch -q fix/tea-price
$ git merge -q main
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git status --short
UU menu.txt
$ git add menu.txt
$ git commit -q --no-edit
$ git push -q
# merge the second pull request
# minh
$ git switch -q main
$ git pull -q
$ cat menu.txt
Mở cửa 8h
trà 35000
$ git log --first-parent --format=%s
Merge pull request #2 from lan/fix/tea-price
Merge pull request #1 from minh/feat/hours
chore: ignore local settings
Add menu
$ git ls-files
.gitignore
menu.txt
```

Những chỗ đáng xem lại:

- Minh có file `.env` chứa bí mật, nhưng `git ls-files` ở cuối không có nó: `.gitignore` đã làm việc từ bước 1.
- PR đầu gộp êm. PR sau xung đột, vì hai người sửa hai dòng **liền nhau** của `menu.txt`.
- Nội dung đúng giữ cả giờ mở cửa của Minh lẫn giá mới của Lan.
- `git log --first-parent` đọc như nhật ký dự án: mỗi dòng một PR.

## Cùng làm (We Do): làm lại trên GitHub thật

Làm theo bảng kịch bản với hai bản clone. Điền các lệnh của Lan ở bước 5:

```bash
git switch fix/tea-price
git ____ origin
git merge ____
# mở menu.txt, viết lại cho đúng, xóa dấu xung đột
git diff ____
git ____ menu.txt
git commit --no-edit
git ____
```

Gợi ý: có một lệnh kiểm tra còn sót dấu hay không (bài 010).

Đáp án: `fetch`, `origin/main`, `--check`, `add`, `push`. Sau lần đẩy này, PR trên GitHub hết báo xung đột.

## Tự làm (You Do)

1. Đổi vai: lần này Lan gộp trước, Minh xử lý xung đột.
2. Cho Lan đẩy một commit gõ sai lên nhánh, rồi "review" bằng tài khoản của bạn: để lại nhận xét, Lan sửa bằng commit mới.
3. Sau PR #2, dọn cả hai máy: không còn nhánh cũ ở máy lẫn trong `git branch -r`.
4. Viết file `CONTRIBUTING.md` dài khoảng 10 dòng: cách đặt tên nhánh, quy ước commit, ai được gộp PR.

Tự chấm: `main` có đủ hai thay đổi, không còn dấu xung đột, `.env` không có trong `git ls-files`, và mỗi thay đổi là một PR có mô tả.

# Lỗi hay gặp

## 1. Bắt đầu từ `main` cũ

Quên `git pull` trước khi tạo nhánh, nên xung đột với việc đã gộp từ tuần trước. Cách sửa: `git switch main && git pull` trước mỗi việc mới.

## 2. Xử lý xung đột xong mà mất việc của người khác

Lấy trọn bản của mình cho nhanh. Cách sửa: sau khi xử lý, xem `git diff origin/main` trên nhánh: chỉ nên thấy thay đổi **của bạn**, không có dòng nào của người khác bị xóa.

## 3. Hai người cùng làm một nhánh mà không báo

Cả hai đẩy lên `feat/hours`, liên tục bị từ chối. Cách sửa: mỗi người một nhánh; buộc phải chung thì `git pull --rebase` thường xuyên.

# Tóm tắt

- `main` luôn chạy được; mọi việc đi qua nhánh ngắn và PR.
- Người gộp sau xử lý xung đột, ở nhánh của mình.
- Cập nhật `main` trước khi bắt đầu, dọn nhánh sau khi gộp.
- Hai bản clone là đủ để tập một mình.

Đây là bài cuối L1. L2 bắt đầu với `015-stash`.
