# stablyai/orca

- Link: https://github.com/stablyai/orca
- Nhóm: agent-tools · Ngôn ngữ: TypeScript · License: MIT
- Sao: 179,112 lúc 2026-12-13 · Release / commit mới nhất: v1.4.309 (2026-12-13)
- Đọc ngày: 2026-12-13

## Là gì

Orca là một "agent IDE" mã nguồn mở cho desktop (macOS, Windows, Linux) + app mobile (iOS, Android). Nó không phải agent mới: nó là **lớp điều khiển** cho agent có sẵn — Claude Code, Codex, Cursor, Copilot, OpenCode, Grok, Gemini… README tự định nghĩa: "Works with any CLI agent — if it runs in a terminal, it runs in Orca."

Giá trị chính: chạy nhiều agent song song trong **worktree riêng**, mỗi agent một workspace, xem diff và gửi feedback theo dòng, điều khiển từ Slack/Linear/GitHub hoặc điện thoại, và mang theo khi rời máy (laptop ngủ vẫn chạy nếu agent nằm trên remote server/SSH host/cloud VM).

Release rất dày: v1.4.309 ngày 2026-12-13 — README tự nói "we ship daily, changelog is the real feature list".

## Vấn đề nó giải quyết

Coding agent hiện đại mạnh nhưng bị kẹt trong một terminal: muốn chạy hai agent song song thì hai agent sửa cùng thư mục, giẫm chân nhau; muốn review thì đọc diff trong terminal mini; muốn giao việc từ điện thoại thì không có đường; muốn chạy lâu thì phải treo máy. Orca giải quyết cả bốn: worktree song song, chat UI + diff review, bot Slack/Linear/GitHub + mobile, và chế độ remote.

## Cách hoạt động

Các khối theo README:
- **Orca Bots**: hỏi bot trong Slack/Linear/GitHub → bot chạy trên Claude Code/Codex của bạn → trả về PR đã test. Có schedule/trigger (mỗi ngày 9h, khi PR mở, khi check fail, khi webhook). Bot có "soul" và memory là Markdown đọc được (`SOUL.md`, `MEMORY.md`).
- **Chat hoặc Terminal**: cùng một hội thoại xem được ở UI chat và ở CLI thô, chuyển qua lại không mất context (native chat mode).
- **Orchestrate Agents**: một agent coordinator chia việc, dựng worker agent trong workspace riêng, gom kết quả.
- **Run Anywhere**: ghép Remote Orca Server, SSH host, hoặc cấp cloud VM riêng cho từng worktree.
- **Parallel Worktrees**: tách việc thành môi trường cô lập (đúng khái niệm `git worktree`).
- **Review AI Output**: note trên đúng dòng đã đổi, gửi lại agent.
- **Git Integration**: soạn commit message/PR từ diff, gửi check fail hoặc comment review về agent sửa.
- **Design Mode**: bấm vào element trong browser của Orca để copy HTML/style/selector vào chat agent.
- **Orca CLI**: mọi thứ làm được bằng CLI — tạo worktree, start worker, điều khiển browser/desktop app, đặt automation.
- **Plugins, split panes, mobile emulator, dictation, usage tracking, computer use**.

Kiến trúc đọc từ README: Electron-style app (TypeScript, `src/shared/agent-icons/`) làm host; agent CLI chạy như process con; worktree + git lo cô lập; mobile app là client của desktop/host; remote server là daemon trên máy khác.

Sơ đồ động gợi ý: điện thoại/Slack ở trái → Orca host (máy bạn hoặc SSH/VM) ở giữa → nhiều worktree, mỗi worktree một agent CLI → git diff quay lại UI → note theo dòng → agent sửa → PR. Vẽ rõ nhánh "laptop ngủ" vẫn chạy vì host ở remote.

## Cài đặt và dùng thử

Tải từ https://orca.dev/download, hoặc package manager (**chưa chạy thử**):

```bash
brew install --cask stablyai/orca/orca
```

```bash
yay -S stably-orca-bin
```

Mobile: App Store / Google Play / APK `android-v0.0.78`.

Yêu cầu: một agent CLI đã cài (Claude Code, Codex, OpenCode…) và đăng nhập; Orca không bán model. Không cần GPU: máy CPU 16 nhân/30 GB RAM chạy tốt — chi phí thật là token/subscription của agent, nhân với số agent chạy song song.

## Ví dụ cụ thể

README nêu ví dụ trong ảnh: một bot sửa bug checkout bằng hai worker, mở PR, rồi chờ ở mục "Needs you"; hoặc agent chạy `orca worktree create` để start worker mới. README không in output lệnh cụ thể — (chưa xác minh).

## So sánh

| | Orca | t3code | hermes-agent | Terminal + tmux tự quản |
|---|---|---|---|---|
| Vai trò | IDE điều khiển agent + mobile | Control plane/web UI cho agent | Agent đầy đủ có gateway | Tự dựng |
| Song song nhiều agent | Có (worktree) | Có (phiên) | Có (subagent) | Có nhưng tay |
| Điều khiển từ Slack/điện thoại | Có | Qua web | Có (25+ nền tảng) | Không |
| Chạy trên remote/SSH/VM | Có | Có remote | 6 backend terminal | Tuỳ |
| Agent dùng | Bất kỳ CLI agent | Claude Code/Codex… | Chính nó | Bất kỳ |

Dùng Orca khi: bạn đã có agent CLI và muốn UI/worktree/mobile. Dùng hermes-agent khi: muốn một agent tự chủ có memory. Dùng tmux khi: chỉ cần một phiên và không ngại tay.

## Hạn chế và rủi ro

- MIT, nhưng release hàng ngày nên có thể có hồi quy; nên pin version (cask `orca@rc` là kênh riêng, xung đột với bản stable).
- Orca không phải agent: chất lượng phụ thuộc Claude Code/Codex bạn cắm vào — và chi phí subscription/token nhân theo số agent song song.
- Bot chạy trên máy bạn/remote bằng quyền của bạn: Slack/Linear/GitHub là bề mặt tấn công; README có mục Security cho bots, nhưng phải tự đọc allowlist/quyền.
- "Computer use" cho agent điều khiển app desktop/browser ngoài: rủi ro thao tác sai, cần giám sát.
- Telemetry: README dẫn trang privacy & telemetry, có cách opt out — đọc trước khi dùng trong doanh nghiệp.
- Tên `orca` trên Homebrew trùng cask của Plotly — README cảnh báo phải dùng tên đầy đủ.
- Mobile app/APK tải ngoài store: cần kiểm nguồn.

## Dùng được cho code-ladder?

Có, nhưng chủ yếu là **công cụ** và **ví dụ kiến trúc**: repo này đang chạy nhiều agent (lead + worker qua `hc`), nên mô hình worktree + điều khiển từ xa + bot theo trigger rất gần với cách repo này vận hành. Dùng để dạy track `llm` L3 về "agent song song cần cô lập workspace"; không dùng trong pipeline video.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 8 phút
- Tiêu đề: "Hai agent sửa cùng repo: vì sao phải worktree?"
- Dàn ý:
  1. Mồi: hai agent chạy song song trên một thư mục, commit của agent này cuốn file của agent kia.
  2. Hứa: xem xong bạn hiểu mô hình worktree + host remote + bot trigger.
  3. Giải thích + sơ đồ động: điện thoại/Slack → host → nhiều worktree → agent CLI → PR.
  4. Sơ đồ động: git worktree tách nhánh làm việc; merge/PR là chỗ duy nhất chạm nhánh chính.
  5. Code/demo: `brew install --cask stablyai/orca/orca`, rồi `orca worktree create` (chưa chạy thử).
  6. So sánh: Orca vs tmux + `git worktree` tay; vs hermes-agent (agent + gateway).
  7. Lỗi hay gặp: bật bot Slack với quyền rộng; quên chi phí nhân theo số agent; dùng kênh `@rc` chung với stable.
  8. Chốt: song song chỉ an toàn khi cô lập được.
- Sơ đồ động cần vẽ: host ↔ nhiều worktree ↔ git; nhánh "laptop ngủ, host vẫn chạy".

## Nguồn

- https://github.com/stablyai/orca
- https://orca.dev/docs/model/worktrees (đường dẫn theo README, chưa mở)
- https://orca.dev/docs/telemetry (đường dẫn theo README, chưa mở)
