# Roadmap: git/core

- Track: `git/core`
- Học trước: none (nên học sớm, song song với L0 của ngôn ngữ đầu tiên)
- Nguồn chính:
  - https://git-scm.com/doc
  - Scott Chacon, Ben Straub, *Pro Git*, 2nd ed. (miễn phí, CC BY-NC-SA 3.0): https://git-scm.com/book/en/v2
  - https://docs.github.com/en

Track này dạy Git trên dòng lệnh, rồi GitHub để làm việc nhóm. Không gắn với
ngôn ngữ lập trình nào. Dạy lệnh mới `git switch` và `git restore` trước, chỉ
nhắc `git checkout` để đọc được tài liệu cũ.

CI/CD của từng framework nằm ở track đó (ví dụ `nodejs/express#023`); ở đây chỉ
có một bài GitHub Actions nhập môn. Mọi lệnh có thể mất dữ liệu phải chạy trong
repo thử nghiệm và có bước cứu lại. Mỗi khối bài kết thúc bằng một mini-project.

Giấy phép nguồn: *Pro Git* (CC BY-NC-SA 3.0) cấm dùng thương mại. Kênh sẽ bật kiếm tiền, nên chỉ đọc để kiểm chứng; giải thích, ví dụ và hình phải tự làm, không diễn giải theo sách.

Cài đặt: phần cài Git ngắn nên gộp trong bài `#002`, kèm một video ngắn riêng.

## L0 — Beginner
Mục tiêu bậc: lưu được lịch sử code của mình và đưa lên GitHub.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `why-version-control` — Vì sao cần Git | Giải thích Git giải quyết việc gì; phân biệt Git và GitHub | — | https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control |
| 002 | `install-and-first-commit` — Cài Git và commit đầu tiên | Cài Git, đặt tên và email; dùng `init`, `status`, `add`, `commit`; giải thích ba vùng: thư mục làm việc, staging, repo | 001 | https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup; https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository |
| 003 | `history-and-diff` — Xem lịch sử và khác biệt | Đọc `log`, `diff`, `show` để biết ai đổi gì | 002 | https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History; https://git-scm.com/docs/git-diff |
| 004 | `undo-basics` — Hoàn tác an toàn | Bỏ thay đổi, bỏ staging bằng `restore`; sửa commit cuối bằng `--amend` khi chưa push | 003 | https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things; https://git-scm.com/docs/git-restore |
| 005 | `github-push-clone` — Đưa code lên GitHub | Tạo repo, kết nối bằng SSH, `push`, `clone` | 002 | https://docs.github.com/en/get-started/start-your-journey/hello-world; https://docs.github.com/en/authentication/connecting-to-github-with-ssh |
| 006 | `project-first-repo` — Mini-project: repo đầu tiên | Đưa một bài tập lên GitHub với README và ít nhất năm commit rõ nghĩa | 002–005 | https://docs.github.com/en/get-started/start-your-journey/hello-world |

## L1 — Junior
Mục tiêu bậc: làm việc trên nhánh và gửi pull request trong nhóm.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `gitignore-and-secrets` — `.gitignore` và bí mật | Bỏ qua file sinh ra; không đưa `.env` và khóa API vào repo | 005 | https://git-scm.com/docs/gitignore |
| 008 | `branches` — Nhánh | Tạo, chuyển và xóa nhánh bằng `switch`; giải thích nhánh là con trỏ tới commit | 004 | https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell; https://git-scm.com/docs/git-switch |
| 009 | `merge` — Gộp nhánh | Phân biệt fast-forward và merge commit | 008 | https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging |
| 010 | `merge-conflicts` — Xử lý xung đột | Đọc dấu xung đột, chọn đúng nội dung, chạy lại test, hủy bằng `--abort` | 009 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line |
| 011 | `fetch-and-pull` — Đồng bộ với remote | Phân biệt `fetch` và `pull`; xử lý khi push bị từ chối | 005, 009 | https://git-scm.com/docs/git-fetch; https://git-scm.com/docs/git-pull |
| 012 | `commit-messages` — Viết commit tốt | Chia commit nhỏ, viết thông điệp theo Conventional Commits | 003 | https://www.conventionalcommits.org/en/v1.0.0/ |
| 013 | `pull-requests` — Pull request và review | Mở pull request, trả lời review, cập nhật nhánh | 011, 012 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests |
| 014 | `project-team-workflow` — Mini-project: làm việc nhóm | Hai người (hoặc hai bản clone) cùng sửa một repo, có xung đột và pull request | 007–013 | https://docs.github.com/en/get-started/using-github/github-flow |

## L2 — Mid
Mục tiêu bậc: giữ lịch sử sạch và tự cứu được khi làm sai.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 015 | `stash` — Cất tạm thay đổi | Cất và lấy lại việc đang làm dở | 008 | https://git-scm.com/docs/git-stash |
| 016 | `rebase` — Rebase | So sánh rebase với merge; không rebase nhánh người khác đang dùng | 010, 011 | https://git-scm.com/book/en/v2/Git-Branching-Rebasing |
| 017 | `interactive-rebase` — Dọn lịch sử | Gộp, tách, sắp lại commit; push bằng `--force-with-lease` | 016 | https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History |
| 018 | `revert-and-cherry-pick` — Revert và cherry-pick | Đảo một commit đã push; mang một commit sang nhánh khác | 011 | https://git-scm.com/docs/git-revert; https://git-scm.com/docs/git-cherry-pick |
| 019 | `reset-and-reflog` — Reset và cứu dữ liệu | Phân biệt `reset` soft, mixed, hard; tìm lại commit đã mất bằng `reflog` | 017 | https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified; https://git-scm.com/docs/git-reflog |
| 020 | `blame-and-bisect` — Tìm commit gây lỗi | Dùng `blame`, `log -S` và `bisect` kèm test | 003 | https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git; https://git-scm.com/docs/git-bisect |
| 021 | `tags-and-releases` — Tag và release | Gắn tag theo phiên bản, tạo release trên GitHub | 013 | https://git-scm.com/docs/git-tag; https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases |
| 022 | `github-actions-intro` — GitHub Actions nhập môn | Chạy test tự động cho mỗi pull request | 013 | https://docs.github.com/en/actions/get-started/quickstart |
| 023 | `project-rescue-repo` — Mini-project: cứu repo | Sửa một repo hỏng có sẵn: commit nhầm nhánh, mất commit, lỗi ẩn trong lịch sử | 015–020 | https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified |

## L3 — Senior
Mục tiêu bậc: thiết kế quy trình Git cho nhóm và bảo vệ repo.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 024 | `branching-strategies` — Chiến lược nhánh | So sánh GitHub Flow, Git Flow và trunk-based theo cỡ nhóm và nhịp phát hành | 013, 021 | https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows; https://docs.github.com/en/get-started/using-github/github-flow |
| 025 | `hooks` — Git hook | Chạy lint và kiểm tra bí mật trước khi commit; nêu giới hạn của hook phía máy cá nhân | 007, 012 | https://git-scm.com/docs/githooks |
| 026 | `worktree` — Nhiều thư mục làm việc | Làm song song nhiều nhánh bằng `worktree`, kể cả khi dùng nhiều AI agent | 015 | https://git-scm.com/docs/git-worktree |
| 027 | `branch-protection` — Bảo vệ nhánh chính | Bắt buộc review và CI trước khi merge | 022, 024 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |
| 028 | `leaked-secrets-and-signing` — Lộ bí mật và ký commit | Xử lý khi lộ khóa: thu hồi trước, xóa lịch sử sau; ký commit | 007, 017 | https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository; https://git-scm.com/book/en/v2/Git-Tools-Signing-Your-Work |
| 029 | `large-repos` — Repo lớn và monorepo | Chọn giữa submodule, sparse checkout và Git LFS | 011 | https://git-scm.com/book/en/v2/Git-Tools-Submodules; https://git-scm.com/docs/git-sparse-checkout; https://git-lfs.com/ |
| 030 | `project-repo-governance` — Mini-project: quy trình cho một repo nhóm | Thiết lập nhánh, hook, CI, luật bảo vệ và viết hướng dẫn đóng góp | 024–028 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 031 | `object-model` — Blob, tree, commit | Mở `.git`, tự tạo một commit bằng lệnh cấp thấp | 019 | https://git-scm.com/book/en/v2/Git-Internals-Git-Objects |
| 032 | `refs-and-head` — Ref, HEAD và index | Giải thích nhánh, tag, detached HEAD và reflog bằng file trong `.git` | 031 | https://git-scm.com/book/en/v2/Git-Internals-Git-References |
| 033 | `merge-internals` — Bên trong merge | Giải thích merge ba chiều, merge base và chiến lược `ort` | 010, 031 | https://git-scm.com/docs/merge-strategies |
| 034 | `packfiles-performance` — Packfile và hiệu năng | Giải thích Git nén dữ liệu thế nào; bảo trì repo chậm | 029, 031 | https://git-scm.com/book/en/v2/Git-Internals-Packfiles; https://git-scm.com/docs/git-maintenance |
| 035 | `capstone-teaching` — Dạy lại | Viết một bản Git thu nhỏ hoặc giải thích rebase cho người mới | 031–033 | — |

Cập nhật 2026-12-22 (rà cho người mới): gộp `install-and-config` và `first-commit` thành `#002`.
