---
title: "Xem lịch sử và khác biệt"
track: git/core
level: L0
prereqs:
  - tracks/git/core/L0-beginner/002-install-and-first-commit
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-log  # --oneline, -n, lọc theo file
  - https://git-scm.com/docs/git-show
  - https://git-scm.com/docs/git-diff  # diff, --staged, so hai commit
  - https://git-scm.com/docs/gitrevisions  # HEAD, HEAD~2
  - https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History  # chỉ đọc để kiểm chứng (CC BY-NC-SA)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng `git log` để tìm ai commit, lúc nào, ghi chú gì.
- Đọc một bản diff: dòng nào bị bỏ, dòng nào được thêm.
- Chọn đúng giữa `git diff`, `git diff --staged` và `git show`.

# Giải thích

Bài 002 tạo ra commit. Commit chỉ có ích khi bạn đọc lại được: hôm qua chạy, hôm nay hỏng, vậy đã đổi gì?

## 1. `git log`: danh sách commit

`git log` in các commit từ mới đến cũ. Danh sách dài hơn màn hình thì Git mở trình xem: phím cách để sang trang, `q` để **thoát**.

Hai cách rút gọn hay dùng: `--oneline` in mỗi commit một dòng, `-n 5` chỉ lấy năm commit gần nhất.

## 2. Gọi tên một commit

- Bằng mã: bảy ký tự đầu là đủ, ví dụ `233337a`.
- `HEAD`: commit bạn đang đứng, thường là commit mới nhất.
- `HEAD~1` là commit ngay trước đó, `HEAD~2` là trước nữa.

## 3. Đọc diff

**Diff** là bản so sánh hai phiên bản, in theo từng dòng:

- dấu `-` ở đầu: dòng có ở bản cũ, không còn ở bản mới;
- dấu `+`: dòng mới có;
- dấu cách: dòng giữ nguyên, in ra để bạn biết đang ở đoạn nào.

Git không có dấu "sửa". Sửa một dòng hiện thành một dòng `-` và một dòng `+`.

## 4. So cái gì với cái gì

| Lệnh | So |
|---|---|
| `git diff` | staging với thư mục làm việc: phần **chưa** `add` |
| `git diff --staged` | commit cuối với staging: phần **sắp** commit |
| `git show <commit>` | commit đó với commit ngay trước nó |
| `git diff A B` | commit A với commit B |

# Ví dụ

Repo mẫu `quan-nuoc` có ba commit, do `shop.sh` tạo sẵn. Lan thêm trà, Lan thêm cà phê, rồi Minh tăng giá trà.

## Ví dụ mẫu (I Do): ai đã đổi giá trà?

Tôi mở danh sách trước (`log.sh`):

```text
$ git log
commit 233337a722a4077f602a999b1b3cbe52d790ef9e
Author: Minh <minh@example.com>
Date:   Sun Mar 1 14:29:40 2026 +0700

    Raise the tea price

commit f9429c2e162083cfe21d4421e2c27edd02708054
Author: Lan <lan@example.com>
Date:   Sun Mar 1 14:28:40 2026 +0700

    Add coffee to the menu

commit 11b19db52b6c5cc938a0c53b637104eb96abeb81
Author: Lan <lan@example.com>
Date:   Sun Mar 1 14:27:40 2026 +0700

    Add tea to the menu
```

Commit trên cùng là mới nhất. Đọc nhanh thì tôi dùng dạng gọn:

```text
$ git log --oneline
233337a Raise the tea price
f9429c2 Add coffee to the menu
11b19db Add tea to the menu
```

Ghi chú "Raise the tea price" có vẻ đúng thứ cần tìm. Tôi mở nó ra (`show.sh`):

```text
$ git show HEAD
commit 233337a722a4077f602a999b1b3cbe52d790ef9e
Author: Minh <minh@example.com>
Date:   Sun Mar 1 14:29:40 2026 +0700

    Raise the tea price

diff --git a/menu.txt b/menu.txt
index 965845c..4fc1aa3 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,2 @@
-trà 30000
+trà 35000
 cà phê 25000
```

- Phần đầu cho biết người và giờ: Minh, 14:29.
- `--- a/menu.txt` là bản cũ, `+++ b/menu.txt` là bản mới.
- `@@ -1,2 +1,2 @@`: đoạn này bắt đầu từ dòng 1 và dài 2 dòng, ở cả hai bản. Lúc mới học có thể bỏ qua dòng này.
- `-trà 30000` rồi `+trà 35000`: giá đổi từ 30000 thành 35000. Cà phê có dấu cách ở đầu nên không đổi.

Có nhiều commit thì lọc theo file: `git log --oneline -- menu.txt` chỉ liệt kê những commit đụng tới `menu.txt`.

## Ví dụ mẫu, tiếp: xem lại trước khi commit

Tôi thêm nước cam rồi kiểm tra xem mình đã đổi gì (`diff.sh`):

```text
# ghi menu.txt: trà 35000 | cà phê 25000 | nước cam 40000
$ git diff
diff --git a/menu.txt b/menu.txt
index 4fc1aa3..5daa513 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,3 @@
 trà 35000
 cà phê 25000
+nước cam 40000
```

Đúng một dòng `+`. Tôi `add`, rồi gõ lại lệnh cũ:

```text
$ git add menu.txt
$ git diff
$ git diff --staged
diff --git a/menu.txt b/menu.txt
index 4fc1aa3..5daa513 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,3 @@
 trà 35000
 cà phê 25000
+nước cam 40000
```

Lần này `git diff` không in gì, vì thứ vừa sửa đã nằm trong staging. Muốn xem nó thì dùng `--staged`. Tập thói quen gõ `git diff --staged` ngay trước mỗi commit: đó là lần cuối để thấy một dòng in thử còn sót.

## Cùng làm (We Do): từ commit đầu đến nay đổi những gì?

Repo có ba commit. So commit **đầu tiên** với commit mới nhất:

```text
$ git diff ____ HEAD
```

Trước khi xem đáp án, viết ra giấy các dòng `-` và `+` bạn nghĩ sẽ thấy. Commit đầu chỉ có `trà 30000`; bản mới nhất có `trà 35000` và `cà phê 25000`.

Gợi ý: từ commit mới nhất lùi mấy bước thì tới commit đầu?

Đáp án (`we_do.sh`): `HEAD~2`.

```text
$ git diff HEAD~2 HEAD
diff --git a/menu.txt b/menu.txt
index 828360f..4fc1aa3 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1 +1,2 @@
-trà 30000
+trà 35000
+cà phê 25000
```

Bản cũ đứng trước, bản mới đứng sau. Đảo thứ tự thì `+` và `-` đổi chỗ cho nhau.

## Tự làm (You Do)

1. Trong một repo có sẵn `menu.txt`, đổi giá cà phê rồi `git add`. Tạo thêm `gio-mo-cua.txt` nhưng không `add`. Đoán `git status --short` và `git diff --staged` in gì, rồi chạy. Kết quả của `you_do.sh`:

```text
$ git status --short
M  menu.txt
?? gio-mo-cua.txt
$ git diff --staged
diff --git a/menu.txt b/menu.txt
index 4fc1aa3..0155ba9 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,2 @@
 trà 35000
-cà phê 25000
+cà phê 28000
```

2. Trong repo `nhat-ky` ở bài 002, tìm commit thêm `ngay-1.txt` bằng `git log`, rồi mở nó bằng `git show`.
3. `git log --format='%h %an: %s'` in gì? Chạy thử, rồi đoán `%h`, `%an`, `%s` là gì.

# Lỗi hay gặp

## 1. File mới mà `git diff` không thấy

```text
# ghi gio-mo-cua.txt: 8h-22h
$ git diff
$ git status --short
?? gio-mo-cua.txt
```

Vì sao: `git diff` chỉ so file Git đang theo dõi, mà `gio-mo-cua.txt` thì chưa. Cách sửa: xem `git status` để biết có file mới; `add` nó rồi dùng `git diff --staged`.

## 2. `git diff` trống, tưởng chưa lưu file

Đã `add` rồi thì `git diff` không còn gì để so. Cách sửa: `git diff --staged`. Nếu cũng trống thì mới kiểm tra xem trình soạn thảo đã lưu chưa.

## 3. Gõ sai mã commit

```text
$ git show abc1234
fatal: ambiguous argument 'abc1234': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
```

Vì sao: không commit nào có mã bắt đầu bằng `abc1234`. Cách sửa: chép mã từ `git log --oneline`.

## 4. Kẹt trong màn hình log

Gõ lệnh mà chỉ thấy dấu `:` ở góc dưới. Bạn đang ở trong trình xem. Cách sửa: bấm `q`.

# Tóm tắt

- `git log --oneline`: danh sách commit, mới ở trên. Thoát bằng `q`.
- `git show <commit>`: một commit đã đổi gì.
- `-` là dòng cũ, `+` là dòng mới; sửa một dòng hiện cả hai.
- `git diff` cho phần chưa `add`, `git diff --staged` cho phần sắp commit.
- `HEAD` là commit đang đứng, `HEAD~1` là commit trước nó.

Bài tiếp theo: `004-undo-basics` — bỏ một thay đổi sai mà không mất phần đúng.
