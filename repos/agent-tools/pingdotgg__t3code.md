# pingdotgg/t3code

- Link: https://github.com/pingdotgg/t3code
- Nhóm: agent-tools · Ngôn ngữ: TypeScript · License: MIT
- Sao: 98,881 lúc 2026-12-13 · Release / commit mới nhất: v0.1.16 (2026-12-12)
- Đọc ngày: 2026-12-13

## Là gì
T3 Code là khung điều khiển mã nguồn mở cho agent code. Nó chạy các agent code trên máy của bạn và cung cấp cho chúng một giao diện nhanh duy nhất. Bắt đầu một luồng tại bàn làm việc, rồi phê duyệt bước tiếp theo từ điện thoại. Nó hoạt động với Claude Code, Codex, OpenCode, Grok Build, Antigravity, Kiro, Pi, Muse Code, fx, và bất kỳ agent ACP nào. Nếu agent được thiết lập trên máy của bạn, T3 Code có thể điều khiển nó. (Nguồn: README repo)

## Vấn đề nó giải quyết
Người dùng chạy nhiều agent code trên máy nhưng mỗi agent có giao diện riêng, khó quản lý luồng, khó phê duyệt từ xa và không tích hợp Git. T3 Code cho phép mọi agent ở một nơi, thay đổi mô hình giữa luồng, cho phép Claude chuyển nhiệm vụ cho Codex, và có ứng dụng cho máy tính/máy tính bảng/web/điện thoại.

## Cách hoạt động
T3 Code cài đặt lệnh `t3`. Chạy `t3` để khởi động server và mở ứng dụng web. Nó cần một agent đã cài và đăng nhập (ví dụ Claude Code chạy `claude auth login`, hoặc Codex CLI chạy `codex login`). Mỗi luồng có thể làm việc trong worktree riêng; xem diff, rồi commit, push và mở pull request bằng một nút. Có ứng dụng iOS và Android, và truy cập từ xa qua mạng cục bộ, Tailscale hoặc T3 Connect. Nguồn quan trọng: `docs/user/`, `docs/internals/01_architecture.md`.

Luồng: cài T3 Code → đăng nhập agent → chạy `t3` → bắt đầu luồng → điều khiển từ desktop/web/điện thoại → commit/push PR qua Git tích hợp.

## Cài đặt và dùng thử
Lệnh từ README (chưa chạy thử):
- Tải ứng dụng desktop từ t3.codes/download (macOS/Windows/Linux) hoặc trình quản lý gói (`brew install --cask t3-code`, `winget install T3Tools.T3Code`, `yay -S t3code-bin`, v.v.)
- Hoặc CLI: `curl -fsSL https://t3.codes/install.sh | sh` (cài lệnh `t3`)
- Hoặc thử một lần không cài: `npx t3@latest`
- Sau đó cài và đăng nhập một agent (Claude Code/Codex…)
Yêu cầu: một agent đã cài và đăng nhập. Có chạy trên máy không GPU rời (CPU 16 nhân, 30 GB RAM) — có (là ứng dụng điều khiển agent, không cần GPU).

## Ví dụ cụ thể
Input: `curl -fsSL https://t3.codes/install.sh | sh` rồi `t3` để khởi động server và mở ứng dụng web. Output: giao diện web T3 Code hiện các luồng agent, cho phép phê duyệt từ điện thoại và commit/push PR. Ví dụ chi tiết xem README mục Install.

## So sánh
| T3 Code | Ứng dụng desktop Codex/Claude |
|---------|------------------------------|
| Điều khiển nhiều agent (Claude Code, Codex, OpenCode, Grok Build, ACP…) | Chủ yếu một agent |
| Có ứng dụng điện thoại và truy cập từ xa | Thường chỉ máy tính |
| Git tích hợp (worktree, commit, push, PR) | Tuỳ từng agent |

Dùng T3 Code khi muốn điều khiển nhiều agent code từ một giao diện và phê duyệt từ điện thoại; dùng ứng dụng desktop của một agent khi chỉ dùng một agent duy nhất.

## Hạn chế và rủi ro
- Cần một agent đã cài và đăng nhập trước khi sử dụng.
- Mã nguồn MIT, nhưng nhãn hiệu T3 Code (tên, logo, thương hiệu) không được cấp quyền khi fork — phải dùng thương hiệu riêng.
- Có hạn kiểm tra chỉnh sửa nhỏ; tính năng cần thảo luận được phê duyệt trước khi hợp nhất.

## Dùng được cho code-ladder?
Có. Track agent-tools: điều khiển nhiều agent code từ một giao diện; hữu ích cho pipeline video về agent và quy trình làm việc agent.

## Ý tưởng video
- Loại: beginner · Level: L1 · Track: none · Độ dài ước tính: 7 phút
- Tiêu đề: "T3 Code: khung điều khiển agent code trên một giao diện"
- Dàn ý:
  - Môi: Chạy nhiều agent code nhưng mỗi agent có giao diện riêng, khó quản lý luồng và phê duyệt từ xa.
  - Hứa: T3 Code chạy các agent code trên máy và cung cấp giao diện nhanh duy nhất, có ứng dụng điện thoại và Git tích hợp.
  - Giải thích với sơ đồ động: cài T3 Code → đăng nhập agent → chạy `t3` → bắt đầu luồng → điều khiển từ desktop/web/điện thoại → commit/push PR qua Git.
  - Code-demo: `curl -fsSL https://t3.codes/install.sh | sh`, rồi `t3` (theo README, chưa chạy thử thực tế).
  - So sánh: T3 Code vs ứng dụng desktop một agent (nhiều agent + điện thoại + Git vs một agent).
  - Lỗi hay gặp: quên đăng nhập agent trước khi chạy `t3`, dùng nhãn hiệu T3 Code khi fork.
  - Chốt: T3 Code phù hợp khi muốn điều khiển nhiều agent code từ một giao diện và phê duyệt từ điện thoại.
- Sơ đồ động cần vẽ: Cài T3 Code → đăng nhập agent → server `t3` → luồng trên desktop/web/điện thoại → Git commit/push/PR.

## Nguồn
- https://github.com/pingdotgg/t3code (README)
