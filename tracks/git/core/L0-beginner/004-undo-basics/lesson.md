---
title: "Hoàn tác an toàn"
track: git/core
level: L0
prereqs:
  - tracks/git/core/L0-beginner/003-history-and-diff
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-restore  # restore lấy từ staging; --staged lấy từ HEAD
  - https://git-scm.com/docs/git-commit  # --amend thay commit cuối, cảnh báo khi đã chia sẻ
  - https://git-scm.com/docs/git-checkout  # cách viết cũ
  - https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things  # chỉ đọc để kiểm chứng (CC BY-NC-SA)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Bỏ thay đổi trong một file bằng `git restore`.
- Đưa file ra khỏi staging mà không mất nội dung.
- Sửa commit cuối bằng `git commit --amend`.
- Nói trước lệnh nào làm mất dữ liệu, và khi nào không được `--amend`.

# Giải thích

Bài 003 dạy nhìn ra thay đổi sai. Bài này bỏ nó đi. Hãy tập trong một repo thử nghiệm, vì có một lệnh ở đây **xóa thật**.

Chọn lệnh theo chỗ cái sai đang nằm:

| Cái sai đang ở | Lệnh | Mất nội dung? |
|---|---|---|
| Thư mục làm việc, chưa `add` | `git restore <file>` | **Có**, phần sửa mất hẳn |
| Staging, lỡ `add` | `git restore --staged <file>` | Không |
| Commit cuối, chưa đẩy lên đâu | `git commit --amend` | Không |

## 1. `git restore`: trả file về như cũ

Lệnh này chép bản trong staging đè lên file của bạn. Nếu bạn chưa `add` gì, staging giống commit cuối, nên file trở về như commit cuối.

Phần bị đè chưa từng được lưu vào Git, nên Git không có gì để lấy lại. Vì vậy gõ `git diff <file>` trước, đọc xem mình sắp bỏ những dòng nào.

## 2. `git restore --staged`: rút khỏi khung hình

Lệnh này chỉ đổi staging. File trên máy giữ nguyên từng chữ. Nó là phép ngược của `git add`.

## 3. `git commit --amend`: chụp lại tấm cuối

Lệnh này thay commit cuối bằng một commit mới gồm nội dung cũ, cộng những gì đang ở staging. Dùng khi viết sai ghi chú, hoặc quên một file.

Commit mới có **mã khác**. Nếu commit cũ đã được đẩy lên GitHub, bản trên đó và bản trên máy sẽ lệch nhau, ai đã tải về cũng bị lệch theo. Vì vậy chỉ `--amend` khi commit **chưa push**.

Tài liệu cũ hay viết `git checkout -- <file>` thay cho `git restore <file>`, và `git reset HEAD <file>` thay cho `git restore --staged <file>`. Chúng cho cùng kết quả; lệnh mới dễ đọc hơn.

# Ví dụ

Các ví dụ bắt đầu từ repo `quan-nuoc` ở bài 003: `menu.txt` có `trà 35000` và `cà phê 25000`.

## Ví dụ mẫu (I Do): gõ nhầm, chưa `add`

Tôi lỡ xóa dòng cà phê và gõ thiếu một số 0 (`restore.sh`):

```text
$ git status --short
 M menu.txt
$ git diff
diff --git a/menu.txt b/menu.txt
index 4fc1aa3..b74b6c6 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1 @@
-trà 35000
-cà phê 25000
+trà 3500
```

Chữ `M` ở cột phải nên cái sai còn trong thư mục làm việc. Diff cho thấy cả thay đổi này đều là nhầm, không có dòng nào cần giữ. Giờ tôi mới bỏ nó:

```text
$ git restore menu.txt
$ git status --short
$ cat menu.txt
trà 35000
cà phê 25000
```

## Ví dụ mẫu, tiếp: lỡ `add` một file riêng tư

Tôi `add` hai file, nhưng `nhap.txt` là ghi chú riêng (`unstage.sh`):

```text
$ git status --short
M  menu.txt
A  nhap.txt
$ git restore --staged nhap.txt
$ git status --short
M  menu.txt
?? nhap.txt
$ cat nhap.txt
ghi chú riêng
```

`A` (added) đổi về `??`: file ra khỏi staging. Lệnh `cat` cho thấy nội dung vẫn còn. `menu.txt` không bị ảnh hưởng vì tôi chỉ ghi tên một file.

## Ví dụ mẫu, tiếp: sai chính tả trong ghi chú

`openning` thừa một chữ n. Commit này chưa push (`amend.sh`):

```text
$ git log --oneline -n 2
b9ee6ac Add openning hours
233337a Raise the tea price
$ git commit -q --amend -m 'Add opening hours'
$ git log --oneline -n 2
f5176d2 Add opening hours
233337a Raise the tea price
```

Vẫn hai commit, nhưng mã trên cùng đổi từ `b9ee6ac` thành `f5176d2`: đó là một commit mới thế chỗ, commit bên dưới giữ nguyên.

## Cùng làm (We Do): quên một file

Bạn vừa commit "Add hours and address" nhưng quên `dia-chi.txt`. Bổ sung vào chính commit đó, giữ nguyên ghi chú:

```text
$ git status --short
?? dia-chi.txt
$ git ____ dia-chi.txt
$ git commit ____ --no-edit
```

Gợi ý: `--no-edit` nghĩa là giữ ghi chú cũ. File phải ở vùng nào thì commit mới lấy được?

Đáp án (`we_do.sh`): `add` và `--amend`. Commit cuối giờ có đủ hai file:

```text
$ git show --stat --format=%s HEAD
Add hours and address

 dia-chi.txt    | 1 +
 gio-mo-cua.txt | 1 +
 2 files changed, 2 insertions(+)
```

## Tự làm (You Do)

1. Ghi đè `menu.txt` bằng một dòng vô nghĩa rồi `git add` nó. Đưa file về như commit cuối. Cần **hai** lệnh; trước mỗi lệnh, đoán hai cột của `git status --short`. Kết quả (`you_do.sh`):

```text
$ git status --short
M  menu.txt
$ git restore --staged menu.txt
$ git status --short
 M menu.txt
$ git restore menu.txt
$ git status --short
$ cat menu.txt
trà 35000
cà phê 25000
```

2. Tạo một commit với ghi chú "asdf", rồi sửa thành ghi chú tử tế.
3. Với mỗi tình huống, chọn lệnh hoặc nói "không dùng được": (a) đã push hôm qua, ghi chú sai chính tả; (b) lỡ `add` file mật khẩu, chưa commit; (c) thử nghiệm hỏng trong `app.py`, chưa `add`.

Đáp án câu 3 ở câu 7 của `quiz.md`.

# Lỗi hay gặp

## 1. `restore` mà file vẫn sai

```text
# ghi menu.txt: xóa nhầm hết
$ git add menu.txt
$ git restore menu.txt
$ cat menu.txt
xóa nhầm hết
$ git status --short
M  menu.txt
```

Vì sao: `git restore` lấy bản ở **staging**, mà staging đang chứa chính bản sai. Cách sửa: `git restore --staged menu.txt` trước, rồi `git restore menu.txt`.

## 2. `restore` một file mới tạo

```text
$ git restore nhap.txt
error: pathspec 'nhap.txt' did not match any file(s) known to git
```

Vì sao: Git chưa từng lưu file này nên không có bản nào để trả về. Muốn bỏ nó thì xóa file như bình thường.

## 3. Quên `--staged`

Muốn rút file khỏi staging mà gõ `git restore menu.txt`: phần sửa **chưa** `add` của `menu.txt` mất luôn, còn staging giữ nguyên. Git không hỏi lại. Cách phòng: đọc `git status` trước, nó in sẵn đúng lệnh cần gõ.

## 4. `--amend` sau khi đã push

Lần `git push` tiếp theo bị từ chối vì lịch sử hai bên khác nhau. Cách sửa cho người mới: đừng `--amend` nữa, tạo thêm một commit sửa.

# Tóm tắt

- Xem `git status` để biết cái sai đang ở vùng nào, rồi mới chọn lệnh.
- `git restore <file>` xóa phần sửa chưa `add`, không lấy lại được. Xem `git diff` trước.
- `git restore --staged <file>` chỉ rút khỏi staging, nội dung còn nguyên.
- `git commit --amend` thay commit cuối; chỉ dùng khi chưa push.

Bài tiếp theo: `005-github-push-clone` — đưa repo lên GitHub.
