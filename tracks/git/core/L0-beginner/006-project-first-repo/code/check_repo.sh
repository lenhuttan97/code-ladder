#!/usr/bin/env bash
# Check a first repository. Usage: bash check_repo.sh <folder>
set -uo pipefail
cd "${1:-.}" || exit 1
missing=0

check() {
    if eval "$2"; then echo "đạt   $1"; else echo "thiếu $1"; missing=1; fi
}

check "thư mục là một repo Git" "git rev-parse --git-dir >/dev/null 2>&1"
check "có README.md và đã commit" "git cat-file -e HEAD:README.md 2>/dev/null"
check "có ít nhất 5 commit" "[[ \$(git rev-list --count HEAD 2>/dev/null || echo 0) -ge 5 ]]"
check "không có hai thông điệp trùng nhau" "[[ -z \$(git log --format=%s 2>/dev/null | sort | uniq -d) ]]"
check "mọi thay đổi đã được commit" "[[ -z \$(git status --porcelain 2>&1) ]]"
check "đã đẩy hết lên origin" "[[ \$(git rev-parse HEAD 2>/dev/null) == \$(git rev-parse '@{upstream}' 2>/dev/null) ]]"
exit "$missing"
