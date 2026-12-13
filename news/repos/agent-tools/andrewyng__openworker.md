# andrewyng/openworker

- Link: https://github.com/andrewyng/openworker
- Nhóm: agent-tools · Ngôn ngữ: Python + Rust + TypeScript · License: MIT
- Sao: 23,428 lúc 2026-12-13 · Release / commit mới nhất: v0.3.1 (2026-12-13)
- Đọc ngày: 2026-12-13

## Là gì

OpenWorker là "AI coworker" của Andrew Ng: một desktop app (macOS/Windows) làm việc trên máy bạn — nghiên cứu, viết, review code, chạy task qua GitHub/Slack/email/calendar — kèm **harness SDK** để tự dựng app agent desktop/web.

Ba sản phẩm trong một repo:
- `coworker/` — backend Python: agent engine, model provider, connector, MCP client, memory, automation (dựng trên `aisuite`).
- `harness/` — runtime Rust + SDK Rust/TypeScript (`@openworkerai/harness-sdk` trên npm).
- `surfaces/gui/` — app desktop: React + Tauri; `stt/` — sidecar speech-to-text Rust.

Điểm được nhấn mạnh nhất trong README không phải tính năng mà là **"Governed by design"**: quyền và kiểm toán nằm trong kiến trúc, không phải plugin.

## Vấn đề nó giải quyết

Agent desktop hiện nay thường: khoá model cloud, đưa dữ liệu ra ngoài, hoặc chạy lệnh bằng quyền đầy đủ của người dùng mà không có cổng duyệt. OpenWorker giải quyết bằng ba cam kết: local-first (agent loop, hội thoại, token connector, key model đều ở máy), model tự chọn (cloud hoặc Ollama/LM Studio/llama.cpp/vLLM), và quản trị bốn tầng — hard floor, autonomy leo thang, audit trail, sandbox.

## Cách hoạt động

**Bốn tầng quản trị** (theo README, đáng học nhất):
1. **Hard floors**: một tập thao tác nguy hiểm/không hoàn tác được là **chỉ người** — không mode nào (kể cả auto-approve) hạ được; luôn escalate cho người.
2. **Ladder of earned autonomy**: mặc định mọi action qua duyệt; một lần duyệt có thể thành standing rule rồi thành allowlist cấu hình — mỗi bước hiện rõ và thu hồi được. Ở auto-approve có **reviewer model** cho qua việc thường và escalate việc không chắc; bị từ chối liên tiếp thì **circuit breaker** dừng reviewer và trả quyền cho người. README tự nói reviewer chỉ là phán đoán, không phải bảo đảm — backstop là hard floor + audit trail.
3. **Audit trail**: mỗi tool call ghi kèm nguồn duyệt (auto / người duyệt / bị từ chối), kèm lý do reviewer, lưu cùng hội thoại.
4. **Sandbox**: lệnh và file tool chạy trong **NVIDIA OpenShell** — một container Linux mỗi agent, chỉ chứa folder của session, không key, không file khác, network theo allowlist. Agent loop, key model, connector nằm **ngoài** tường. Trên macOS dùng sandbox có sẵn của hệ; trên Windows dùng tài khoản local ẩn không thấy profile. Chạy không người trực: yêu cầu duyệt vào inbox, không tự duyệt.

Thành phần khác: 25+ connector (GitHub, Slack, email, calendar…), MCP để thêm tool, automation (morning brief, weekly report) có transcript để review, delegate từ Slack bằng `@OpenWorker` (task chạy trên desktop, trả lời vào thread), và `workerbots` terminal (`workerbots`, `workerbots solo`) cho team agent.

Sơ đồ động gợi ý: app shell (Tauri) → local agent server (Python, aisuite) → tool + connector + model; mọi tool call đi qua "cổng" 4 tầng: hard floor (đỏ, luôn dừng) → approval (vàng) → reviewer (xanh nhạt) → sandbox (hộp kín). Vẽ audit trail như một dòng ghi song song mỗi lần qua cổng.

## Cài đặt và dùng thử

Tải bản build: `https://download.openworker.com/mac` (macOS 12+, ký và notarize, auto-update) hoặc `/windows` (chưa code-sign nên SmartScreen cảnh báo). Mở app, thêm key model hoặc trỏ Ollama.

Chạy từ source (**chưa chạy thử**):

```shell
git clone https://github.com/andrewyng/openworker
cd openworker
bash packaging/setup_dev_env.sh
.venv/bin/python -m coworker.server.run --cwd ~/some/project --port 8765
```

```shell
cd surfaces/gui
npm install
npm run dev        # hoặc npm run tauri dev để chạy app desktop
```

Dùng SDK trong app của bạn (**chưa chạy thử**):

```sh
npm install @openworkerai/harness-sdk
```

Yêu cầu: Python 3.10+, Node 20+, Rust toolchain (cho shell desktop); không cần GPU trừ khi chạy model local lớn. Máy CPU 16 nhân/30 GB RAM: app + Ollama model nhỏ chạy được.

## Ví dụ cụ thể

README có một bài mẫu hoàn chỉnh: chọn model → cấp một folder ghi chú họp → prompt "Read the meeting notes in this folder. Create a one-page brief with the key decisions, open questions and next steps. Save it as `brief.md`. Leave the original notes unchanged and ask before writing the brief." → duyệt request ghi file → mở `brief.md`, rồi nói tiếp "Make the next steps more specific, and flag anything without an owner." Đây là ví dụ có cổng duyệt + giữ file gốc, đúng tinh thần thiết kế.

## So sánh

| | openworker | hermes-agent | orca | Claude Desktop + MCP |
|---|---|---|---|---|
| Loại | Desktop agent + harness SDK | Agent + gateway | IDE điều khiển agent CLI | App + connector |
| Quản trị | 4 tầng trong kiến trúc | approval, pairing, container | Tuỳ agent | Tuỳ app |
| Sandbox | OpenShell/macOS/Windows | 6 backend terminal | Không có sẵn | Không |
| Model | Cloud + local | Cloud + local | Agent bạn cắm | Chỉ Anthropic |
| Dùng lại được | Có SDK (Rust/TS) | Không | Không | Không |

Dùng openworker khi: muốn một app agent local-first, có SDK để dựng sản phẩm riêng, và quan tâm mô hình quản trị. Dùng hermes-agent khi: cần agent 24/7 trên VPS có memory. Dùng orca khi: đã có agent CLI và cần UI/worktree.

## Hạn chế và rủi ro

- MIT; nhưng đang **open beta** (v0.3.1): API của harness SDK có thể đổi.
- Windows build chưa code-sign — SmartScreen cảnh báo; phải tin nguồn tải.
- Reviewer model trong auto-approve vẫn có thể cho qua việc sai; README tự nói "verdicts are judgments, not guarantees" — hard floor mới là chốt.
- Connector OAuth cần một service cloud nhỏ để broker handshake (README nói rõ) — không hoàn toàn 100% offline nếu dùng connector.
- Sandbox chỉ bảo vệ lệnh/file tool trong session; agent loop và key nằm ngoài tường — prompt injection vẫn có thể đọc dữ liệu trong context.
- PR policy: repo đang phát triển theo danh sách nội bộ, có thể từ chối PR trùng hướng đang làm.
- Chưa có benchmark độc lập (chưa xác minh).

## Dùng được cho code-ladder?

Có, hai chỗ: (1) **mẫu kiến trúc quản trị** rất tốt để dạy track `llm` L3–L4 — bốn tầng (hard floor / autonomy ladder / audit / sandbox) là khung trả lời "làm sao cho agent tự chạy mà không phá máy"; (2) là ví dụ "harness SDK" (Rust engine + TS SDK) để so sánh với aisuite. Không dùng trong pipeline video.

## Ý tưởng video

- Loại: tech · Level: L3 · Track: llm · Độ dài ước tính: 11 phút
- Tiêu đề: "Cho agent tự chạy mà không phá máy: bốn tầng quản trị của OpenWorker"
- Dàn ý:
  1. Mồi: prompt injection trong một file README khiến agent chạy `rm -rf` — sandbox có cứu được không?
  2. Hứa: xem xong bạn có khung 4 tầng để thiết kế quyền cho agent.
  3. Giải thích + sơ đồ động: hard floor → approval → reviewer → sandbox, mỗi tầng một màu.
  4. Sơ đồ động: audit trail ghi song song; circuit breaker khi bị từ chối liên tiếp.
  5. Code/demo: bài "meeting notes → brief.md" với cổng duyệt ghi file (chưa chạy thử).
  6. So sánh: openworker vs hermes-agent vs orca ở tầng quyền; vì sao "auto-approve" không bao giờ được hạ hard floor.
  7. Lỗi hay gặp: tin reviewer model là bảo đảm; cấp cả home directory cho session; để connector token ra ngoài secret store.
  8. Chốt: quyền phải nằm trong kiến trúc, không trong prompt.
- Sơ đồ động cần vẽ: 4 cổng + audit trail + hộp sandbox chỉ chứa folder session.

## Nguồn

- https://github.com/andrewyng/openworker
- https://github.com/andrewyng/openworker/blob/main/docs/openshell.md (đường dẫn theo README, chưa mở)
- https://github.com/andrewyng/aisuite (đường dẫn theo README, chưa mở)
