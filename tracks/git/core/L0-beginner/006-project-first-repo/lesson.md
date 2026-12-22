---
title: "Mini-project: repo đầu tiên"
track: git/core
level: L0
prereqs:
  - tracks/git/core/L0-beginner/002-install-and-first-commit
  - tracks/git/core/L0-beginner/003-history-and-diff
  - tracks/git/core/L0-beginner/004-undo-basics
  - tracks/git/core/L0-beginner/005-github-push-clone
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes  # README hiện ở trang repo, nên có gì
  - https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories
  - https://git-scm.com/docs/git-commit  # -a tự add file đang được theo dõi
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đưa một bài tập của mình lên GitHub với ít nhất năm commit rõ nghĩa.
- Viết README trả lời ba câu: đây là gì, chạy thế nào, ví dụ ra sao.
- Chia một bài tập thành các bước đủ nhỏ để commit.
- Tự kiểm tra repo bằng `check_repo.sh`.

# Giải thích

Bài này ghép lại những gì bạn đã học: commit (002), đọc lịch sử (003), sửa sai (004) và push (005). Chỉ có hai điều mới.

## 1. README

`README.md` là file đầu tiên người khác đọc; GitHub hiện nó ngay ở trang chủ của repo. Với bài tập nhỏ, ba phần là đủ:

1. Tên và một câu: chương trình làm gì.
2. Cách chạy: đúng lệnh cần gõ.
3. Một ví dụ: gõ gì, ra gì.

Đuôi `.md` là **Markdown**, chữ thường có vài ký hiệu: `# ` ở đầu dòng là tiêu đề, `- ` là gạch đầu dòng.

## 2. `git commit -am`

`-a` tự `add` mọi file **đang được theo dõi** rồi commit, đỡ một lệnh. File mới tạo thì nó bỏ qua, vẫn phải `git add` lần đầu.

## Yêu cầu của project

- [ ] Là một bài tập của bạn: Python, Java, JavaScript, SQL hay ghi chú học tập đều được.
- [ ] Có `README.md` với ba phần ở trên.
- [ ] Ít nhất năm commit, mỗi commit một việc, ghi chú nói đổi gì.
- [ ] Không có mật khẩu hay khóa riêng trong repo.
- [ ] Đã push hết; `git status` nói `up to date` và `working tree clean`.

# Ví dụ

## Ví dụ mẫu (I Do): chương trình đổi nhiệt độ

`demo.sh` làm từ đầu đến cuối với một chương trình Python hai dòng. Bạn chưa học Python vẫn theo được, vì ta chỉ để ý các bước lưu.

**Chia việc trước.** Tôi viết ra giấy: đổi một số cố định; cho người dùng nhập; thêm lời nhắc; viết README; thêm cách chạy. Mỗi việc làm xong thì chương trình vẫn chạy được, nên mỗi việc là một commit.

```text
# ghi doi.py: c = 30 | print(c * 9 / 5 + 32)
$ git add doi.py
$ git commit -q -m 'Convert 30 C to F'
# ghi doi.py: c = float(input()) | print(c * 9 / 5 + 32)
$ git commit -q -am 'Read the temperature from the user'
```

File mới nên lần đầu cần `git add`; lần sau `-am` là đủ. Ba việc còn lại làm tương tự. Trước khi push, tôi đọc lại lịch sử như một người lạ:

```text
$ git log --oneline
a5d292f Explain how to run the program
5e82faa Add README
16d9112 Ask for the temperature in Vietnamese
4214348 Read the temperature from the user
0da3ff9 Convert 30 C to F
```

Chỉ đọc năm dòng này cũng kể lại được chương trình lớn lên thế nào. Rồi tôi tạo repo trống trên GitHub, nối và đẩy (ở đây `../github.git` đóng vai GitHub):

```text
$ git remote add origin ../github.git
$ git push -q -u origin main
```

Cuối cùng là kiểm tra. `check_repo.sh` nhận vào thư mục repo và xem từng yêu cầu đếm được:

```text
$ bash check_repo.sh .
đạt   thư mục là một repo Git
đạt   có README.md và đã commit
đạt   có ít nhất 5 commit
đạt   không có hai thông điệp trùng nhau
đạt   mọi thay đổi đã được commit
đạt   đã đẩy hết lên origin
```

Nó không đọc được ghi chú có nghĩa hay không, việc đó bạn tự chấm.

## Cùng làm (We Do): cứu một repo làm vội

Bạn của bạn chạy `check_repo.sh` và nhận được (`unfinished.sh`):

```text
$ bash check_repo.sh .
đạt   thư mục là một repo Git
thiếu có README.md và đã commit
thiếu có ít nhất 5 commit
thiếu không có hai thông điệp trùng nhau
thiếu mọi thay đổi đã được commit
thiếu đã đẩy hết lên origin
```

Lịch sử của repo đó có hai commit, cả hai tên `update`. File `README.md` có trong thư mục nhưng chưa commit. Điền cách sửa cho từng dòng:

1. README: `git ____ README.md` rồi `git commit -m "____"`.
2. Hai ghi chú trùng nhau, chưa push: sửa được ghi chú của commit ____ bằng `git commit ____ -m "…"`.
3. Chưa đủ năm commit: ____
4. Chưa lên origin: ____, rồi ____.

Gợi ý: làm (2) **trước** (1). Vì sao?

Đáp án: (1) `add`; "Add README". (2) cuối; `--amend`. Phải làm trước, vì sau khi commit README thì commit `update` không còn là commit cuối nữa. (3) Làm tiếp chương trình theo từng bước nhỏ, đừng tạo commit rỗng cho đủ số. (4) `git remote add origin <địa chỉ>`, `git push -u origin main`.

## Tự làm (You Do)

1. **Chọn bài tập** và viết ra giấy ít nhất năm bước nhỏ trước khi gõ lệnh nào.
2. **Làm project** theo năm yêu cầu ở trên. Trước mỗi commit, gõ `git diff --staged` và đọc.
3. **Tự kiểm tra** bằng cách chạy, với đường dẫn tới repo của bạn:

   ```bash
   bash check_repo.sh ~/bai-tap/doi-nhiet-do
   ```

4. **Nhờ người khác đọc.** Đưa địa chỉ repo cho một người, xem họ chạy được chương trình mà không hỏi bạn không. Họ hỏi gì thì bổ sung vào README, commit và push.

Nếu bạn đã viết xong bài tập từ trước: đừng chép cả vào một commit. Đưa vào từng phần theo thứ tự bạn đã viết.

# Lỗi hay gặp

## 1. `-am` bỏ sót file mới

`git commit -am "Add README"` khi README vừa tạo: Git báo không có gì để commit, hoặc commit thiếu README nếu có file khác đã sửa. Vì sao: `-a` chỉ lấy file đang được theo dõi. Cách sửa: `git add README.md` rồi commit.

## 2. Một commit khổng lồ

Làm xong hết mới commit một lần "Finish project". Lịch sử không kể được gì, và không quay lại từng bước được. Cách sửa cho lần sau: xong một dòng trong danh sách bước là commit ngay.

## 3. Repo nằm trong repo

Chạy `git init` ở thư mục mẹ chứa mọi bài tập, rồi lại `git init` trong từng bài. Git bên ngoài không theo dõi được nội dung của repo bên trong. Cách sửa: mỗi dự án một repo, và `git init` ở đúng thư mục dự án.

## 4. README nói mà không chạy được

"Chạy file chính" thì người lạ không biết file nào. Cách sửa: chép nguyên lệnh bạn vừa gõ, ví dụ `python3 doi.py`.

# Tóm tắt

- Chia việc ra giấy trước; mỗi việc nhỏ, chạy được, là một commit.
- README trả lời: đây là gì, chạy thế nào, ví dụ ra sao.
- `git commit -am` tiện cho file đã theo dõi; file mới vẫn cần `git add`.
- Trước khi push: `git log --oneline`, `git status`.

Bài tiếp theo: `007-gitignore-and-secrets` — những file không nên đưa lên GitHub.
