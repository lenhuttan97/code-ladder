---
title: "Mini-project: bộ quy tắc cho một repo nhóm"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L3-senior/024-branching-strategies
  - tracks/git/core/L3-senior/025-hooks
  - tracks/git/core/L3-senior/027-branch-protection
  - tracks/git/core/L3-senior/028-leaked-secrets-and-signing
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
  - https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
  - https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors
  - https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một repo mẫu có hook, CI, luật bảo vệ, người phụ trách và hướng dẫn đóng góp.
2. Viết hướng dẫn đóng góp ngắn đủ để có người đọc.
3. Viết script kiểm tra rằng các mảnh khớp với nhau.
4. Chọn mức luật vừa với cỡ nhóm.

# Giải thích

Các bài 024 tới 028 cho từng mảnh. Ghép lại mới thấy chúng phụ thuộc nhau: ruleset đòi check tên `test`, và tên đó phải có trong workflow. Hướng dẫn phải nói cách bật hook. Lệch một chỗ là luật hỏng trong im lặng.

## Mỗi luật ở ba tầng

| Tầng | Vai trò | Bỏ qua được? |
|---|---|---|
| `CONTRIBUTING.md` | Giải thích **vì sao** và làm thế nào | Được |
| Hook trên máy | Báo sớm, trong vài giây | Được |
| CI và ruleset | Bắt buộc | Không |

Luật chỉ có trong tài liệu sẽ bị quên. Luật chỉ có trên máy chủ khiến người mới bị chặn mà không hiểu vì sao.

## Vừa đủ

Mỗi luật là một chi phí cho mọi thay đổi về sau. Bắt đầu với bộ tối thiểu ở bài 027. Chỉ thêm luật khi có sự cố mà luật đó đã có thể ngăn.

# Ví dụ

## Ví dụ mẫu (I Do): thư mục `template/`

```
template/
├── CONTRIBUTING.md
├── .gitignore
├── .githooks/               pre-commit, commit-msg (bài 025)
└── .github/
    ├── CODEOWNERS
    ├── pull_request_template.md
    ├── ruleset.json         (bài 027)
    └── workflows/ci.yml
```

Hướng dẫn đóng góp, `template/CONTRIBUTING.md`:

```
# Contributing

1. Run `git config core.hooksPath .githooks` once after cloning.
2. Branch from `main`: `feat/<topic>` or `fix/<topic>`. Aim to merge within two days.
3. Commit messages: `type: summary`, for example `fix: round prices`.
4. Open a pull request. One approval and the `test` check are required.
5. We squash-merge. The pull request title becomes the commit on `main`.

A leaked secret is an emergency: revoke it first, then tell the team.
```

Năm bước, một trang. Mỗi dòng là một việc người đọc làm được ngay.

CI, `template/.github/workflows/ci.yml`:

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v6
        with:
          python-version: "3.14"
      - run: python -m unittest discover
```

- `permissions: contents: read`: token của job chỉ được đọc. Mặc định rộng hơn thì một thư viện độc hại trong bước test có thể sửa repo.
- `timeout-minutes`: job treo không ăn hết giờ chạy.
- Tên job `test` chính là `context` trong ruleset.
- Để chặt hơn, ghim action bằng mã commit thay cho `@v6`, vì tag có thể bị đổi.

Người phụ trách, `template/.github/CODEOWNERS`:

```
# Everything needs a review from the core team.
*                    @example-org/core
# Changes to the rules themselves need the leads.
/.github/            @example-org/leads
```

Dòng **cuối cùng** khớp sẽ thắng, nên luật riêng đặt sau luật chung.

Mẫu pull request, `template/.github/pull_request_template.md`:

```
## Why

## How it was tested

- [ ] New behaviour has a test
- [ ] No secret, no personal data
```

### Kiểm tra các mảnh khớp nhau

`audit.py`:

```python
"""Check that a repository has the agreed files, and that they agree with each other."""
import json
import re
import subprocess
import sys
from pathlib import Path


def audit(root):
    root = Path(root)
    problems = []

    def read(name):
        path = root / name
        if not path.is_file():
            problems.append(f"missing {name}")
            return ""
        return path.read_text(encoding="utf-8")

    contributing = read("CONTRIBUTING.md")
    if contributing and "core.hooksPath" not in contributing:
        problems.append("CONTRIBUTING.md does not say how to turn the hooks on")
    if ".env" not in read(".gitignore").splitlines():
        problems.append(".gitignore does not list .env")
    if "/.github/" not in read(".github/CODEOWNERS"):
        problems.append("nobody owns .github")

    workflow = read(".github/workflows/ci.yml")
    jobs = set(re.findall(r"^  ([\w-]+):$", workflow.partition("\njobs:\n")[2], re.M))
    if workflow and "pull_request" not in workflow:
        problems.append("ci.yml does not run on pull requests")
    ruleset = json.loads(read(".github/ruleset.json") or '{"rules": []}')
    for rule in ruleset["rules"]:
        if rule["type"] == "required_status_checks":
            for check in rule["parameters"]["required_status_checks"]:
                if check["context"] not in jobs:
                    problems.append(f"required check '{check['context']}' is not a job in ci.yml")

    for hook in (root / ".githooks").glob("*"):
        if not hook.stat().st_mode & 0o100:
            problems.append(f"{hook.relative_to(root)} is not executable")
    if (root / ".git").exists():
        tracked = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True, check=True).stdout
        problems += [f"{name} is tracked by Git" for name in tracked.splitlines() if Path(name).name == ".env"]
    return problems


if __name__ == "__main__" and len(sys.argv) > 1:
    found = audit(sys.argv[1])
    print("\n".join(found) if found else "ok")
    sys.exit(1 if found else 0)
```

`demo.sh` chạy nó trên repo trống, rồi trên repo đã chép mẫu. Script nạp `repo.inc` nên chỉ đụng thư mục tạm:

```
empty repository:
missing CONTRIBUTING.md
missing .gitignore
.gitignore does not list .env
missing .github/CODEOWNERS
nobody owns .github
missing .github/workflows/ci.yml
missing .github/ruleset.json
after copying the template:
ok
```

Commit đầu tiên của mẫu đi qua chính hook của nó.

## Cùng làm (We Do): tên check phải có thật

Điền chỗ trống trong phần đối chiếu ruleset với workflow:

```python
jobs = set(re.findall(r"^  ([\w-]+):$", workflow.partition("\n____:\n")[2], re.M))
for check in rule["parameters"]["required_status_checks"]:
    if check["____"] not in ____:
        problems.append(f"required check '{check['context']}' is not a job in ci.yml")
```

Gợi ý: tên job nằm thụt vào hai dấu cách, dưới khóa nào của file YAML?

Đáp án: `jobs`, `context`, `jobs`. `misconception_renamed_job.sh` đổi tên job thành `unit-tests` và quên ruleset:

```
required check 'test' is not a job in ci.yml
```

Không có kiểm tra này, mọi pull request sẽ chờ mãi một check không tồn tại.

Script đọc YAML bằng biểu thức chính quy để không cần thư viện, nên chỉ hợp với file viết theo kiểu trên.

## Tự làm (You Do)

1. Chép `template/` vào một repo thử, đổi `@example-org` cho đúng, nhập ruleset, rồi mở pull request đầu tiên. Ghi lại chỗ nào bị chặn ngoài ý muốn.
2. Thêm vào `audit.py` luật: `ci.yml` phải có khối `permissions`. Viết test trước trong `test_audit.py`.
3. Nhóm bạn chỉ có 2 người. Bỏ hoặc nới luật nào, giữ luật nào? Viết lý do.

Gợi ý bài 2: test chép mẫu, xóa dòng `permissions:` rồi chờ đúng một vấn đề. Các test có sẵn:

```python
class AuditTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name) / "repo"
        shutil.copytree("template", self.repo)

    def test_template_is_complete(self):
        self.assertEqual(audit(self.repo), [])

    def test_missing_files_are_listed(self):
        (self.repo / "CONTRIBUTING.md").unlink()
        self.assertEqual(audit(self.repo), ["missing CONTRIBUTING.md"])

    def test_hook_must_be_executable(self):
        (self.repo / ".githooks/pre-commit").chmod(0o644)
        self.assertEqual(audit(self.repo), [".githooks/pre-commit is not executable"])

    def test_env_must_be_ignored(self):
        (self.repo / ".gitignore").write_text("__pycache__/\n")
        self.assertEqual(audit(self.repo), [".gitignore does not list .env"])
```

Gợi ý bài 3: giữ cấm force push, cấm xóa, check `test` và quét bí mật, vì chúng không tốn công ai. Duyệt chéo vẫn nên giữ với 2 người; có thể bỏ `CODEOWNERS`.

# Lỗi hay gặp

## 1. Hướng dẫn dài mười trang

Không ai đọc, và nó lệch dần với thực tế.

Sửa: một trang gồm những việc phải làm. Thứ gì máy kiểm tra được thì để máy kiểm tra.

## 2. Chép mẫu mà không bật

File `ruleset.json` nằm trong repo **không** tự có hiệu lực. Phải nhập nó vào phần cài đặt. Hook cũng phải bật trên từng máy.

Sửa: thử vi phạm luật một lần, như đẩy thẳng lên `main`, để chắc rằng nó chặn.

## 3. Tặng quyền rộng cho CI

Workflow chạy trên pull request từ fork mà được đọc bí mật là cửa cho người lạ lấy chúng.

Sửa: dùng sự kiện `pull_request` với quyền đọc. Tránh `pull_request_target` nếu chưa hiểu rõ hệ quả của nó.

# Tóm tắt

- Mỗi luật cần ba tầng: giải thích, báo sớm, bắt buộc.
- Các mảnh phải khớp: tên check, tên job, hook, hướng dẫn.
- Script kiểm tra giúp phát hiện lệch mà không cần nhớ.
- Bắt đầu tối thiểu, thêm luật khi có lý do thật.
- Thử vi phạm để chắc luật đang chạy.

Bài tiếp theo: `031-object-model`, bên trong thư mục `.git`.
