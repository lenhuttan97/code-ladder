---
title: ".gitignore và bí mật"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L0-beginner/005-github-push-clone
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/gitignore  # cú pháp mẫu, dấu !, thư mục
  - https://git-scm.com/docs/git-rm  # --cached
  - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết `.gitignore` để Git bỏ qua file sinh ra khi chạy.
- Kiểm tra vì sao một file bị bỏ qua.
- Ngừng theo dõi một file đã lỡ commit mà không xóa nó khỏi máy.
- Làm đúng thứ tự khi đã đưa khóa bí mật lên GitHub.

# Giải thích

Bài 005 đưa code lên GitHub. Nhưng không phải file nào trong thư mục cũng nên lên theo. Có hai nhóm cần để lại:

- **File sinh ra**: thư viện cài về (`node_modules/`, `.venv/`), kết quả biên dịch (`build/`), nhật ký (`*.log`). Máy nào cũng tạo lại được.
- **Bí mật**: mật khẩu, khóa API, thường nằm trong file `.env`. Ai đọc được repo là dùng được.

## 1. `.gitignore`

Đó là một file văn bản ở thư mục gốc, mỗi dòng một mẫu:

| Mẫu | Bỏ qua |
|---|---|
| `.env` | file hay thư mục tên `.env` ở mọi cấp |
| `build/` | thư mục `build` và mọi thứ bên trong |
| `*.log` | mọi file đuôi `.log` |
| `!keep.log` | ngoại lệ: **không** bỏ qua `keep.log` |
| `# chú thích` | dòng ghi chú |

File `.gitignore` thì commit như bình thường, để cả nhóm dùng chung quy tắc.

## 2. Chỉ có tác dụng với file chưa được theo dõi

`.gitignore` không đụng tới file đã commit. Muốn dừng theo dõi: `git rm --cached <file>` rồi commit. `--cached` nghĩa là bỏ khỏi Git nhưng **giữ lại trên máy**.

## 3. Đã commit thì vẫn nằm trong lịch sử

Xóa file ở commit mới không xóa nó khỏi các commit cũ. Ai có repo cũng xem lại được. Vì vậy, khi khóa đã lên GitHub, coi như nó **đã lộ**:

1. Vào nơi cấp khóa, **hủy** khóa đó và tạo khóa mới. Làm ngay, trước mọi việc khác.
2. Bỏ file khỏi Git, thêm vào `.gitignore`.
3. Nếu cần xóa khỏi lịch sử thì dùng công cụ riêng, và cả nhóm phải clone lại. Bước này không thay được bước 1.

## 4. `.env.example`

Người mới vào dự án cần biết phải điền những biến nào. Commit một file `.env.example` có tên biến, để trống giá trị.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, tự tạo repo trong thư mục tạm. Dòng bắt đầu bằng `$` là lệnh.

## Ví dụ mẫu (I Do): dọn danh sách file

`demo.sh`: thư mục có code, khóa API và kết quả biên dịch. Giữa hai lần `git status`, ta tạo `.gitignore` gồm ba dòng `.env`, `build/`, `*.log`, và một file `debug.log`.

```text
$ git status --short
?? .env
?? app.py
?? build/
$ git status --short
?? .gitignore
?? app.py
$ git check-ignore -v debug.log
.gitignore:3:*.log	debug.log
$ git ls-files
.gitignore
app.py
```

- Lần đầu, `.env` nằm ngay trong danh sách chờ `add`. Một lệnh `git add .` lúc này là đủ để lộ khóa.
- Lần sau chỉ còn hai file đáng commit.
- `git check-ignore -v` chỉ ra dòng nào trong `.gitignore` khiến file bị bỏ qua. Dùng khi thấy thiếu file mà không hiểu vì sao.
- `git ls-files` liệt kê những gì Git đang theo dõi.

Viết `.gitignore` **trước** commit đầu tiên của dự án. GitHub có sẵn mẫu cho từng ngôn ngữ khi tạo repo.

## Ví dụ mẫu, tiếp: đã lỡ commit `.env`

`tracked.sh`: `.env` đã vào commit đầu. Sau đó ta mới thêm `.gitignore` và đổi khóa.

```text
$ git status --short
 M .env
?? .gitignore
$ git rm --cached .env
rm '.env'
$ git status --short
$ ls -A
.env
.git
.gitignore
$ git log --oneline --format=%s -- .env
Stop tracking .env
Add settings
$ git show HEAD~1:.env
API_KEY=abc123
```

- ` M .env`: dù có trong `.gitignore`, Git vẫn theo dõi vì file đã được commit.
- Sau `git rm --cached` và commit, `ls -A` cho thấy `.env` vẫn còn trên máy.
- Hai lệnh cuối là lời cảnh báo: khóa cũ `abc123` vẫn đọc được từ commit trước.

## Cùng làm (We Do): dự án web

Thư mục có `node_modules/`, `logs/`, `index.html`, `.env` và `.env.example`. Bỏ qua hai thư mục, bỏ qua mọi file bắt đầu bằng `.env`, nhưng giữ `.env.example`.

```
____
logs/
.env____
____.env.example
```

Gợi ý: ngoại lệ phải đứng **sau** quy tắc mà nó sửa.

Đáp án: `node_modules/`, `.env*`, `!.env.example`. Kết quả (`we_do.sh`):

```text
$ git status --short
?? .env.example
?? .gitignore
?? index.html
```

## Tự làm (You Do)

1. Viết `.gitignore` bỏ mọi file `.tmp` ở mọi cấp, bỏ mọi thứ trong `photos/` trừ `logo.png`. Các file: `a.tmp`, `drafts/b.tmp`, `drafts/keep.md`, `photos/x.jpg`, `photos/logo.png`. Kết quả mong đợi (`you_do.sh`):

```text
$ git status --short -uall
?? .gitignore
?? drafts/keep.md
?? photos/logo.png
```

2. Vì sao ở câu 1 phải viết `photos/*` chứ không phải `photos/`? Thử đổi rồi chạy lại.
3. Trong một dự án thật của bạn, chạy `git ls-files | grep -i env`. Có file nào không nên ở đó không?

# Lỗi hay gặp

## 1. Thêm vào `.gitignore` mà file vẫn hiện

Vì sao: file đã được theo dõi từ trước. Cách sửa: `git rm --cached <file>`, rồi commit. Với thư mục: `git rm -r --cached <thư mục>`.

## 2. Quên `--cached`

`git rm .env` xóa luôn file trên máy. Cách sửa: khi chưa commit, lấy lại bằng `git restore --staged .env` rồi `git restore .env`.

## 3. Ngoại lệ không có tác dụng

`photos/` rồi `!photos/logo.png` không giữ được logo: khi cả thư mục bị bỏ qua, Git không nhìn vào bên trong nữa. Cách sửa: bỏ qua nội dung, `photos/*`, rồi mới viết ngoại lệ.

## 4. Tưởng xóa commit mới là xong

Đẩy một commit "remove key" rồi yên tâm. Khóa vẫn nằm trong lịch sử, và có chương trình tự động quét GitHub để tìm khóa. Cách sửa: hủy khóa trước tiên.

# Tóm tắt

- `.gitignore`: file sinh ra và bí mật; viết trước commit đầu tiên.
- Chỉ ảnh hưởng file chưa theo dõi; đã lỡ thì `git rm --cached`.
- Ngoại lệ dùng `!` và đứng sau; bỏ nội dung `dir/*` thay vì `dir/`.
- Khóa đã lên GitHub là đã lộ: hủy khóa ngay.

Bài tiếp theo: `008-branches` — thử việc mới mà không đụng tới bản đang chạy.
