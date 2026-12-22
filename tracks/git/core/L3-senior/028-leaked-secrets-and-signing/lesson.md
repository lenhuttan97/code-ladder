---
title: "Lộ bí mật và ký commit: thu hồi trước, dọn sau"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L1-junior/007-gitignore-and-secrets
  - tracks/git/core/L2-mid/017-interactive-rebase
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
  - https://github.com/newren/git-filter-repo
  - https://git-scm.com/docs/gitformat-signature
  - https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Xử lý một khóa bị lộ theo đúng thứ tự: thu hồi, kiểm tra, rồi mới dọn lịch sử.
2. Chứng minh rằng xóa file ở commit mới không xóa được bí mật.
3. Viết lại lịch sử bằng `git filter-repo` và nêu những nơi bí mật vẫn còn.
4. Ký commit bằng khóa SSH và kiểm tra chữ ký.

# Giải thích

## Vì sao phải thu hồi trước

Bí mật đã đẩy lên thì coi như **đã bị đọc**. Có những chương trình quét repo công khai liên tục. Repo riêng tư cũng có bản clone trên nhiều máy và trong log của CI. Dọn lịch sử không lấy lại được bản sao nào.

Thứ tự đúng:

1. **Thu hồi** khóa ở nơi cấp, tạo khóa mới.
2. **Kiểm tra** log truy cập: khóa đã bị dùng chưa, để làm gì?
3. Báo cho người phụ trách.
4. Dọn lịch sử, **nếu còn cần**. Tài liệu GitHub nói rõ: khóa đã thu hồi thì thường không cần viết lại lịch sử.
5. Chặn lần sau: hook, quét ở máy chủ.

Viết lại lịch sử thật sự cần khi thứ bị lộ **không thu hồi được**, như dữ liệu cá nhân của khách.

## Tên tác giả là do người viết tự khai

`git config user.name` nhận mọi giá trị. Ai cũng tạo được commit mang tên sếp bạn. **Chữ ký** gắn commit với một khóa mà chỉ chủ nhân có. Git ký được bằng GPG hoặc bằng khóa SSH, thứ bạn thường đã có sẵn.

# Ví dụ

Mỗi script nạp `repo.inc`: tạo thư mục tạm, cố định ngày giờ, và bỏ qua cấu hình Git của máy bạn. Vì vậy chạy thử không ảnh hưởng repo nào.

## Ví dụ mẫu (I Do)

### Xóa file là chưa đủ

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
commit .env "API_KEY=s3cret-123" "Add settings"
git rm -q .env && git commit -q -m "Remove .env"

echo "files now: $(ls -A | grep -v '^.git$')"
echo "still in history: $(git log --all -p --format= -S's3cret-123' -- .env | grep '^+API_KEY')"
```

```
files now: app.txt
still in history: +API_KEY=s3cret-123
```

`-S` tìm commit làm thay đổi số lần xuất hiện của một chuỗi. Bất kỳ ai clone repo đều chạy được lệnh này.

### Viết lại lịch sử

`rewrite.sh` dùng `git-filter-repo`, công cụ mà tài liệu Git khuyên dùng thay cho `filter-branch`:

```bash
REAL_UV_CACHE="$(uv cache dir)"
source ./repo.inc
export REAL_UV_CACHE
git init -q --bare server.git
git clone -q server.git shop 2> /dev/null && cd shop
commit app.txt "v1" "Start"
commit .env "API_KEY=s3cret-123" "Add settings"
commit app.txt "v2" "Second version"
git push -q origin main
git clone -q ../server.git ../colleague

found() { git -C "$1" log --all --oneline -S's3cret-123' | wc -l; }
echo "commits with the secret, before: $(found .)"
UV_CACHE_DIR="$REAL_UV_CACHE" uv tool run -q git-filter-repo==2.47.0 --force --invert-paths --path .env > /dev/null 2>&1
echo "after, in this clone:            $(found .)"
git log --format='%s'

git push -q --force ../server.git main
echo "on the server:                   $(found ../server.git)"
echo "in a colleague's clone:          $(found ../colleague)"
```

```
commits with the secret, before: 1
after, in this clone:            0
Second version
Start
on the server:                   0
in a colleague's clone:          1
```

- Mọi commit từ chỗ bị sửa trở đi có **mã mới**. Đồng nghiệp phải clone lại; ai gộp nhánh cũ vào sẽ mang bí mật trở về.
- Bản clone của đồng nghiệp vẫn còn bí mật.
- Trên GitHub, commit cũ còn có thể xem qua mã của nó và qua pull request cũ. Muốn xóa hẳn phải liên hệ hỗ trợ.
- Đây là thao tác không quay lại được, và cần force push. Sao lưu repo và báo cả nhóm trước khi làm.

### Ký bằng khóa SSH

`signing.sh`:

```bash
source ./repo.inc
ssh-keygen -q -t ed25519 -N "" -C lan@example.com -f "$work/signing_key"
echo "lan@example.com $(cat "$work/signing_key.pub")" > "$work/allowed_signers"

git config --global gpg.format ssh
git config --global user.signingKey "$work/signing_key.pub"
git config --global gpg.ssh.allowedSignersFile "$work/allowed_signers"

git init -q shop && cd shop
commit app.txt "v1" "Not signed"
echo "v2" >> app.txt && git commit -q -S -am "Signed by Lan"
GIT_AUTHOR_NAME=Boss GIT_COMMITTER_NAME=Boss git commit -q --allow-empty -m "Looks like the boss"

git log --format='%G? | %an | %s'
git verify-commit HEAD~1 2>&1 | cut -d' ' -f1-6
```

```
N | Boss | Looks like the boss
G | Lan | Signed by Lan
N | Lan | Not signed
Good "git" signature for lan@example.com with
```

`%G?` cho `G` khi chữ ký tốt, `N` khi không có. Dòng "Looks like the boss" mang tên Boss nhưng không có chữ ký. Muốn ký mọi commit thì đặt `commit.gpgSign true`. Trên GitHub, thêm khóa công khai ở mục **Signing keys** để thấy nhãn Verified.

Chữ ký chứng minh **ai** ký, không chứng minh code đúng.

## Cùng làm (We Do): quét mọi phiên bản

Tìm bí mật trong **lịch sử**, không chỉ trong file hiện tại. Điền chỗ trống:

```python
log = subprocess.run(
    ["git", "-C", repository, "log", "____", "-p", "--format=commit %h", "--unified=0"], ...
).stdout
for line in log.splitlines():
    if line.startswith("commit "):
        commit = line.removeprefix("commit ")
    elif line.startswith("+++ b/"):
        path = ____
    elif line.startswith("____"):
        findings += [...]
```

Gợi ý: nhánh chưa gộp có thể chứa bí mật không? Trong một diff, dòng nào là nội dung được thêm vào?

Đáp án (`find_secrets.py`):

```python
"""Look for well-known secret shapes in every version of every file."""
import re
import subprocess
import sys

PATTERNS = {
    "AWS access key": r"AKIA[0-9A-Z]{16}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "password in URL": r"\w+://[^/\s:]+:[^@\s]{4,}@",
}


def scan(repository="."):
    log = subprocess.run(
        ["git", "-C", repository, "log", "--all", "-p", "--format=commit %h", "--unified=0"],
        capture_output=True, text=True, errors="replace", check=True,
    ).stdout
    commit, path, findings = "", "", []
    for line in log.splitlines():
        if line.startswith("commit "):
            commit = line.removeprefix("commit ")
        elif line.startswith("+++ b/"):
            path = line.removeprefix("+++ b/")
        elif line.startswith("+"):
            findings += [(commit, path, name) for name, pattern in PATTERNS.items() if re.search(pattern, line)]
    return findings


if __name__ == "__main__" and len(sys.argv) > 1:
    findings = scan(sys.argv[1])
    for commit, path, name in findings:
        print(f"{path}: {name}")
    sys.exit(1 if findings else 0)
```

`scan_demo.sh` thử trên repo có một khóa đã "xóa":

```
clean
deploy.sh: AWS access key
db.py: password in URL
exit code 1
```

Khóa trong `deploy.sh` vẫn bị tìm thấy dù file không còn. Công cụ chuyên dụng như Gitleaks có hàng trăm mẫu; bản nhỏ này để hiểu cách chúng làm.

## Tự làm (You Do)

1. Bạn vừa commit `.env`, **chưa push**. Xóa hẳn khỏi máy bằng `reset`, `reflog expire` và `gc`. Vì sao chỉ `reset` là chưa đủ?
2. Sắp việc cho tình huống: khóa thanh toán thật nằm trong repo công khai từ hôm qua. Viết năm bước, kèm người làm.
3. Bật ký commit trên máy bạn cho một repo thử, rồi kiểm tra bằng `git log --show-signature`.

Lời giải bài 1 (`you_do.sh`):

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
commit .env "KEY=s3cret" "Add settings"
echo "found in $(git log --all --oneline -S's3cret' | wc -l) commit"
git reset -q --hard HEAD~1
echo "after reset, still readable: $(git show 'HEAD@{1}:.env')"
git reflog expire --expire=now --all && git gc -q --prune=now
git show 'HEAD@{1}:.env' 2> /dev/null || echo "gone from this clone"
```

```
found in 1 commit
after reset, still readable: KEY=s3cret
gone from this clone
```

`reflog` vẫn giữ đường tới commit cũ (bài 019). Lưu ý lệnh này xóa luôn mọi commit bị bỏ khác, nên bạn mất khả năng cứu chúng.

Lời giải bài 2: thu hồi khóa ngay; xem log giao dịch từ hôm qua; báo người phụ trách bảo mật và bên thanh toán; đưa khóa mới vào kho bí mật; dọn repo và thêm quét tự động. Không bắt đầu bằng việc xóa file.

# Lỗi hay gặp

## 1. Dọn lịch sử trước, thu hồi sau

Trong lúc bạn loay hoay với `filter-repo`, khóa vẫn dùng được.

Sửa: thu hồi mất một phút. Làm trước.

## 2. Đổi repo từ công khai sang riêng tư rồi coi là xong

Fork, clone, bộ nhớ đệm và công cụ quét đã có bản sao.

Sửa: vẫn phải thu hồi.

## 3. Bắt buộc ký commit nhưng ai cũng ký bằng một khóa chung

Khóa chung thì không biết ai ký, và khi lộ phải thay cho tất cả.

Sửa: mỗi người một khóa, giữ khóa riêng trên máy của mình hoặc trong khóa phần cứng.

# Tóm tắt

- Bí mật đã push là bí mật đã lộ: thu hồi trước tiên.
- Xóa ở commit mới không xóa khỏi lịch sử.
- `git filter-repo` viết lại lịch sử, nhưng clone, fork và bộ nhớ đệm vẫn còn.
- Quét cả lịch sử và mọi nhánh.
- Tên tác giả tự khai; chữ ký mới gắn với một khóa.

Bài tiếp theo: `029-large-repos`, khi clone mất cả buổi.
