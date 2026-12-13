# google-labs-code/stitch-skills

- Link: https://github.com/google-labs-code/stitch-skills
- Nhóm: agent-skills · Ngôn ngữ: TypeScript · License: Apache-2.0
- Sao: 17,965 lúc 2026-12-13 · Release / commit mới nhất: v1.0 (2026-05-18), commit cuối 2026-12-12
- Đọc ngày: 2026-12-13

## Là gì

Bộ 16 Agent Skill cho Google Stitch (công cụ sinh thiết kế UI của Google), đóng thành ba plugin: `stitch-design` (6 skill), `stitch-build` (5 skill), `stitch-utilities` (5 skill). Mọi skill gọi Stitch qua MCP server `https://stitch.googleapis.com/mcp`, nên agent không cần mở trình duyệt Thao tác UI.

Luồng điển hình: sinh screen trong Stitch → trích `DESIGN.md` (design system) → chuyển screen thành component React / React Native / dashboard Vite+TanStack Query / shadcn-ui, hoặc render video walkthrough bằng Remotion.

Repo theo chuẩn Agent Skills mở (agentskills.io), nên README liệt kê cài cho Antigravity, Claude Code, Codex, Cursor, GitHub Copilot, OpenCode. README ghi rõ: "This is not an officially supported Google product".

## Vấn đề nó giải quyết

Chuyển từ bản thiết kế sang code vẫn là việc tay: designer đưa Figma/ảnh, dev dựng lại component, design token bị lệch giữa các screen. Stitch sinh được screen nhưng không tự sinh code chuẩn của repo. Trước đây người ta chép tay từng screen, hoặc nhờ agent đọc ảnh rồi đoán token. Bộ skill này đóng gói ba việc: lấy code/HTML có sẵn đưa ngược vào Stitch, trích design system thành `DESIGN.md`, và sinh component từ screen đã có với validation.

## Cách hoạt động

Ba tầng, mỗi skill một thư mục `skills/<name>/` gồm `SKILL.md` (mission control), `scripts/` (validation + networking), `resources/` (checklist, style guide), `examples/` (mẫu hợp lệ để so).

- `stitch-design`: `code-to-design` (frontend code → Stitch design, qua extract HTML + design system + upload), `generate-design`, `manage-design-system`, `extract-design-md`, `extract-static-html`, `upload-to-stitch`.
- `stitch-build`: `react-components`, `react-native`, `react-vite-dashboard`, `remotion` (video walkthrough từ Stitch project), `shadcn-ui`.
- `stitch-utilities`: `design-md`, `enhance-prompt`, `site-md` (viết "constitution" SITE.md cho Build Loop), `stitch-loop` (site nhiều trang từ một prompt), `taste-design`.

Skill phụ thuộc nhau: `code-to-design` gọi lần lượt `extract-static-html` → `extract-design-md` → `upload-to-stitch` (README cảnh báo nếu cài lẻ phải cài đủ dependency).

Sơ đồ động gợi ý: repo code (React) → `extract-static-html` (HTML tĩnh, inline CSS/ảnh) → `extract-design-md` (`DESIGN.md`) → `upload-to-stitch` → Stitch project → `generate-design` (sửa/biến thể) → `react-components` (component + validation token) → app. Vẽ mỗi mũi tên là một skill, một màu cho "file sinh ra".

## Cài đặt và dùng thử

Cần API key Stitch (hoặc OAuth/Google Cloud) và MCP server. Ví dụ Claude Code (**chưa chạy thử**):

```bash
claude mcp add --transport http stitch https://stitch.googleapis.com/mcp \
  --header "X-Goog-Api-Key: YOUR_STITCH_API_KEY" \
  --scope user
```

Cài skill (**chưa chạy thử**):

```bash
npx skills add google-labs-code/stitch-skills --skill '*'
npx plugins add google-labs-code/stitch-skills --target claude-code
```

Yêu cầu: Node (cho `npx`), một agent đọc skill, tài khoản/API key Stitch — tức là phải gọi dịch vụ đám mây của Google, không chạy offline. Về máy: phần tính toán nặng ở Stitch, nên CPU 16 nhân/30 GB RAM không GPU rời là đủ; chất lượng screen do Stitch sinh, không do máy bạn.

Lưu ý OpenCode (README nêu): OpenCode không dùng marketplace plugin; 8/16 skill có tên dạng `stitch::…` phải đổi `name` frontmatter và tên thư mục thành kebab-case mới load được.

## Ví dụ cụ thể

README có prompt mẫu kèm mục đích, ví dụ: "Convert all screens in Stitch project `projects/123` to React components" (`react-components`), "Upload the frontend code at `/path/to/dashboard` into a Stitch project named 'Dashboard-Migration-2026'" (`code-to-design`), "Generate a walkthrough video of the Stitch project `projects/456`" (`remotion`). Output cụ thể (file sinh ra, số component) không có trong README — (chưa xác minh).

## So sánh

| | stitch-skills | Ponytail / superpowers | Làm tay với Figma + agent |
|---|---|---|---|
| Việc chính | Sinh/chuyển thiết kế UI thành code | Viết code ít hơn / quy trình phát triển | Chép tay từ design |
| Phụ thuộc ngoài | Stitch MCP + API key Google | Không | Figma + mắt người |
| Có validation | Có (scripts trong từng skill) | Review/audit theo skill | Không |
| Chạy offline | Không | Có | Có |

Dùng stitch-skills khi: bạn đã dùng Google Stitch, cần chuyển screen sang React/React Native và giữ design token nhất quán. Dùng agent + Figma MCP khi: thiết kế nằm ở Figma. Dùng Ponytail khi: chỉ cần sửa code có sẵn cho gọn, không cần sinh UI mới.

## Hạn chế và rủi ro

- Apache-2.0; Google ghi rõ không phải sản phẩm được hỗ trợ chính thức và **không** thuộc chương trình thưởng lỗ hổng của Google.
- Phụ thuộc dịch vụ ngoài: Stitch API key, quota, giá (README không nêu giá — chưa xác minh).
- Release mới nhất v1.0 từ 2026-05 nhưng commit vẫn về đều (2026-12-12): không có versioning rõ cho từng skill.
- Skill lồng nhau nên cài lẻ dễ hỏng (README cảnh báo).
- OpenCode cần sửa tay frontmatter; tên tool trong hướng dẫn có thể khác builtin (`web_fetch` vs `webfetch`).
- Không có benchmark chất lượng code sinh ra (chưa xác minh).

## Dùng được cho code-ladder?

Có, chủ yếu cho track `react` / `react-native`: đây là ví dụ thật của một pipeline "design → component" có validation và design token. Với pipeline video thì skill `remotion` đáng đọc để so với HyperFrames (Remotion dùng React, khác hướng HTML scene của repo này). Không dùng trực tiếp cho bài học vì phụ thuộc Stitch.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: react · Độ dài ước tính: 8 phút
- Tiêu đề: "Từ screen Stitch tới component React: design token không bị lệch thế nào?"
- Dàn ý:
  1. Mồi: ba screen cùng một design system, dev dựng lại thành ba bộ màu khác nhau.
  2. Hứa: xem xong bạn biết cách đưa design system thành `DESIGN.md` và để agent sinh component theo đó.
  3. Giải thích + sơ đồ động: 16 skill chia ba plugin; mũi tên code → HTML tĩnh → DESIGN.md → Stitch → React.
  4. Code/demo: chiếu prompt "Convert all screens in project 123 to React components" và cấu trúc thư mục một skill (SKILL.md / scripts / resources / examples).
  5. So sánh: stitch-skills và làm tay Figma + agent; và Remotion vs HyperFrames ở tầng render.
  6. Lỗi hay gặp: cài lẻ skill thiếu dependency; OpenCode cần đổi tên skill; commit code chứa API key.
  7. Chốt: design system là hợp đồng giữa design và code.
- Sơ đồ động cần vẽ: chuỗi 4 skill và các artifact (HTML tĩnh, DESIGN.md, project id); nhánh "validation" chặn khi token lệch.

## Nguồn

- https://github.com/google-labs-code/stitch-skills
- https://stitch.withgoogle.com/docs/mcp/setup/ (đường dẫn theo README, chưa mở)
- https://agentskills.io (đường dẫn theo README, chưa mở)
