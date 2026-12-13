# obsidianmd/obsidian-skills

- Link: https://github.com/obsidianmd/obsidian-skills
- Nhóm: agent-skills · Ngôn ngữ: Shell · License: MIT
- Sao: 58,511 lúc 2026-12-13 · Release / commit mới nhất: 1.2.3 (2026-11-25), commit cuối 2026-11-26
- Đọc ngày: 2026-12-13

## Là gì

Bộ skill chính thức của Obsidian dạy agent dùng đúng các định dạng mở của Obsidian: Markdown mở rộng (wikilink, embed, callout, properties), Bases (`.base` — view, filter, formula), JSON Canvas (`.canvas` — node, edge, group), cộng các skill vận hành: `obsidian-cli` (dùng Obsidian CLI, phát triển plugin/theme), `obsidian-headless` (sync/publish vault từ dòng lệnh), `defuddle` (rút markdown sạch từ trang web) và `knap` (render template Markdown từ JSON/CSV).

Một plugin tên `obsidian`, 7 skill. Repo giữ ba manifest cho ba hệ: `.claude-plugin/`, `.cursor-plugin/`, `.antigravity-plugin/` + `gemini-extension.json`; cài được trên Claude, ChatGPT/Codex, Cursor, Copilot, OpenCode, Grok Bot, Hermes, Kiro, Muse.

Điểm đáng chú ý: skills viết theo spec agentskills.io, nên cùng một bộ chạy nhiều nơi — khác với các repo chỉ hỗ trợ một harness.

## Vấn đề nó giải quyết

Agent viết Markdown "chuẩn GitHub" nhưng hỏng trong Obsidian: sai cú pháp wikilink/embed, callout sai kiểu, properties sai YAML, canvas không mở được. Người dùng Obsidian trước đây phải sửa tay từng file hoặc dán mẫu vào prompt. Repo này cấp cho agent đặc tả định dạng + bảng tham chiếu (`references/CALLOUTS.md`, `EMBEDS.md`, `PROPERTIES.md`, `FUNCTIONS_REFERENCE.md`) để sinh đúng ngay lần đầu.

## Cách hoạt động

Mỗi skill là một thư mục `plugins/obsidian/skills/<name>/SKILL.md`, skill phức tạp kèm `references/` (ví dụ `json-canvas/references/EXAMPLES.md`, `obsidian-bases/references/FUNCTIONS_REFERENCE.md`).

Cài đặt theo từng agent: Claude dùng plugin directory hoặc CLI `claude plugin marketplace add obsidianmd/obsidian-skills`; Codex/ChatGPT dùng `codex plugin marketplace add`; Antigravity dùng `agy plugin install <repo url>`; Hermes `hermes plugins install obsidian`; Kiro `kiro-cli powers install obsidian`; Copilot/OpenCode/dùng chung `npx skills add https://github.com/obsidianmd/obsidian-skills`; hoặc copy tay thư mục skill vào `~/.copilot/skills/`…

Phát hành: `scripts/bump.sh patch|minor|major|<version>` cập nhật version trong mọi manifest; `scripts/package-gemini.sh` dựng `obsidian-gemini.tar.gz`. README cảnh báo Gemini CLI chỉ chọn file khi release có **đúng một** file đính kèm, nếu không sẽ rơi về source archive không có manifest Gemini — chi tiết vận hành đáng học khi phát hành plugin đa hệ.

Sơ đồ động gợi ý: một vault Obsidian có 4 loại file (`.md`, `.base`, `.canvas`, và plugin/theme) → mỗi loại có skill tương ứng → agent đọc `SKILL.md` + `references` → ghi file → Obsidian mở đúng. Nhánh phụ: `obsidian-headless` sync/publish không cần app desktop (trừ Muse vì chạy trên cloud của Meta).

## Cài đặt và dùng thử

Claude Code (**chưa chạy thử**):

```sh
claude plugin marketplace add obsidianmd/obsidian-skills
claude plugin install obsidian@obsidian-skills
```

Codex/ChatGPT (**chưa chạy thử**):

```sh
codex plugin marketplace add obsidianmd/obsidian-skills
```

Agent khác (**chưa chạy thử**):

```sh
npx skills add https://github.com/obsidianmd/obsidian-skills
```

Yêu cầu: chỉ cần agent đọc được skill; `obsidian-cli` và `obsidian-headless` cần Obsidian CLI / Obsidian Headless tương ứng. Không cần GPU: CPU 16 nhân/30 GB RAM thừa sức.

## Ví dụ cụ thể

README mô tả output theo từng skill: tạo/sửa "Obsidian Flavored Markdown với wikilink, embeds, callouts, properties"; tạo `.base` "với views, filters, formulas, summaries"; tạo `.canvas` "với nodes, edges, groups"; `defuddle` "extract clean markdown from web pages … removing clutter to save tokens"; `knap` "render Markdown templates from JSON or CSV data … including batch file generation". Ví dụ cụ thể input/output (file trước và sau) không có trong README — (chưa xác minh).

## So sánh

| | obsidian-skills | anthropics/skills | last30days |
|---|---|---|---|
| Miền | Định dạng tài liệu Obsidian | Skill mẫu + spec chung | Nghiên cứu đa nguồn |
| Số skill | 7 | 19 | 1 skill lớn + engine |
| Đa harness | Có (7 hệ, manifest riêng) | Chủ yếu Claude | Nhiều hệ qua `npx skills` |
| Cần dịch vụ ngoài | Không (trừ CLI/headless) | Không | Có (API/session) |

Dùng obsidian-skills khi: agent phải ghi/sửa vault Obsidian hoặc file `.base`/`.canvas`. Dùng anthropics/skills khi: cần chuẩn viết skill và skill tài liệu văn phòng. Dùng last30days khi: cần nghiên cứu nội dung từ mạng xã hội.

## Hạn chế và rủi ro

- MIT; bảo trì đều nhưng nhịp chậm hơn (release 1.2.3 ngày 2026-11-25).
- Muse chạy trên cloud của Meta nên `obsidian-cli` không dùng được; `obsidian-headless` trên Muse phải đăng nhập/sync trong cloud (README nêu).
- `obsidian-headless` đồng nghĩa agent chạm vào vault thật: cần backup trước khi cho agent ghi hàng loạt (README không nói về backup — chưa xác minh).
- Quy trình release Gemini dễ sai (một file đính kèm), ảnh hưởng người dùng Gemini CLI.
- Phụ thuộc tính năng của Obsidian (Obsidian CLI, Headless, Bases) — các tính năng này thay đổi theo phiên bản app.

## Dùng được cho code-ladder?

Có, gián tiếp và khá hợp: repo này dùng Markdown làm nguồn; nếu Q muốn quản lý bài học/ghi chú trong Obsidian thì bộ skill này giúp agent viết đúng cú pháp và tạo canvas sơ đồ. Với pipeline video: `defuddle` hữu ích để lấy nội dung sạch từ trang tài liệu khi soạn `lesson.md`. Không dùng trong code.

## Ý tưởng video

- Loại: tech · Level: L1 · Track: none (công cụ ghi chú) · Độ dài ước tính: 7 phút
- Tiêu đề: "Dạy agent viết đúng Obsidian Markdown, Bases và Canvas"
- Dàn ý:
  1. Mồi: agent viết `[chú thích](note.md)` trong khi vault dùng `[[note]]` — link chết hàng loạt.
  2. Hứa: xem xong bạn biết một plugin 7 skill phục vụ 4 loại file của Obsidian.
  3. Giải thích + sơ đồ động: 4 loại file → 7 skill → ghi file → Obsidian render.
  4. Sơ đồ động: callout/property/canvas node hiện dần đúng cú pháp, so với bản sai.
  5. Code/demo: chiếu `SKILL.md` của `json-canvas` và `references/EXAMPLES.md` (nội dung repo).
  6. So sánh: skill chính thức vs tự dán mẫu vào prompt; và một manifest nhiều harness.
  7. Lỗi hay gặp: cho agent ghi cả vault mà không backup; quên rằng headless trên cloud cần đăng nhập riêng.
  8. Chốt: định dạng mở + đặc tả rõ = agent làm đúng ngay.
- Sơ đồ động cần vẽ: 4 loại file ↔ 7 skill, và đường "defuddle: web → markdown sạch".

## Nguồn

- https://github.com/obsidianmd/obsidian-skills
- https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills (đọc qua GitHub API)
- https://agentskills.io/specification (đường dẫn theo README, chưa mở)
