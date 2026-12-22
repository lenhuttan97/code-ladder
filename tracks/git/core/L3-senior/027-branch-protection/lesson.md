---
title: "Bảo vệ nhánh: luật nằm ở máy chủ"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L2-mid/022-github-actions-intro
  - tracks/git/core/L3-senior/024-branching-strategies
  - tracks/git/core/L3-senior/025-hooks
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
  - https://docs.github.com/en/rest/repos/rules
  - https://git-scm.com/docs/githooks
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn bộ luật tối thiểu cho nhánh chính và nói mỗi luật chặn điều gì.
2. Giải thích vì sao luật ở máy chủ không bỏ qua được như hook cá nhân.
3. Đọc một ruleset của GitHub và tìm ra lỗ hổng.
4. Giải thích vì sao hai pull request đều xanh vẫn làm `main` đỏ.

# Giải thích

Bài 025 kết luận: hook cá nhân bỏ qua được. Luật bắt buộc phải chạy ở nơi mọi người đều đi qua, là máy chủ Git.

GitHub có **branch protection rule** và **ruleset**. Ruleset là cách mới hơn: xem được dưới dạng file, và nhiều bộ luật áp dụng chồng lên nhau được.

## Bộ luật tối thiểu cho `main`

| Luật | Chặn điều gì |
|---|---|
| Cấm xóa, cấm force push | Mất hoặc viết lại lịch sử chung |
| Bắt buộc pull request và 1 người duyệt | Thay đổi không ai khác nhìn thấy |
| Hủy duyệt cũ khi có commit mới | Duyệt xong rồi chèn thêm code |
| Bắt buộc check `test` đạt | Code hỏng vào `main` |
| Bắt buộc nhánh cập nhật với `main` | Hai thay đổi đúng riêng lẻ, sai khi gộp |

Luật cuối làm nhóm đông phải cập nhật nhánh liên tục. **Merge queue** giải quyết: GitHub xếp hàng các pull request và chạy test trên kết quả gộp thật.

## Ai được miễn?

Danh sách bypass nên trống hoặc rất ngắn. Lúc sự cố, nếu buộc phải bỏ qua thì dùng một tài khoản có ghi log.

# Ví dụ

Mỗi script nạp `repo.inc`: tạo thư mục tạm, cố định ngày giờ, và bỏ qua cấu hình Git của máy bạn. Vì vậy chạy thử không ảnh hưởng repo nào.

## Ví dụ mẫu (I Do): tự dựng máy chủ có luật

GitHub không cho xem code bên trong, nên ta mô phỏng bằng hook `pre-receive`. Hook này chạy **trên máy chủ** khi nhận push:

```bash
#!/usr/bin/env bash
# A tiny model of branch protection. It runs on the server, so nobody can skip it.
# stdin: one "<old> <new> <ref>" line per pushed branch.
set -euo pipefail
zero=0000000000000000000000000000000000000000

while read -r old new ref; do
    [[ "$ref" == refs/heads/main ]] || continue
    if [[ "$new" == "$zero" ]]; then
        echo "main cannot be deleted"
        exit 1
    fi
    [[ "$old" == "$zero" ]] && continue
    if ! git merge-base --is-ancestor "$old" "$new"; then
        echo "main cannot be force-pushed"
        exit 1
    fi
    reviewed="$(git log -1 --format='%(trailers:key=Reviewed-by,valueonly)' "$new")"
    author="$(git log -1 --format='%an' "$new")"
    if [[ -z "$reviewed" || "$reviewed" == "$author" ]]; then
        echo "main needs a review from someone else"
        exit 1
    fi
    if ! git show "$new:app.py" | python3 -c 'import ast, sys; ast.parse(sys.stdin.read())' 2> /dev/null; then
        echo "check 'syntax' failed on $(git log -1 --format=%h "$new")"
        exit 1
    fi
done
```

`server.inc` dựng máy chủ tạm và cài hook:

```bash
# A server with one protected branch, and a clone to work in.
git init -q --bare server.git
git clone -q server.git shop 2> /dev/null
cd shop
commit app.py 'print("v1")' "feat: start"
git push -q origin main
cp "$here/pre-receive" ../server.git/hooks/
push() { git push "$@" 2>&1 | grep -E '^remote: |new branch|->' | sed 's/ *$//' | head -1 || true; }
```

`demo.sh` thử sáu cách đẩy lên `main`:

```bash
source ./repo.inc
source "$here/server.inc"

commit app.py 'print("v2")' "feat: v2"
echo "1. $(push origin main)"

git commit -q --amend -m "feat: v2" -m "Reviewed-by: Lan"
echo "2. $(push origin main)"

git commit -q --amend -m "feat: v2" -m "Reviewed-by: Minh"
echo "3. $(push origin main | sed 's/.*main -> main/accepted/')"

git commit -q --amend -m "feat: rewritten" -m "Reviewed-by: Minh"
echo "4. $(push --force origin main)"

git reset -q --hard origin/main
commit app.py 'print("v3"' "feat: broken"
git commit -q --amend -m "feat: broken" -m "Reviewed-by: Minh"
echo "5. $(push origin main | sed -E 's/on [0-9a-f]+/on <commit>/')"
echo "6. $(push origin --delete main)"
```

```
1. remote: main needs a review from someone else
2. remote: main needs a review from someone else
3. accepted
4. remote: main cannot be force-pushed
5. remote: check 'syntax' failed on <commit>
6. remote: main cannot be deleted
```

Lần 2 bị chặn vì người duyệt trùng tác giả. Lần 5 đã được duyệt nhưng code sai cú pháp. `--no-verify` không giúp gì ở đây, vì hook không nằm trên máy người đẩy.

Mô phỏng này tin vào dòng `Reviewed-by` do chính người đẩy viết ra. GitHub thì ghi nhận người duyệt bằng tài khoản đã đăng nhập.

### Xanh riêng, đỏ chung

`semantic_conflict.sh`: một nhánh đổi tên hàm `price` thành `get_price`. Nhánh kia, tách từ cùng điểm, viết code mới gọi `price`:

```
rename-function alone: green
add-total alone: green
both on main, no text conflict: red
```

Git không báo xung đột, vì hai nhánh sửa hai file khác nhau. Chỉ chạy test trên **kết quả gộp** mới thấy lỗi. Đó là lý do có luật "nhánh phải cập nhật" và merge queue.

### Ruleset của GitHub

`ruleset.json` thể hiện bảng ở trên:

```json
{
  "name": "protect-main",
  "target": "branch",
  "enforcement": "active",
  "conditions": { "ref_name": { "include": ["~DEFAULT_BRANCH"], "exclude": [] } },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    {
      "type": "pull_request",
      "parameters": {
        "required_approving_review_count": 1,
        "dismiss_stale_reviews_on_push": true,
        "require_code_owner_review": true,
        "require_last_push_approval": true,
        "required_review_thread_resolution": true
      }
    },
    {
      "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": true,
        "required_status_checks": [{ "context": "test" }]
      }
    }
  ]
}
```

Áp dụng bằng giao diện (Settings → Rules → Rulesets → Import), hoặc bằng lệnh sau. Lệnh này cần quyền quản trị repo và **không chạy** trong bài:

```bash
gh api repos/OWNER/REPO/rulesets --method POST --input ruleset.json
```

`context` phải trùng **tên job** trong workflow. Sai tên thì mọi pull request chờ mãi một check không bao giờ tới.

## Cùng làm (We Do): đọc ruleset thành lời

Điền chỗ trống trong hàm kiểm tra ruleset:

```python
rules = {rule["type"]: rule.get("parameters", {}) for rule in ruleset["rules"]}
if ruleset["enforcement"] != "____":
    lines.append("WARNING: not active, nothing is enforced")
if "____" not in rules:
    lines.append("WARNING: force push is allowed")
review = rules.get("pull_request")
if not review or review["____"] < 1:
    lines.append("WARNING: no review is required")
```

Gợi ý: tìm trong `ruleset.json` giá trị nói rằng bộ luật đang có hiệu lực.

Đáp án (`explain_ruleset.py`):

```python
def explain(ruleset):
    rules = {rule["type"]: rule.get("parameters", {}) for rule in ruleset["rules"]}
    lines = []
    if ruleset["enforcement"] != "active":
        lines.append("WARNING: not active, nothing is enforced")
    if "deletion" not in rules:
        lines.append("WARNING: the branch can be deleted")
    if "non_fast_forward" not in rules:
        lines.append("WARNING: force push is allowed")
    review = rules.get("pull_request")
    if not review or review["required_approving_review_count"] < 1:
        lines.append("WARNING: no review is required")
    else:
        lines.append(f"reviews needed: {review['required_approving_review_count']}")
        if not review["dismiss_stale_reviews_on_push"]:
            lines.append("WARNING: an approval survives new commits")
    checks = rules.get("required_status_checks", {}).get("required_status_checks", [])
    lines.append("checks needed: " + ", ".join(c["context"] for c in checks) if checks
                 else "WARNING: no check is required")
    return lines
```

```
reviews needed: 1
checks needed: test
--- after a careless edit
WARNING: not active, nothing is enforced
reviews needed: 1
WARNING: no check is required
```

`evaluate` chỉ ghi lại ai **sẽ** vi phạm mà không chặn. Hợp để thử luật mới; để quên thì coi như không có luật.

## Tự làm (You Do)

1. Thêm vào `pre-receive` luật: commit phải theo mẫu `type: summary`.
2. Nhóm 2 người, một người đi nghỉ. Luật "1 người duyệt" chặn mọi việc. Bạn đề xuất gì mà không tắt luật?
3. Trên một repo thử của bạn, nhập `ruleset.json`, đổi `context` cho đúng tên job, rồi thử `git push origin main`.

Lời giải bài 2: nhờ người của nhóm khác làm người duyệt dự phòng, ghi vào `CODEOWNERS`. Tắt luật "tạm thời" thường thành vĩnh viễn.

Lời giải bài 3: máy chủ từ chối push, và thông báo liệt kê luật bị vi phạm.

# Lỗi hay gặp

## 1. Bắt buộc review nhưng không hủy duyệt cũ

Người duyệt đồng ý ở commit A. Tác giả đẩy thêm commit B rồi gộp. Không ai xem B.

Sửa: bật `dismiss_stale_reviews_on_push`, và `require_last_push_approval` để người đẩy cuối không tự duyệt.

## 2. Check chỉ chạy khi đổi một số file

Workflow có lọc `paths:` thì pull request sửa tài liệu không chạy job `test`, và check bắt buộc bị treo.

Sửa: để job luôn chạy, rồi bỏ qua các bước nặng bên trong nó khi không cần.

## 3. Bảo vệ `main` mà bỏ ngỏ workflow

Ai sửa được `.github/workflows` thì sửa được luôn job `test` thành `echo ok`.

Sửa: giao `.github/` cho một nhóm trong `CODEOWNERS` và bật `require_code_owner_review`.

# Tóm tắt

- Luật bắt buộc phải chạy ở máy chủ.
- Tối thiểu: cấm xóa và force push, cần người khác duyệt, cần test đạt.
- Hủy duyệt cũ khi có commit mới.
- Hai nhánh xanh có thể thành đỏ khi gộp; test trên kết quả gộp.
- Kiểm tra `enforcement` và tên check sau mỗi lần sửa luật.

Bài tiếp theo: `028-leaked-secrets-and-signing`, khi bí mật đã lọt ra ngoài.
