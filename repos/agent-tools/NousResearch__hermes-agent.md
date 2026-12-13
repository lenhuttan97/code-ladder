# NousResearch/hermes-agent

- Link: https://github.com/NousResearch/hermes-agent
- Nhóm: agent-tools · Ngôn ngữ: Python · License: MIT (theo README + badge; GitHub API báo NOASSERTION)
- Sao: 271,467 lúc 2026-12-13 · Release / commit mới nhất: v1.0.3 (2026-12-12), commit cuối 2026-12-13
- Đọc ngày: 2026-12-13

## Là gì

Hermes Agent là một coding/general agent mã nguồn mở của Nous Research, tự chạy trên máy hoặc VPS, có "learning loop": tự tạo skill từ kinh nghiệm, tự sửa skill khi dùng, tìm lại phiên cũ bằng FTS5 + tóm tắt bằng LLM, và dựng dần mô hình về người dùng qua các phiên (dùng Honcho).

Nó không bám vào laptop: cùng một agent trả lời qua CLI (TUI), Telegram, Discord, Slack, WhatsApp, Signal, Email… qua một gateway process; chạy được trên 6 backend terminal (local, Docker, SSH, Modal, Daytona, Vercel Sandbox).

Model tuỳ chọn: Nous Portal, OpenRouter, OpenAI, endpoint riêng; đổi bằng `hermes model`, không sửa code. Theo docs kiến trúc: 70+ tool trong ~28 toolset, 25+ adapter nền tảng nhắn tin, khoảng 25.000 test trong ~1.250 file.

## Vấn đề nó giải quyết

Coding agent phổ biến bị ba giới hạn: (1) chỉ sống trong một terminal trên một máy; (2) quên sạch sau mỗi phiên, phải dạy lại quy trình; (3) khoá vào một nhà cung cấp model. Hermes giải quyết bằng: gateway đa nền tảng (nhắn tin từ điện thoại, việc chạy trên VM), memory + skill tự sinh, và lớp provider resolver đổi model không đổi code.

## Cách hoạt động

Theo docs kiến trúc (`developer-guide/architecture`):
- Entry point: CLI (`cli.py`), Gateway (`gateway/run.py`), ACP (`acp_adapter/` cho VS Code/Zed/JetBrains), batch runner, API server, thư viện Python.
- Lõi: `AIAgent` (`run_agent.py`, vòng lặp ở `agent/conversation_loop.py` + `agent/turn_*.py`) gồm prompt builder (`agent/prompt_builder.py`), provider resolution (`hermes_cli/runtime_provider.py`), tool dispatch (`model_tools.py`), registry (`tools/registry.py`).
- Ba API mode: chat_completions, codex_responses, anthropic_messages; prompt caching của Anthropic (`agent/prompt_caching.py`), nén context (`agent/context_compressor.py`).
- Lưu phiên: SQLite + FTS5 (`persistence/`, `gateway/session.py`), có lineage cha/con khi nén.
- Gateway: long-running, 25+ adapter (telegram, discord, slack, whatsapp, matrix, feishu, signal, teams… nằm ở `plugins/platforms/`), phân quyền allowlist + DM pairing, hook, cron tick.
- Cron: job là "task của agent" (không phải shell), lưu JSON, đính skill, giao kết quả về nền tảng.
- Skill: `skills/` (bundled), `optional-skills/` (cài thêm), theo chuẩn agentskills.io; có Skills Hub.
- Subagent: `tools/delegate_task_tool.py` + `agent/subagents/`; script Python gọi tool qua RPC.

Sơ đồ động gợi ý: hai làn — (a) người dùng gõ trong TUI, (b) người dùng nhắn Telegram; cả hai đi vào `AIAgent` (cùng một lớp), rồi toả ra tool backends (terminal 6–7 backend, browser 5, web 4, MCP động); kết quả lưu SQLite+FTS5; nhánh "learning loop": sau task phức tạp, một skill mới được ghi vào `~/.hermes/skills/`.

## Cài đặt và dùng thử

Linux/macOS/WSL2 (**chưa chạy thử**):

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

Sau đó:

```bash
source ~/.bashrc
hermes            # bắt đầu chat
hermes setup      # wizard cấu hình
hermes gateway    # bật gateway nhắn tin
```

Yêu cầu theo README: installer kéo Python 3.14, Node.js, npm, pnpm, ripgrep, FFmpeg; Windows native có bản PowerShell, Android/Termux có APT repo. Không cần GPU nếu gọi model qua API — máy CPU 16 nhân/30 GB RAM chạy tốt; chỉ khi tự host model mới cần GPU.

## Ví dụ cụ thể

README nêu luồng thật: `hermes gateway setup` + `hermes gateway start`, rồi nhắn bot trên Telegram; lệnh `/model`, `/skills`, `/compress`, `/insights [--days N]` dùng chung ở CLI và nền tảng nhắn tin. Migration: `hermes import-agent openclaw --dry-run` xem trước, bỏ `--dry-run` để nhập SOUL.md, MEMORY.md, skills, allowlist lệnh, cấu hình nền tảng (và API key chỉ khi thêm `--migrate-secrets`). Output cụ thể của một lần chạy không có trong README — (chưa xác minh).

## So sánh

| | hermes-agent | t3code (pingdotgg) | Claude Code + context-mode |
|---|---|---|---|
| Vai trò | Agent đầy đủ, có gateway đa nền tảng | Control plane cho agent có sẵn | Agent + plugin giữ context |
| Bộ nhớ | Skill tự sinh + memory + FTS5 phiên cũ | Không (dùng agent gốc) | Index output tool |
| Nơi chạy | 6 backend terminal, VPS, serverless | Máy bạn + remote | Máy bạn |
| Model | Đổi bằng `hermes model` | Dùng subscription agent có sẵn | Theo agent |

Dùng Hermes khi: muốn một agent tự chủ, chạy 24/7 trên VPS, điều khiển qua chat, có memory dài hạn. Dùng t3code khi: đã quen Claude Code/Codex và chỉ cần UI điều khiển. Dùng Claude Code + plugin khi: chỉ làm việc trên một máy.

## Hạn chế và rủi ro

- License: README và badge ghi MIT, GitHub API trả NOASSERTION — kiểm file `LICENSE` trước khi dùng thương mại (chưa xác minh chênh lệch này).
- README có ghi chú fork: bản fork phải tự tạo Google Cloud OAuth client, không dùng Client ID của Nous; fork không được cấp "Connect with Gemini" nếu Google chưa duyệt.
- Rủi ro bảo mật lớn: agent chạy lệnh trên máy/VM của bạn, gateway mở ra nền tảng nhắn tin. Docs có mục Security (command approval, DM pairing, container isolation) nhưng mặc định vẫn phải cấu hình cẩn thận.
- "Learning loop" ghi skill/memory tự động: cần review định kỳ, nếu không sẽ tích tụ tri thức sai.
- Repo rất lớn (khoảng 25.000 test), nhiều subsystem: chi phí học cao.
- Cài bằng `curl | bash` — cần tin nguồn; README có mục xử lý antivirus báo nhầm `uv.exe`.
- Windows native vẫn còn mục troubleshooting riêng (README mời báo bug).

## Dùng được cho code-ladder?

Có, nhưng chọn lọc: dùng làm ví dụ L3–L4 cho track `llm` (agent loop, provider resolution, gateway, memory, cron) — đây là một trong ít repo công khai có kiến trúc agent đầy đủ kèm docs nội bộ. Với công việc hằng ngày của repo này thì không cần: đang chạy OpenCode + Claude Code.

## Ý tưởng video

- Loại: tech · Level: L3 · Track: llm · Độ dài ước tính: 13 phút
- Tiêu đề: "Một agent, nhiều cửa vào: Hermes Agent hoạt động thế nào?"
- Dàn ý:
  1. Mồi: cùng một agent, bạn nhắn Telegram trong khi nó đang chạy trên VPS — làm sao?
  2. Hứa: xem xong bạn hiểu kiến trúc agent loop, gateway và vòng học skill.
  3. Giải thích + sơ đồ động: hai làn vào (TUI, Telegram) hội tụ vào `AIAgent`.
  4. Sơ đồ động: `AIAgent` → provider resolution → tool dispatch → backend (terminal/browser/MCP) → SQLite+FTS5.
  5. So sánh: hermes vs t3code vs Claude Code + plugin — ai giữ memory, ai chỉ là UI.
  6. Code/demo: mở `tools/registry.py` và `agent/prompt_builder.py` (đọc theo docs, chưa chạy).
  7. Lỗi hay gặp: bật gateway mà không đặt allowlist; tin "learning loop" mà không review skill; fork dùng OAuth client của Nous.
  8. Chốt: agent bền vững cần memory + nhiều cửa vào + không khoá model.
- Sơ đồ động cần vẽ: hai đường vào → agent loop → tool backends; nhánh learning loop ghi skill/memory.

## Nguồn

- https://github.com/NousResearch/hermes-agent
- https://hermes-agent.nousresearch.com/docs/developer-guide/architecture
- https://hermes-agent.nousresearch.com/docs/ (trang docs, theo README)
