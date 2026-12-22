---
title: "Commit nhỏ và thông điệp tốt"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L0-beginner/003-history-and-diff
status: verified
scene3d: null
sources:
  - https://www.conventionalcommits.org/en/v1.0.0/  # type, scope, !, BREAKING CHANGE
  - https://git-scm.com/docs/git-commit#_discussion  # dòng tiêu đề, dòng trống, phần thân
  - https://git-scm.com/docs/git-add  # --patch
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Chia thay đổi thành các commit, mỗi commit một ý.
- Viết dòng tiêu đề theo Conventional Commits.
- Dùng phần thân để ghi **lý do** của thay đổi.
- Chọn từng phần của một file để commit bằng `git add -p`.

# Giải thích

Bài 003 dạy đọc lịch sử. Đọc `update`, `fix`, `fix 2`, `xong` thì lịch sử vô dụng. Người đọc commit của bạn nhiều nhất là chính bạn, sáu tháng sau, lúc đang tìm xem lỗi vào từ đâu.

## 1. Một commit, một ý

Thử mô tả commit bằng một câu. Cần chữ "và" thì có lẽ là hai commit. Commit nhỏ giúp:

- hoàn tác đúng một việc mà không kéo theo việc khác,
- người review hiểu nhanh,
- tìm commit gây lỗi dễ hơn.

Mỗi commit nên để chương trình ở trạng thái chạy được.

## 2. Dòng tiêu đề

**Conventional Commits** là một quy ước phổ biến:

```
<loại>(<phạm vi>): <mô tả>
```

| Loại | Khi nào |
|---|---|
| `feat` | thêm tính năng |
| `fix` | sửa lỗi |
| `docs` | chỉ tài liệu |
| `refactor` | đổi cách viết, hành vi giữ nguyên |
| `test` | thêm hoặc sửa test |
| `chore` | việc phụ: cấu hình, nâng thư viện |

Quy ước gốc chỉ định nghĩa `feat` và `fix`; các loại còn lại do nhóm chọn. Phạm vi có thể bỏ. Thay đổi làm hỏng cách dùng cũ thì thêm `!`: `feat!: ...`. Nhờ dạng cố định, công cụ tự tạo được danh sách thay đổi.

Mô tả ngắn (khoảng 50–70 ký tự), viết như một mệnh lệnh: `add search`, không phải `added search`.

## 3. Phần thân: vì sao

Diff đã cho thấy **đổi gì**. Thứ diff không nói được là **vì sao**: bối cảnh, cách khác đã cân nhắc. Để một dòng trống sau tiêu đề rồi viết.

Dùng `git commit` không có `-m` để mở trình soạn thảo; hoặc `-m` hai lần, lần sau là phần thân.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, tự tạo repo trong thư mục tạm. Dòng bắt đầu bằng `$` là lệnh.

## Ví dụ mẫu (I Do): hai việc, hai commit

`demo.sh`: ta vừa sửa lỗi nhận số lượng âm trong `price.py`, vừa viết `README.md`.

```text
$ git status --short
 M price.py
?? README.md
$ git add price.py
$ git commit -q -m 'fix(price): reject negative quantity' -m 'A typo in the form sent -1 and produced a refund.'
$ git add README.md
$ git commit -q -m 'docs: add readme'
$ git log --format=%s
docs: add readme
fix(price): reject negative quantity
chore: add project skeleton
$ git log -1 --format=%B HEAD~1
fix(price): reject negative quantity

A typo in the form sent -1 and produced a refund.
```

- Hai việc không liên quan nên `add` từng file, commit riêng. `git add .` sẽ gộp chúng lại.
- Tiêu đề nói **đổi gì**, thân nói **vì sao**: biểu mẫu gửi -1 và sinh ra tiền hoàn. Đọc code không thể biết điều này.
- Đọc `git log` ba dòng là nắm được dự án đã đi qua những gì.

## Ví dụ mẫu, tiếp: hai việc trong cùng một file

`split.sh`: `menu.txt` có hai chỗ sửa: giá trà ở đầu file, tên bánh ở cuối file. `git add -p` hỏi từng đoạn: `y` lấy, `n` bỏ qua, `q` thoát.

```text
$ git add -p menu.txt
$ git diff --staged -U0 --no-prefix
diff --git menu.txt menu.txt
index 11a3544..292e3cd 100644
--- menu.txt
+++ menu.txt
@@ -1 +1 @@
-trà 30000
+trà 35000
$ git commit -q -m 'fix: correct tea price'
$ git commit -q -am 'docs: rename cake item'
$ git log --format=%s
docs: rename cake item
fix: correct tea price
chore: add menu
```

Ta trả lời `y` cho đoạn đầu và `n` cho đoạn sau. `git diff --staged` cho xem chính xác những gì sắp commit; nên gõ nó trước mỗi lần commit.

## Cùng làm (We Do): sửa thông điệp gõ sai

Commit cuối ghi `fxi price`, chưa push. Sửa thành thông điệp đúng quy ước.

```bash
git commit -q ____ -m "____: correct tea price"
```

Gợi ý: bài 004 đã dạy sửa commit cuối. Đây là sửa lỗi hay thêm tính năng?

Đáp án: `--amend`, `fix`. Kết quả (`amend.sh`):

```text
$ git commit -q --amend -m 'fix: correct tea price'
$ git log --format=%s
fix: correct tea price
chore: add menu
```

`--amend` tạo commit mới thay commit cũ. Chỉ dùng khi chưa push.

## Tự làm (You Do)

1. Sửa các thông điệp sau cho đúng quy ước: `sửa bug giỏ hàng`, `Added search feature.`, `update`, `docs:readme`. (Thông điệp `update` thiếu gì mà không ai sửa hộ được?)
2. Viết lệnh `git log` chỉ hiện các commit đúng quy ước. Thử trên lịch sử có `feat: add cart`, `Fixed bug`, `docs: explain setup`, `fix(cart): keep items after reload`, `update`, `feat!: drop old price format`. Một lời giải (`you_do.sh`):

```text
$ git log --reverse --format=%s --extended-regexp --grep '^(feat|fix|docs|test|chore|refactor)(\([a-z-]+\))?!?: '
feat: add cart
docs: explain setup
fix(cart): keep items after reload
feat!: drop old price format
```

3. Mở 10 commit gần nhất của một dự án bạn đang làm. Commit nào cần chữ "và" để mô tả?

# Lỗi hay gặp

## 1. Thông điệp lặp lại diff

`fix: change 10 to 20 in config.js` không nói thêm gì. Viết lý do: `fix: raise timeout, large files need 15 seconds`.

## 2. Gom cả ngày vào một commit

Cuối ngày `git add .` và `git commit -m "work"`. Muốn hoàn tác một việc thì phải gỡ tay. Cách sửa: commit khi xong mỗi ý; lỡ gom rồi thì dùng `git add -p` để tách trước khi commit.

## 3. Trộn định dạng lại với sửa lỗi

Trình soạn thảo tự sắp lại 300 dòng, trong đó 2 dòng là sửa lỗi. Người review không thấy 2 dòng đó. Cách sửa: commit phần định dạng riêng, trước hoặc sau.

# Tóm tắt

- Một commit một ý; chương trình chạy được ở mỗi commit.
- `loại(phạm vi): mô tả`, viết như mệnh lệnh; `!` khi làm hỏng cách dùng cũ.
- Phần thân ghi lý do.
- `git add -p` chọn từng đoạn; `git diff --staged` xem trước khi commit.

Bài tiếp theo: `013-pull-requests` — đưa các commit này cho người khác xem.
