---
title: "Git hook: kiểm tra trước khi commit rời máy"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L1-junior/007-gitignore-and-secrets
  - tracks/git/core/L1-junior/012-commit-messages
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/githooks
  - https://git-scm.com/docs/git-config
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết hook `pre-commit` chặn bí mật và code sai cú pháp.
2. Kiểm tra đúng nội dung **đã stage**, không phải file trong thư mục.
3. Chia sẻ hook cho cả nhóm bằng `core.hooksPath`.
4. Nêu vì sao hook trên máy cá nhân không phải là hàng rào bảo mật.

# Giải thích

Bài 007 dặn đừng commit `.env`, bài 012 dặn viết thông điệp đúng mẫu. Dặn thì có lúc quên. **Git hook** là script mà Git tự chạy ở những thời điểm nhất định. Script thoát với mã khác 0 thì Git dừng việc đang làm.

| Hook | Chạy khi | Hay dùng để |
|---|---|---|
| `pre-commit` | Trước khi tạo commit | Lint, tìm bí mật |
| `commit-msg` | Sau khi gõ thông điệp | Kiểm tra mẫu thông điệp |
| `pre-push` | Trước khi đẩy lên | Chạy test, chặn đẩy vào `main` |

## Hook nằm ở đâu

Mặc định, Git tìm hook trong `.git/hooks`. Thư mục `.git` không được commit, nên người khác không nhận được. Đặt hook vào một thư mục thường như `.githooks`, commit nó, rồi mỗi người bật một lần:

```bash
git config core.hooksPath .githooks
```

Git cố ý không tự bật hook sau khi clone. Nếu tự bật thì clone một repo lạ cũng đủ để chạy code của người lạ.

## Thứ sắp commit không phải thứ bạn đang nhìn

`git add` chụp nội dung file lúc đó. Bạn sửa tiếp thì thư mục và **vùng stage** khác nhau. Hook phải đọc bản trong vùng stage: `git show ":app.py"`.

# Ví dụ

Mỗi script nạp `repo.inc`: tạo thư mục tạm, cố định ngày giờ, và bỏ qua cấu hình Git của máy bạn. Vì vậy chạy thử không ảnh hưởng repo nào.

## Ví dụ mẫu (I Do)

`pre-commit`:

```bash
#!/usr/bin/env bash
# Check what is staged, not what is in the working folder.
set -euo pipefail

status=0
while IFS= read -r -d '' file; do
    content="$(git show ":$file" | tr -d '\0')"
    if grep -qE 'AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----' <<< "$content"; then
        echo "pre-commit: $file looks like it contains a secret"
        status=1
    fi
    if [[ "$file" == *.py ]] && ! python3 -c 'import ast, sys; ast.parse(sys.stdin.read())' <<< "$content" 2> /dev/null; then
        echo "pre-commit: $file is not valid Python"
        status=1
    fi
done < <(git diff --cached --name-only --diff-filter=ACMR -z)
exit "$status"
```

- `--diff-filter=ACMR` bỏ qua file bị xóa. Không có nó thì `git show` báo lỗi khi bạn xóa file.
- `-z` và `read -d ''` tách tên file bằng ký tự rỗng, nên tên có dấu cách vẫn đúng.
- Mọi lỗi được in ra rồi mới thoát, để sửa một lượt.

`commit-msg` nhận đường dẫn tới file chứa thông điệp:

```bash
#!/usr/bin/env bash
# $1 is the file that holds the message.
first="$(head -n 1 "$1")"
if ! grep -qE '^(feat|fix|docs|test|chore|refactor)(\([a-z-]+\))?: .+' <<< "$first"; then
    echo "commit-msg: expected 'type: summary', got '$first'"
    exit 1
fi
if (( ${#first} > 72 )); then
    echo "commit-msg: the first line has ${#first} characters, the limit is 72"
    exit 1
fi
```

`install.inc` chép hai hook vào repo thử và bật chúng:

```bash
# Copy the hooks into the repository and tell Git where they are.
mkdir -p .githooks
cp "$here/pre-commit" "$here/commit-msg" .githooks/
git config core.hooksPath .githooks
```

`demo.sh` thử bốn commit:

```bash
source ./repo.inc
git init -q shop && cd shop
source "$here/install.inc"

echo 'print("hello")' > app.py
git add . && git commit -q -m "feat: say hello" && echo "1. accepted"

echo 'KEY = "AKIAIOSFODNN7EXAMPLE"' > settings.py
git add settings.py
git commit -m "feat: add settings" || echo "2. refused"
git reset -q && rm settings.py

echo 'print("hello' > app.py
git commit -am "fix: message" || echo "3. refused"
git restore app.py

git commit --allow-empty -m "stuff" || echo "4. refused"
git log --oneline --format='%s'
```

```
1. accepted
pre-commit: settings.py looks like it contains a secret
2. refused
pre-commit: app.py is not valid Python
3. refused
commit-msg: expected 'type: summary', got 'stuff'
4. refused
feat: say hello
```

### Vùng stage và thư mục

`staged.sh` stage một bản sai rồi sửa lại trong thư mục mà quên `git add`:

```
working folder is fine, the staged version is not:
pre-commit: app.py is not valid Python
```

Hook kiểm tra file trong thư mục sẽ cho qua, và commit chứa bản hỏng.

## Cùng làm (We Do): thêm một kiểm tra

Chặn file lớn hơn 1 MB. Điền chỗ trống để thêm vào vòng lặp của `pre-commit`:

```bash
size="$(git cat-file -s "____")"
if (( size > ____ )); then
    echo "pre-commit: $file is $size bytes"
    status=____
fi
```

Gợi ý: kích thước của file trong thư mục hay của bản đã stage? Vì sao không `exit 1` ngay tại đây?

Đáp án: `:$file`, `1048576`, `1`. Không thoát ngay để những file sau vẫn được kiểm tra.

## Tự làm (You Do)

1. Thêm loại `perf` vào danh sách cho phép của `commit-msg`, rồi thử cả thông điệp đúng và sai.
2. Viết `pre-push` chặn đẩy thẳng lên `main`. Git đưa vào stdin mỗi dòng `<ref cục bộ> <sha> <ref từ xa> <sha>`.
3. Hook `pre-commit` mất 40 giây vì chạy cả bộ test. Bạn chuyển phần nào đi đâu?

Lời giải bài 2 (`pre-push`):

```bash
#!/usr/bin/env bash
# Exercise 2: refuse a direct push to main. Git sends one line per ref on stdin.
while read -r _ _ remote_ref _; do
    if [[ "$remote_ref" == refs/heads/main ]]; then
        echo "pre-push: open a pull request instead of pushing to main"
        exit 1
    fi
done
```

`you_do.sh` thử nó với một máy chủ tạm:

```
pre-push: open a pull request instead of pushing to main
branch pushed
```

Lời giải bài 3: `pre-commit` chỉ giữ việc dưới vài giây trên file đã đổi. Test chuyển sang `pre-push` hoặc CI. Hook chậm khiến mọi người tập thói quen bỏ qua nó.

# Lỗi hay gặp

## 1. Coi hook là hàng rào bảo mật

`misconception_no_verify.sh`:

```bash
source ./repo.inc
git init -q shop && cd shop
source "$here/install.inc"
git add . && git commit -q -m "chore: add hooks"

echo 'KEY = "AKIAIOSFODNN7EXAMPLE"' > settings.py
git add settings.py
git commit -q --no-verify -m "anything" && echo "the secret is committed"

cd .. && git clone -q shop colleague && cd colleague
echo "hooksPath after clone: '$(git config core.hooksPath || true)'"
```

```
the secret is committed
hooksPath after clone: ''
```

Vì sao: `--no-verify` bỏ qua hook, và người mới clone chưa hề bật hook.

Sửa: hook để báo **sớm**. Hàng rào thật nằm ở máy chủ: CI bắt buộc và bảo vệ nhánh (bài 027), cùng tính năng quét bí mật của nền tảng.

## 2. Quên quyền thực thi

Git bỏ qua hook không có quyền chạy và chỉ in một dòng nhắc. Mọi commit đều qua.

Sửa: `chmod +x .githooks/pre-commit`, rồi commit. Git lưu quyền này.

## 3. Hook tự sửa file rồi không stage lại

Hook chạy formatter trên thư mục, nhưng commit vẫn chứa bản cũ.

Sửa: cho hook **báo lỗi** để người dùng tự sửa. Nếu muốn tự sửa, dùng công cụ quản lý hook như `pre-commit` hoặc `lefthook`, vì chúng xử lý trường hợp file mới stage một phần.

# Tóm tắt

- Hook là script Git chạy theo sự kiện; mã thoát khác 0 thì dừng.
- Kiểm tra bản trong vùng stage bằng `git show ":file"`.
- Chia sẻ qua `.githooks` và `core.hooksPath`; mỗi người phải tự bật.
- Giữ `pre-commit` nhanh.
- Hook bỏ qua được, nên luật bắt buộc phải nằm ở máy chủ.

Bài tiếp theo: `026-worktree`, làm nhiều nhánh cùng lúc trong nhiều thư mục.
