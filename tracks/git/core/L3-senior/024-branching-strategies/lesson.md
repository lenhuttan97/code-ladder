---
title: "Chiến lược nhánh: chọn quy trình theo nhịp phát hành"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L1-junior/013-pull-requests
  - tracks/git/core/L2-mid/021-tags-and-releases
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/get-started/using-github/github-flow
  - https://trunkbaseddevelopment.com/
  - https://nvie.com/posts/a-successful-git-branching-model/
  - https://git-scm.com/docs/git-cherry-pick
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô tả GitHub Flow, Git Flow và trunk-based bằng số nhánh sống lâu và cách phát hành.
2. Chọn quy trình cho một nhóm dựa trên nhịp phát hành và số phiên bản phải hỗ trợ.
3. Giải thích vì sao nhánh sống lâu thì dễ xung đột.
4. Đưa code chưa xong vào `main` an toàn bằng feature flag.

# Giải thích

Bài 013 mở pull request cho một nhánh. Khi cả nhóm cùng làm, phải thống nhất: có những nhánh nào, sống bao lâu, và phiên bản cho khách lấy từ đâu?

## Hai câu hỏi quyết định

1. **Bao lâu phát hành một lần?** Trang web có thể vài lần mỗi ngày. Ứng dụng cài trên máy khách có thể vài tháng một lần.
2. **Phải hỗ trợ mấy phiên bản cùng lúc?** Web chỉ có một. Thư viện có thể phải vá cả bản 1.x lẫn 2.x.

## Ba quy trình

| | Nhánh sống lâu | Nhánh việc | Hợp với |
|---|---|---|---|
| **GitHub Flow** | `main` | Vài ngày, qua pull request | Web, dịch vụ, nhóm nhỏ và vừa |
| **Trunk-based** | `main` | Vài giờ tới một ngày | Nhóm phát hành liên tục, test tự động tốt |
| **Git Flow** | `main`, `develop` | Thêm `release/*`, `hotfix/*` | Phát hành theo đợt, có giai đoạn ổn định |

GitHub Flow và trunk-based rất gần nhau: một nhánh chính luôn chạy được. Khác ở độ ngắn của nhánh. Tác giả của Git Flow cũng ghi chú rằng nhóm làm web phát hành liên tục nên chọn cách đơn giản hơn.

## Vì sao nhánh ngắn tốt hơn

Hai nhánh cùng sửa một vùng thì xung đột. Nhánh càng lâu, `main` đi càng xa, và số chỗ đụng nhau càng nhiều. Người review cũng khó đọc 2000 dòng hơn 200 dòng.

Nhưng tính năng lớn thì mất hai tuần. Cách giải là **feature flag**: đưa từng phần nhỏ vào `main`, giấu sau một công tắc.

# Ví dụ

Mỗi script nạp `repo.inc`: tạo thư mục tạm, cố định ngày giờ, và bỏ qua cấu hình Git của máy bạn. Vì vậy chạy thử không ảnh hưởng repo nào.

## Ví dụ mẫu (I Do)

### Một nhánh chính

`trunk.sh`:

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"

git switch -q -c add-search
commit search.txt "search" "Add search box"
git switch -q main
git merge -q --no-ff add-search -m "Merge add-search (#1)"
git branch -q -d add-search

git log --oneline --graph --format='%s'
```

```
*   Merge add-search (#1)
|\  
| * Add search box
|/  
* Start
```

Nhánh việc sống qua một commit rồi bị xóa. Lịch sử của `main` đọc như danh sách việc đã giao.

### Git Flow và chỗ dễ quên

`gitflow.sh` làm một đợt phát hành 1.1, rồi vá gấp 1.1.1:

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git tag v1.0
git switch -q -c develop
commit search.txt "search" "Add search box"

git switch -q -c release/1.1
commit version.txt "1.1" "Prepare 1.1"
git switch -q main
git merge -q --no-ff release/1.1 -m "Release 1.1"
git tag v1.1
git switch -q develop
git merge -q --no-ff release/1.1 -m "Bring release fixes back"

git switch -q -c hotfix/1.1.1 v1.1
commit app.txt "fix price" "Fix price"
git switch -q main
git merge -q --no-ff hotfix/1.1.1 -m "Release 1.1.1"
git tag v1.1.1

echo "main has the fix:    $(git branch --contains hotfix/1.1.1 --format='%(refname:short)' | grep -cx main)"
echo "develop has the fix: $(git branch --contains hotfix/1.1.1 --format='%(refname:short)' | grep -cx develop || true)"
```

```
main has the fix:    1
develop has the fix: 0
```

Bản vá đã vào `main` nhưng chưa về `develop`. Bản 1.2 làm từ `develop` sẽ **mang lỗi cũ trở lại**. Quy trình có nhiều nhánh sống lâu thì mỗi bản vá phải được gộp vào nhiều nơi, và con người hay quên.

### Nhánh sống lâu

`long_branch.sh`: một người sửa file cấu hình trên nhánh riêng, trong khi `main` nhận thêm hai thay đổi nhỏ:

```
main moved 2 commits ahead
Automatic merge failed; fix conflicts and then commit the result.
conflict blocks: 1
```

Mỗi thay đổi trên `main` đều hợp lý và rất nhỏ. Người giữ nhánh lâu phải gỡ tất cả một lượt.

### Feature flag

```python
"""A feature flag lets unfinished code live on main without users seeing it."""
import os


def search_enabled(env=os.environ):
    return env.get("FEATURE_SEARCH") == "on"


def home_page(env=os.environ):
    parts = ["products"]
    if search_enabled(env):
        parts.insert(0, "search box")
    return parts


if __name__ == "__main__":
    print(home_page({}))
    print(home_page({"FEATURE_SEARCH": "on"}))
```

```
['products']
['search box', 'products']
```

Code tìm kiếm đã nằm trong `main`, được test và review, nhưng khách chưa thấy. Bật cờ là phát hành, tắt cờ là rút lại, không cần triển khai lại. Xong việc thì **xóa cờ**: cờ cũ để lại nhân đôi số nhánh code phải hiểu.

## Cùng làm (We Do): vá một bản cũ

Thư viện đang làm bản 2.0, nhưng khách ở 1.0 cần bản vá bảo mật. Điền chỗ trống:

```bash
git switch -c support/1.x ____     # bắt đầu từ đâu?
# fix, commit
git tag ____
git switch main
git ____ -x support/1.x            # mang bản vá sang main
```

Gợi ý: nếu tách nhánh từ `main` thì khách 1.0 sẽ nhận thêm thứ gì ngoài ý muốn?

Đáp án (`we_do.sh`):

```bash
source ./repo.inc
git init -q lib && cd lib
commit lib.txt "1.0" "Release 1.0" && git tag v1.0
commit lib.txt "2.0 work" "Start 2.0"

git switch -q -c support/1.x v1.0
commit lib.txt "security fix" "Fix security bug" && git tag v1.0.1
git switch -q main
git cherry-pick -x support/1.x > /dev/null 2>&1 || { printf '1.0\n2.0 work\nsecurity fix\n' > lib.txt; git add lib.txt; git -c core.editor=true cherry-pick --continue > /dev/null; }

git log --format='%s' main
echo "--- v1.0.1"
git log --format='%s' v1.0.1
```

```
Fix security bug
Start 2.0
Release 1.0
--- v1.0.1
Fix security bug
Release 1.0
```

Bản 1.0.1 chỉ có thêm bản vá, không có phần 2.0. Ở đây hai nhánh sửa cùng chỗ nên script phải gỡ xung đột khi cherry-pick. `-x` ghi lại commit gốc trong thông điệp.

## Tự làm (You Do)

Chọn quy trình và nêu lý do bằng hai câu hỏi ở đầu bài:

1. Nhóm 4 người làm trang bán hàng, triển khai mỗi ngày.
2. Phần mềm kế toán cài tại máy khách, mỗi quý một bản, khách dùng ba bản khác nhau.
3. Nhóm 60 người, một dịch vụ, triển khai 20 lần mỗi ngày, có bộ test 8 phút.
4. Sửa `gitflow.sh` để bản vá cũng về `develop`, rồi chạy lại hai dòng kiểm tra cuối.

Lời giải: 1) GitHub Flow. 2) Nhánh `release` hoặc `support` cho từng bản đang hỗ trợ, gần với Git Flow. 3) Trunk-based với feature flag. 4) `git switch develop && git merge --no-ff hotfix/1.1.1`; dòng thứ hai thành 1.

# Lỗi hay gặp

## 1. Chọn Git Flow vì trông chuyên nghiệp

Nhóm ba người với `develop`, `release`, `hotfix` mất công gộp qua gộp lại mà không ai dùng tới lợi ích của chúng.

Sửa: bắt đầu bằng một nhánh chính. Thêm nhánh khi có phiên bản thứ hai phải hỗ trợ.

## 2. Mỗi môi trường một nhánh

Nhánh `dev`, `staging`, `production` khiến thứ được test và thứ được triển khai là hai bản build khác nhau, và các nhánh lệch dần.

Sửa: build một lần từ một commit, rồi đưa **cùng bản build** qua từng môi trường. Khác biệt nằm ở cấu hình.

## 3. Trunk-based mà không có test

Mọi người gộp thẳng vào `main` vài giờ một lần mà không có kiểm tra tự động thì `main` hỏng thường xuyên, và cả nhóm dừng.

Sửa: có CI chặn trước khi gộp (bài 027), rồi mới rút ngắn nhánh.

# Tóm tắt

- Nhịp phát hành và số phiên bản phải hỗ trợ quyết định quy trình.
- Càng nhiều nhánh sống lâu, mỗi bản vá càng phải gộp nhiều nơi.
- Nhánh ngắn ít xung đột và dễ review.
- Feature flag tách việc đưa code vào `main` khỏi việc cho khách dùng.
- Vá bản cũ thì tách nhánh từ tag của bản đó.

Bài tiếp theo: `025-hooks`, để Git tự kiểm tra trước mỗi commit.
