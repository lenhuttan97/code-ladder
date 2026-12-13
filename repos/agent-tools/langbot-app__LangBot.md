# langbot-app/LangBot

- Link: https://github.com/langbot-app/LangBot
- Nhóm: agent-tools · Ngôn ngữ: Python · License: Apache-2.0
- Sao: 24,347 lúc 2026-12-13 · Release / commit mới nhất: v4.12.2 (2026-12-12)
- Đọc ngày: 2026-12-13

## Là gì

LangBot đưa AI agent vào chính các app chat mà cộng đồng/đồng nghiệp đang dùng: Discord, Telegram, Slack, LINE, QQ, WeChat, WeCom, Lark, DingTalk; cộng đồng thêm KOOK, Matrix, Mattermost, Satori, WhatsApp Business Cloud. Một dashboard web quản lý tất cả bot, "processor" (Chat / Agent / Workflow), knowledge base, plugin, MCP server và Skills.

Ba kiểu dùng: trông coi cộng đồng (trả lời câu hỏi từ docs của bạn), trợ lý nội bộ (Slack/Lark tra tài liệu nội bộ), và trả lời khách hàng (knowledge base + WeCom/WeChat Official Account). Có bản cloud và bản tự host.

Điểm đáng chú ý ngoài tính năng: repo **được thiết kế cho code agent vận hành** — có `AGENTS.md`, `skills/` (plugin dev, core dev, e2e test, deploy, MCP), `llms.txt`, MCP server `/mcp`, CLI `lbctl` và MCP server của marketplace. Tức "agent tự cài và tự quản một instance LangBot" là đường chính thức, không phải hack.

## Vấn đề nó giải quyết

Muốn một bot AI trong nhóm chat, người ta thường viết bot riêng cho từng nền tảng: mỗi nền tảng một SDK, một kiểu webhook, một kiểu định dạng tin (ảnh, file, reply, thread). Cộng thêm model (OpenAI/Claude/Gemini/DeepSeek/Qwen/Ollama), knowledge base, rate limit, phân quyền, log. LangBot gom tất cả vào một runtime: adapter nền tảng một bên, provider model một bên, ở giữa là pipeline xử lý (Chat/Agent/Workflow) cấu hình trên web.

## Cách hoạt động

Kiến trúc theo README + docs:
- **Adapter nền tảng**: 9 nền tảng chính thức (có test), 5 adapter cộng đồng (ngoài phạm vi test chính thức). Mỗi adapter lo định dạng tin, streaming, media, reply.
- **Processor**: `Chat` (hội thoại thuần), `Agent` (có tool calling, MCP), `Workflow` (canvas kéo thả; "Workspace assistant" tự dựng flow, chạy test, chờ bạn xác nhận rồi bật).
- **Model provider**: OpenAI, Anthropic, Gemini, DeepSeek, Qwen/Bailian, Zhipu, Moonshot, xAI, Ollama, LM Studio; hoặc nối app có sẵn từ Dify, Coze, n8n, Langflow.
- **Runtime doanh nghiệp**: xử lý exception, rate limit, access control, lọc từ nhạy cảm; log tin nhắn, log model call, usage, success rate, alert; workspace nhiều người với 3 vai trò cố định (cấu hình / vận hành / chỉ đọc); export CSV.
- **Tính năng hội thoại**: multi-turn context, tool calling, ảnh/file, streaming, code sandbox cô lập.
- **Mở rộng**: plugin, MCP server, Skills từ marketplace `space.langbot.app`.

Sơ đồ động gợi ý: bên trái các nền tảng chat (mỗi cái một icon, khác định dạng tin) → hội tụ vào adapter → processor (Chat/Agent/Workflow) → provider model hoặc app Dify/n8n → trả về đúng nền tảng, đúng định dạng. Nhánh phụ vẽ knowledge base và MCP server như hai "nguồn" cắm vào processor.

## Cài đặt và dùng thử

Self-host một dòng (**chưa chạy thử**):

```bash
curl -fsSL https://langbot.app/install.sh | bash
```

Cài `lbctl` (CLI) và chạy LangBot native (tự dựng Python) hoặc Docker, không cần quyền admin; xong mở `http://localhost:5300`, cập nhật bằng `lbctl upgrade`.

Docker Compose (**chưa chạy thử**):

```bash
git clone https://github.com/langbot-app/LangBot
cd LangBot/docker
docker compose --profile all up -d
```

Hoặc dùng cloud `cloud.langbot.app` (free tier có sẵn model của LangBot, QQ nối bằng quét QR). Có template Zeabur/Railway và hướng dẫn Kubernetes.

Yêu cầu: Python (installer tự dựng) hoặc Docker; không cần GPU nếu gọi model qua API. Máy CPU 16 nhân/30 GB RAM: thoải mái; nếu dùng Ollama local thì tải chủ yếu là model.

## Ví dụ cụ thể

README nêu ba kịch bản có link bài viết: dựng bot đa nền tảng trong 5 phút, nối DeepSeek vào WeChat/Discord/Telegram, chạy Dify agent trong Discord/Telegram/Slack, dựng chatbot bằng n8n. Ngoài ra có prompt sẵn cho code agent (đọc `llms.txt` rồi cài/cấu hình/kiểm bằng một tin nhắn thật trên nền tảng đích). Output cụ thể của một lần triển khai không có trong README — (chưa xác minh).

## So sánh

| | LangBot | hermes-agent gateway | Bot tự viết (python-telegram-bot + discord.py…) | Dify |
|---|---|---|---|---|
| Vai trò | Runtime bot đa nền tảng có dashboard | Agent + gateway đa kênh | Mỗi nền tảng một codebase | Nền tảng LLM app |
| Số nền tảng | 9 chính thức + 5 cộng đồng | 25+ | Tuỳ bạn viết | Qua API/bot riêng |
| Workflow | Canvas + Workspace assistant | Cron job của agent | Không | Có |
| Dashboard quản trị | Có (vai trò, log, export) | TUI/desktop | Không | Có |
| License | Apache-2.0 | MIT | – | Apache-2.0 (một phần) |

Dùng LangBot khi: cần bot trong nhiều app chat, có người vận hành không biết code, cần log/phân quyền. Dùng hermes-agent khi: cần agent tự chủ có memory/skill tự sinh. Viết bot tay khi: chỉ một nền tảng, yêu cầu rất riêng.

## Hạn chế và rủi ro

- Apache-2.0, dùng thương mại được; nhưng phần cloud/enterprise là dịch vụ trả tiền, README có nhắc "enterprise support".
- Bản self-host dùng installer `curl | bash`: cần tin nguồn; installer tự dựng Python trên máy bạn.
- Adapter cộng đồng (WhatsApp, Matrix, KOOK…) nằm ngoài phạm vi test — đừng coi là ổn định như 9 nền tảng chính thức.
- Nối WeChat/QQ cá nhân thường vi phạm điều khoản nền tảng; README không bàn rủi ro này (chưa xác minh chính sách từng nền tảng).
- Bot trong chat doanh nghiệp = chạm dữ liệu nội bộ; phải đặt access control, lọc từ nhạy cảm, và giới hạn knowledge base theo vai trò.
- MCP server `/mcp` mở endpoint quản trị bot/plugin/model: API key lộ là mất quyền điều khiển instance.
- Vòng release nhanh (v4.12.2 ngày 2026-12-12) — pin version khi tự host.

## Dùng được cho code-ladder?

Có, hai chỗ: (1) làm ví dụ L3 cho track `nodejs`/`llm` về "một runtime, nhiều adapter" và về việc thiết kế repo cho code agent vận hành (`AGENTS.md`, `skills/`, `llms.txt`, MCP); (2) thực dụng nếu Q muốn bot trả lời trong Discord/Telegram của kênh học tập — dùng knowledge base từ `lesson.md`. Không dùng trong pipeline video.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm (hoặc nodejs nếu nhấn adapter) · Độ dài ước tính: 9 phút
- Tiêu đề: "Một bot, chín app chat: LangBot xử lý khác biệt nền tảng thế nào?"
- Dàn ý:
  1. Mồi: cùng một câu hỏi, mỗi app chat một định dạng tin, một kiểu ảnh, một kiểu reply.
  2. Hứa: xem xong bạn hiểu mẫu thiết kế adapter ↔ processor ↔ provider.
  3. Giải thích + sơ đồ động: các nền tảng hội tụ vào adapter, chia ra processor, rồi provider.
  4. Sơ đồ động: nhánh knowledge base và MCP cắm vào processor; nhánh streaming quay về từng nền tảng.
  5. Code/demo: mở `docker-compose.yml` (profile `all`) và `skills/` của repo (chưa chạy thử).
  6. So sánh: LangBot vs hermes gateway vs tự viết bot bằng `python-telegram-bot`.
  7. Lỗi hay gặp: dùng WeChat/QQ cá nhân mà không đọc điều khoản; để API key MCP hở; dựa vào adapter cộng đồng trong production.
  8. Chốt: giá trị không phải "AI" mà là lớp adapter và vận hành.
- Sơ đồ động cần vẽ: chín nền tảng → adapter → processor → provider, có nhánh knowledge/MCP.

## Nguồn

- https://github.com/langbot-app/LangBot
- https://langbot.app/docs/en/insight/features (đường dẫn theo README, chưa mở)
- https://space.langbot.app/market (đường dẫn theo README, chưa mở)
