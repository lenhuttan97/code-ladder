# cursor/plugins

- Link: https://github.com/cursor/plugins
- Nhóm: agent-skills · Ngôn ngữ: TypeScript · License: repo không khai license trên GitHub API (chưa xác minh)
- Sao: 23,926 lúc 2026-12-13 · Release / commit mới nhất: không có release; commit cuối 2026-12-13
- Đọc ngày: 2026-12-13

## Là gì

Đây là nơi Cursor công bố **đặc tả plugin** và các plugin chính thức: mỗi plugin là một thư mục độc lập ở gốc repo, có manifest `.cursor-plugin/plugin.json`. README liệt kê khoảng 321 dòng plugin (đếm theo bảng trong README): plugin do Cursor viết, plugin của cá nhân (Eric Zakariasson, Lauren Tan, Dylan Gattey), và một khối rất lớn `third_party/` — tích hợp Gmail, Google Drive/Sheets/Slides, GitHub, Slack… tới Salesforce, SAP, Netsuite, Binance, Wolfram, Strava.

Nhóm plugin dev-tool đáng chú ý: `thermos` (review branch kiểu "thermo-nuclear": audit bảo mật/đúng đắn, rubric chất lượng gắt, subagent song song), `orchestrate` (fan task lớn ra nhiều cloud agent), `pstack` / `dyl-stack` (workflow agent viết ít code nhưng chất), `ralph-loop` (vòng lặp tự tham chiếu), `advisor` (hỏi model mạnh hơn trước quyết định lớn), `create-plugin` (scaffold plugin mới), `cli-for-agent` (mẫu thiết kế CLI để agent chạy được).

Repo này là "chợ plugin" chứ không phải framework: giá trị đọc là đặc tả manifest + cách viết skill/agent/command cho một harness cụ thể.

## Vấn đề nó giải quyết

Mỗi agent (Cursor, Claude Code, Codex) có cách đóng gói năng lực riêng: Cursor dùng `.cursor-plugin/`, Claude Code dùng `.claude-plugin/`, Codex dùng marketplace của nó. Người dùng Cursor trước đây phải tự viết rule/skill hoặc cài MCP server từng cái, mỗi cái một kiểu cấu hình. Repo này chuẩn hoá: một manifest, một thư mục, cài từ marketplace; và các plugin tích hợp bọc MCP server của bên thứ ba để người dùng không phải tự cấu hình.

## Cách hoạt động

Cấu trúc một plugin: `<name>/.cursor-plugin/plugin.json` (+ `plugin.json` ở một số plugin), kèm `skills/` (mỗi skill một `SKILL.md`), `agents/`, `commands/`, `docs/`. Có `schemas/` cho manifest và `scripts/` để kiểm/validate.

Ví dụ trong `harness/pstack/claude-code/`: `plugin.json`, `agents/*.md` (comment-sicko, poteto-agent), `skills/<name>/SKILL.md` (architect, arena, blast-radius, correct, figure-it-out…), `docs/guide/01-setup.md` … `10-recipes-and-pitfalls.md`. Tức cùng một bộ skill có bản đóng gói cho nhiều harness (`harness/<name>/<harness>/`).

Phân nhóm trong README: Utilities, Developer Tools, Productivity, Integrations, Finance and Legal. Plugin `third_party/*` chủ yếu là cầu nối tới MCP server của dịch vụ tương ứng.

Sơ đồ động gợi ý: người dùng bấm cài trên marketplace → Cursor đọc `plugin.json` → nạp danh mục `skills/*/SKILL.md` (chỉ description nằm sẵn) → khi câu hỏi khớp, skill được nạp → skill gọi MCP server của dịch vụ (một số cần OAuth/đăng nhập) → kết quả về phiên chat. Vẽ hai làn: "plugin trong repo" và "dịch vụ bên ngoài".

## Cài đặt và dùng thử

Không có lệnh cài chung trong README (README chỉ là danh mục + đặc tả). Cách dùng thực tế theo README của từng plugin, hoặc cài từ Cursor Marketplace. Ví dụ muốn tự viết plugin thì dùng plugin `create-plugin` (scaffold + validate).

Yêu cầu: Cursor (hoặc harness tương ứng), một số plugin cần tài khoản dịch vụ và MCP server. Không yêu cầu GPU: máy CPU 16 nhân/30 GB RAM chạy được; phần nặng nằm ở dịch vụ ngoài.

## Ví dụ cụ thể

README mô tả `thermos` là "thermo-nuclear branch review: deep security/correctness audits, harsh code-quality rubrics, parallel subagents, … optional merge-ready PR flows"; `orchestrate` là "fan large tasks out across parallel cloud agents with planners, workers, verifiers, and structured handoffs". Một lần chạy cụ thể (input/output) không có trong README — (chưa xác minh).

## So sánh

| | cursor/plugins | anthropics/skills | obra/superpowers |
|---|---|---|---|
| Vai trò | Đặc tả + chợ plugin cho Cursor | Skill mẫu + spec Agent Skills | Phương pháp phát triển bằng skill |
| Định dạng | `.cursor-plugin/plugin.json` | `SKILL.md` (+ spec chung) | `SKILL.md` + hook theo harness |
| Số lượng | ~321 mục, phần lớn là tích hợp SaaS | 19 skill mẫu | ~15 skill quy trình |
| Đối tượng | Người dùng Cursor | Người viết skill | Dev muốn quy trình |

Dùng cursor/plugins khi: bạn làm việc trong Cursor và cần tích hợp sẵn, hoặc cần mẫu manifest để đóng gói plugin. Dùng anthropics/skills khi: cần chuẩn chung và skill tài liệu. Dùng superpowers khi: cần quy trình từ ý tưởng tới PR và cài cho nhiều harness.

## Hạn chế và rủi ro

- License không khai trên GitHub API và README không nói: từng plugin có thể có license riêng — phải kiểm trước khi dùng thương mại (chưa xác minh).
- Không có release/tag: pin theo commit.
- Phần lớn plugin `third_party/` là cầu nối tới MCP/dịch vụ ngoài: quyền truy cập dữ liệu (Gmail, ngân hàng, chứng khoán, sức khoẻ) do dịch vụ cấp; repo không kiểm chứng hành vi các server đó (chưa xác minh).
- Chất lượng không đều: plugin do cộng đồng viết (Eric Zakariasson, Lauren Tan…) lẫn plugin chính thức; README không phân biệt mức hỗ trợ.
- Mô tả plugin trong README nhắc nhiều tới Grok — dấu hiệu manifest đã mở rộng cho nhiều bot, không chỉ Cursor (chưa xác minh lý do).

## Dùng được cho code-ladder?

Có, như tài liệu tham chiếu cho track `llm`: đây là ví dụ thật về "một manifest, nhiều năng lực", và các plugin như `cli-for-agent`, `advisor`, `thermos` là ý hay để so sánh với skill trong repo này. Không dùng trực tiếp vì repo này chạy OpenCode/Claude Code, không phải Cursor.

## Ý tưởng video

- Loại: tech · Level: L1 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Plugin agent: một file manifest biến agent thành công cụ của bạn"
- Dàn ý:
  1. Mồi: 321 mục trong một repo — Gmail, GitHub, SAP, Binance đều nằm cùng một chỗ.
  2. Hứa: xem xong bạn biết một plugin gồm gì và vì sao manifest quan trọng hơn code.
  3. Giải thích + sơ đồ động: manifest → danh mục skill → nạp skill khi khớp → MCP server bên ngoài.
  4. Code/demo: mở `harness/pstack/claude-code/plugin.json` và `skills/architect/SKILL.md` (nội dung repo).
  5. So sánh: `.cursor-plugin/` và `.claude-plugin/` — cùng ý tưởng, khác tên file.
  6. Lỗi hay gặp: cài plugin chạm dữ liệu thật (mail, tiền) mà không đọc quyền; license từng plugin khác nhau.
  7. Chốt: chuẩn hoá đóng gói thì năng lực mới lan được.
- Sơ đồ động cần vẽ: plugin ↔ harness ↔ MCP server, tách "trong repo" và "dịch vụ ngoài".

## Nguồn

- https://github.com/cursor/plugins
- https://github.com/cursor/plugins/tree/main/harness/pstack/claude-code (đọc qua GitHub API)
