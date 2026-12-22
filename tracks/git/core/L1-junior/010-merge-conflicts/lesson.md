---
title: "Xử lý xung đột khi gộp"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L1-junior/009-merge
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-merge#_how_conflicts_are_presented  # dấu xung đột, --abort
  - https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đọc ba dấu `<<<<<<<`, `=======`, `>>>>>>>` và biết phần nào của ai.
- Sửa file thành nội dung đúng, rồi hoàn tất lần gộp.
- Dừng lại và quay về trước khi gộp bằng `--abort`.
- Giải thích vì sao gộp không báo xung đột vẫn có thể hỏng chương trình.

# Giải thích

Bài 009: hai bên sửa **chỗ khác nhau** thì Git tự ghép. Hai bên sửa **cùng một chỗ** thì Git không biết ai đúng. Nó không đoán, mà dừng lại giao cho bạn. Đó là **xung đột** (conflict). Không có gì hỏng, chỉ là một câu hỏi.

## 1. Git để lại gì

- Lần gộp đang **dở dang**, chưa có commit.
- File không đụng nhau đã được ghép xong.
- File xung đột có `UU` trong `git status --short`, bên trong có dấu:

```
<<<<<<< HEAD
bản của nhánh đang đứng
=======
bản của nhánh đang gộp vào
>>>>>>> raise-price
```

## 2. Bốn bước

1. `git status` xem những file nào xung đột.
2. Mở từng file. Viết lại thành nội dung **đúng**, xóa cả ba dòng dấu. Nội dung đúng có thể là bên này, bên kia, hoặc kết hợp.
3. Chạy lại chương trình hay test.
4. `git add <file>` để nói "xong file này", rồi `git commit`.

## 3. Muốn dừng

`git merge --abort` đưa mọi thứ về như trước khi gộp. Dùng khi thấy rối, hoặc cần hỏi người đã viết phần kia. Hỏi trước khi chọn là chuyện bình thường: bạn đang quyết định thay cho cả hai.

## 4. Không xung đột chưa chắc đúng

Git so từng **dòng chữ**, không hiểu code. Một bên đổi tên hàm, bên kia thêm file mới gọi tên cũ: không dòng nào trùng, Git ghép êm, chương trình hỏng. Vì vậy sau **mọi** lần gộp đều phải chạy test.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, tự tạo repo trong thư mục tạm. Dòng bắt đầu bằng `$` là lệnh.

## Ví dụ mẫu (I Do): kết hợp cả hai bên

`demo.sh`: `main` đổi tên món thành `trà đào`, nhánh `raise-price` tăng giá lên 35000. Cùng một dòng.

```text
$ git merge raise-price
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git status --short
UU menu.txt
$ cat menu.txt
<<<<<<< HEAD
trà đào 30000
=======
trà 35000
>>>>>>> raise-price
bánh 45000
$ git diff --check
$ git add menu.txt
$ git commit -q --no-edit
$ git log --graph --format=%s
*   Merge branch 'raise-price'
|\  
| * Raise tea price
* | Rename tea
|/  
* Add menu
$ cat menu.txt
trà đào 35000
bánh 45000
```

- `main` muốn đổi **tên**, nhánh muốn đổi **giá**. Hai ý không loại trừ nhau, nên dòng đúng là `trà đào 35000`. Chọn trọn một bên là làm mất việc của bên kia.
- Dòng `bánh 45000` nằm ngoài các dấu: không ai đụng độ ở đó.
- Giữa `cat` và `git diff --check`, ta mở file và sửa bằng tay. `git diff --check` không in gì nghĩa là không còn sót dấu.
- `git commit` không cần `-m`: Git đã soạn sẵn thông điệp gộp.

## Ví dụ mẫu, tiếp: dừng lại

`abort.sh`:

```text
$ git merge -q raise-price
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git merge --abort
$ git status --short
$ cat menu.txt
trà 25000
```

Thư mục sạch, file về nội dung của `main`. Không mất gì cả hai bên.

## Cùng làm (We Do): giờ mở cửa

`main` sửa giờ mở cửa thành 7h, nhánh `weekend` sửa giờ đóng cửa thành 21h, trên hai dòng **liền nhau**. Git báo xung đột dù khác dòng, vì chúng sát nhau quá. File đang là:

```
<<<<<<< HEAD
Mở cửa 7h
Đóng cửa 22h
=======
Mở cửa 8h
Đóng cửa 21h
>>>>>>> weekend
```

Hãy viết nội dung đúng (2 dòng), rồi điền lệnh:

```bash
git ____ hours.txt
git ____ --no-edit
```

Gợi ý: so với bản gốc `8h` và `22h`, mỗi bên đã đổi điều gì?

Đáp án: `Mở cửa 7h`, `Đóng cửa 21h`; `add`, `commit`. Kết quả (`we_do.sh`):

```text
$ git merge -q weekend
Auto-merging hours.txt
CONFLICT (content): Merge conflict in hours.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git add hours.txt
$ git commit -q --no-edit
$ git log --format=%s -1
Merge branch 'weekend'
$ cat hours.txt
Mở cửa 7h
Đóng cửa 21h
```

## Tự làm (You Do)

1. Tạo xung đột trên một dòng ghi chú, rồi lấy **trọn** bản của nhánh được gộp vào mà không mở trình soạn thảo. So với `you_do.sh`:

```text
$ git merge -q theirs-wins
Auto-merging notes.txt
CONFLICT (content): Merge conflict in notes.txt
Automatic merge failed; fix conflicts and then commit the result.
$ git checkout --theirs notes.txt
Updated 1 path from the index
$ cat notes.txt
bản mới của nhánh
$ git add notes.txt
$ git commit -q --no-edit
$ git status --short
```

Lấy bản của nhánh đang đứng thì dùng `--ours`. Hai lệnh này lấy cả file, bỏ hẳn bên còn lại.

2. Cố ý tạo xung đột rồi `git merge --abort`. Kiểm tra bằng `git status` và `git log`.
3. Trình soạn thảo của bạn (ví dụ VS Code) có nút chọn từng bên. Thử lại câu 1 bằng nút đó, và xem file có còn dấu nào không.

# Lỗi hay gặp

## 1. Commit khi còn sót dấu

`leftover.sh`: vội `git add` mà chưa sửa file.

```text
$ git diff --check
price.py:1: leftover conflict marker
price.py:3: leftover conflict marker
price.py:5: leftover conflict marker
$ git add price.py
$ git commit -q --no-edit
$ python3 price.py
SyntaxError: invalid syntax
```

Vì sao: với Git, `git add` nghĩa là "tôi đã xử lý xong", nó không kiểm tra nội dung. Cách sửa: `git diff --check` trước khi `add`, và luôn chạy chương trình.

## 2. Gộp êm nhưng chương trình hỏng

`semantic.sh`: một bên đổi tên hàm `tax` thành `vat`, bên kia thêm `report.py` dùng `tax`.

```text
$ git merge -q --no-edit rename
$ git status --short
$ python3 report.py
ImportError: cannot import name 'tax' from 'tax' (tax.py)
```

Không có xung đột nào được báo. Cách sửa: chạy test sau mỗi lần gộp. Đó là một lý do các nhóm cho máy tự chạy test trên mỗi pull request.

## 3. Chọn bừa cho hết lỗi

Bấm "lấy bản của tôi" cho mọi file là xóa việc của người khác, và không ai được báo. Cách sửa: đọc `git log` của phía kia để hiểu ý định, không rõ thì hỏi.

# Tóm tắt

- Trên `=======` là nhánh đang đứng, dưới là nhánh gộp vào.
- Sửa thành nội dung đúng, xóa dấu, chạy thử, `add`, `commit`.
- `git merge --abort` quay về trước khi gộp.
- Không xung đột chưa chắc đúng; luôn chạy test.

Bài tiếp theo: `011-fetch-and-pull` — làm việc với repo trên máy chủ.
