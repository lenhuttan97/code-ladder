# anthropics/skills

- Link: https://github.com/anthropics/skills
- Nhóm: agent-skills · Ngôn ngữ: Python · License: phần lớn skill Apache-2.0 theo README; repo không khai license trên GitHub API (chưa xác minh cho từng thư mục)
- Sao: 207,656 lúc 2026-12-13 · Release / commit mới nhất: không có release; commit cuối 2026-12-04
- Đọc ngày: 2026-12-13

## Là gì

Repo công khai của Anthropic chứa các Agent Skill mẫu và các skill tạo/sửa tài liệu đang chạy trong sản phẩm Claude. README định nghĩa skill: "folder of instructions, scripts, and resources that Claude loads dynamically" — một thư mục, một file `SKILL.md`, không cần runtime riêng.

Repo cũng là nơi giữ **spec Agent Skills** (`spec/agent-skills-spec.md`) và template skill (`template/`), tức chuẩn mà nhiều repo khác (obsidian-skills, stitch-skills, superpowers…) đang theo.

Nội dung chia bốn nhóm theo README: Creative & Design, Development & Technical, Enterprise & Communication, Document Skills. Các skill tài liệu (`docx`, `pdf`, `pptx`, `xlsx`) là bản "powering Claude's document capabilities", mở theo Apache-2.0.

## Vấn đề nó giải quyết

Trước khi có skill, muốn dạy agent một quy trình người ta nhồi vào system prompt (dài, tốn token mỗi lượt) hoặc viết tool/plugin (phải code, phải cài). Skill giải quyết bằng cách đóng gói hướng dẫn + script + tài nguyên thành thư mục, nạp theo nhu cầu. Repo này là ví dụ chuẩn để trả lời "viết skill thế nào cho đúng" — có spec, template, và các skill đang dùng thật trong sản phẩm.

## Cách hoạt động

Mỗi skill là `skills/<name>/` với `SKILL.md` có YAML frontmatter hai trường bắt buộc: `name` (lowercase, gạch nối) và `description` (nói skill làm gì và khi nào dùng). Phần markdown bên dưới là hướng dẫn, ví dụ, guideline.

Danh sách skill trong `skills/` (đọc qua GitHub API ngày 2026-12-13): `academy-guide`, `algorithmic-art`, `brand-guidelines`, `canvas-design`, `claude-api`, `discernment-nudge`, `doc-coauthoring`, `docx`, `frontend-design`, `internal-comms`, `mcp-builder`, `pdf`, `pptx`, `skill-creator`, `slack-gif-creator`, `theme-factory`, `web-artifacts-builder`, `webapp-testing`, `xlsx`.

Phân phối: repo có `.claude-plugin/` để đăng ký làm plugin marketplace; cài hai gói `document-skills` và `example-skills`. Cũng cài được qua API Skills hoặc upload lên Claude.ai.

Sơ đồ động gợi ý: một lượt chat đi qua "danh mục skill" (name + description) → khi câu hỏi khớp description, cả thư mục skill được nạp → agent làm theo hướng dẫn, gọi script trong thư mục → sinh file. Vẽ rõ: chỉ description luôn nằm trong context, phần còn lại nạp sau (tiết kiệm token).

## Cài đặt và dùng thử

Claude Code (**chưa chạy thử**):

```
/plugin marketplace add anthropics/skills
```

```
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
```

Claude.ai: các skill mẫu đã có sẵn cho gói trả phí. Claude API: xem Skills API Quickstart.

Tạo skill mới: copy `template/`, hoặc dùng `skill-creator`; frontmatter tối thiểu là `name` + `description`.

Yêu cầu: không có yêu cầu phần cứng đặc biệt; skill tài liệu chạy local bằng Python/JS tuỳ skill. Máy CPU 16 nhân/30 GB RAM không GPU rời: chạy được, vì không có model local.

## Ví dụ cụ thể

README dẫn một lệnh dùng thật: sau khi cài `document-skills`, "Use the PDF skill to extract the form fields from `path/to/some-file.pdf`". Output là form field được trích ra (README không in kết quả cụ thể — chưa xác minh).

## So sánh

| | anthropics/skills | obra/superpowers | cursor/plugins |
|---|---|---|---|
| Là gì | Skill mẫu + spec chuẩn | Phương pháp phát triển phần mềm bằng skill | Plugin chính thức cho Cursor |
| Vai trò | Định nghĩa chuẩn (`spec/`, `template/`) | Quy trình (brainstorm → plan → TDD) | Tích hợp SaaS + dev tool |
| Phân phối | Plugin marketplace + API Skills | Marketplace riêng + nhiều harness | Cursor marketplace |
| Đối tượng | Người viết skill, dev dùng Claude | Dev dùng agent | Người dùng Cursor |

Dùng anthropics/skills khi: cần chuẩn để viết skill, hoặc cần skill tài liệu (docx/pdf/pptx/xlsx) đã dùng trong production. Dùng superpowers khi: cần quy trình làm việc. Dùng cursor/plugins khi: cần tích hợp sẵn cho Cursor.

## Hạn chế và rủi ro

- README tự nói các skill "provided for demonstration and educational purposes only" và hành vi thật trong Claude có thể khác.
- License: repo không khai license trên GitHub API; README nói nhiều skill Apache-2.0, đặc biệt bốn skill tài liệu. Từng thư mục phải tự kiểm trước khi dùng thương mại (chưa xác minh toàn bộ).
- Skill `mcp-builder`, `webapp-testing` sinh/chạy code: cần review trước khi chạy trong môi trường thật.
- Không có release/tag: chỉ theo commit, khó pin version.
- Skill tài liệu là bản tham chiếu, không cam kết khớp 100% với sản phẩm.

## Dùng được cho code-ladder?

Có: `spec/agent-skills-spec.md` + `template/` là tham chiếu khi repo này viết skill trong `.claude/skills/`; `frontend-design`, `doc-coauthoring`, `canvas-design` là ví dụ tốt để dạy track `llm`. Bốn skill tài liệu hữu ích khi xuất bài học ra PDF/docx. Không cần cho pipeline video.

## Ý tưởng video

- Loại: beginner · Level: L0 · Track: llm · Độ dài ước tính: 7 phút
- Tiêu đề: "Agent Skill là gì? Một thư mục dạy AI làm đúng việc"
- Dàn ý:
  1. Mồi: cùng một câu hỏi, agent trả lời chung chung; đưa đúng skill thì làm đúng quy trình của công ty bạn.
  2. Hứa: xem xong bạn tự viết được một skill với hai dòng frontmatter.
  3. Giải thích + sơ đồ động: thư mục skill như "quyển sổ tay nghề" agent mở khi đúng việc.
  4. Sơ đồ động: description nằm sẵn trong context; cả thư mục chỉ nạp khi khớp.
  5. Code/demo: mở `docx/SKILL.md` (nội dung repo) và chỉ hai trường `name`, `description`.
  6. So sánh: skill và system prompt dài; skill và plugin/tool.
  7. Lỗi hay gặp: description mơ hồ nên skill không bao giờ được nạp; nhồi cả encyclopedia vào một skill.
  8. Chốt: bốn nhóm skill trong repo; bài sau đi vào một skill cụ thể.
- Sơ đồ động cần vẽ: danh mục description → nạp thư mục → chạy script → tạo file.

## Nguồn

- https://github.com/anthropics/skills
- https://github.com/anthropics/skills/tree/main/skills (danh sách đọc qua GitHub API)
- https://agentskills.io (đường dẫn theo README, chưa mở)
