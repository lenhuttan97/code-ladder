# DietrichGebert/ponytail

- Link: https://github.com/DietrichGebert/ponytail
- Nhóm: agent-skills · Ngôn ngữ: JavaScript · License: MIT
- Sao: 211,447 lúc 2026-12-13 · Release / commit mới nhất: v5.4.0 (2026-12-12), commit cuối 2026-12-13
- Đọc ngày: 2026-12-13

## Là gì

Ponytail là một skill (một prompt kèm bộ lệnh) đặt vào coding agent để agent viết ít code hơn: trước khi viết, nó dừng ở "nấc thang" đầu tiên còn đúng — việc này có cần tồn tại không, codebase đã có sẵn chưa, thư viện chuẩn làm được chưa, nền tảng có sẵn chưa, dependency đã cài chưa, có viết một dòng được không, cuối cùng mới là viết mức tối thiểu chạy được.

README mô tả nhân vật: một senior dev tóc đuôi ngựa, "bạn đưa 50 dòng, anh ấy không nói gì và thay bằng một dòng". Repo biến nhân vật đó thành prompt, cài được cho khoảng 20 agent (Claude Code, Codex, Cursor, OpenCode, Gemini CLI, Copilot, Kiro, Antigravity, Pi, Hermes Agent…).

Ponytail không chỉ là "viết ít token": rule gốc là chỉ viết thứ task cần, và **không bao giờ cắt** validation ở biên tin cậy, xử lý lỗi, bảo mật, accessibility. Code nhỏ vì cần, không phải vì chơi golf.

Ngoài prompt, repo có bộ lệnh `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`, `/ponytail-gain`, `/ponytail-task-to-pr`, và ở Claude Code có thêm "band" hiện chi phí/token/thời gian ngay trên ô prompt.

## Vấn đề nó giải quyết

Agent thường phình code: xin một date picker thì cài thêm thư viện hoặc tự dựng cả calendar (README dẫn ví dụ 335 dòng), trong khi repo đã có component `Input` và trình duyệt đã có date picker sẵn — ghép lại chỉ 10 dòng. Người review phải đọc diff lớn, tốn token, tốn tiền, nhiều chỗ có thể hỏng. Trước đây người ta xử lý bằng cách viết prompt "hãy viết code ngắn gọn" trong CLAUDE.md/AGENTS.md, nhưng không có quy trình, không có lệnh review/audit và không có số đo.

## Cách hoạt động

- Prompt chính: `skills/ponytail/SKILL.md`; bản rút gọn cho agent đọc file rule là `AGENTS.md`.
- Bộ chuyển adapter theo từng agent: `.claude-plugin/`, `.codex-plugin/`, `.cursor/`, `.opencode/`, `.kiro/`, `.windsurf/`, `.clinerules/`, `pi-extension/`, `plugins/`… Mỗi thư mục chỉ là cách nạp cùng một prompt.
- Lệnh: `commands/*.toml` (ponytail, ponytail-review, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-task-to-pr, ponytail-help).
- Hook Claude Code: `hooks/ponytail-activate.js`, `ponytail-instructions.js`, `ponytail-map.js`, `ponytail-config.js` và cụm `hooks/band/` (đọc session, ghi CSV, dựng dashboard local ở `~/.config/ponytail/band/`).
- Benchmark: `benchmarks/agentic/` (run.py, judge.py, tasks.py, compare.py) chấm 39 task gồm một repo FastAPI + React thật; kết quả để trong `benchmarks/results/`.
- Ví dụ trước/sau: `examples/` (csv-sum, debounce, modal-dialog, rate-limit, url-params…).

Sơ đồ động gợi ý: một "cái thang" 7 nấc; mỗi lần agent gặp yêu cầu, một con trỏ nhảy từ nấc 1 xuống, dừng ở nấc đầu tiên đúng, rồi code sinh ra ở nấc đó; nhánh phụ hiện "vùng cấm cắt" (validation, bảo mật, accessibility) luôn sáng.

## Cài đặt và dùng thử

Claude Code (hai lệnh riêng, **chưa chạy thử**):

```
/plugin marketplace add DietrichGebert/ponytail
```
```
/plugin install ponytail@ponytail
```

Codex (**chưa chạy thử**):

```bash
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

Agent khác: copy `AGENTS.md` vào project, hoặc nhờ agent cài `skills/ponytail/SKILL.md` như một skill; hướng dẫn từng agent ở `INSTALL.md`.

Yêu cầu: không cần config; chỉ cần host đọc được skill/command. Band cần Claude Code 2.1.290+ (không hiện ở chat panel VS Code, cloud session hay `claude -p`). Không có phần cứng đặc biệt: chạy tốt trên máy CPU 16 nhân/30 GB RAM vì toàn bộ là prompt + script Node/Python đọc phiên chat.

## Ví dụ cụ thể

README: "Add a date picker to the frontend". Không có Ponytail: 335 dòng (cài thư viện hoặc tự dựng calendar). Có Ponytail 5: một file 10 dòng, dùng lại `Input` của repo với `type=date`, để trình duyệt lo phần calendar. Ví dụ review thật trong benchmark: một thay đổi đổi tên field làm `src/routes/feed.js` (file không bị sửa trong diff) crash — `/ponytail-review` bắt được vì nó đọc cả code mà thay đổi chạm tới, không chỉ đọc diff.

## So sánh

| | Ponytail | superpowers (obra) | Prompt "viết ngắn gọn" tự chế |
|---|---|---|---|
| Trọng tâm | Viết ít code, review/audit theo rủi ro | Quy trình: brainstorm → plan → TDD → subagent → review | Không có quy trình |
| Có số đo | Có benchmark 39 task, bảng kết quả trong repo | Có eval harness riêng (Quorum) cho hành vi skill | Không |
| Lệnh kèm | review, audit, debt, gain, task-to-pr | plan, worktree, subagent, review | Không |
| Cài cho nhiều agent | Khoảng 20 adapter | Khoảng 17 harness | Copy tay |

Dùng Ponytail khi: codebase đã lớn, agent hay thêm dependency/thư viện, bạn muốn diff nhỏ và có lệnh audit định kỳ. Dùng superpowers khi: bạn cần quy trình từ ý tưởng tới PR (spec, plan, TDD). Dùng cả hai cũng được: Ponytail lo "viết gì", superpowers lo "làm theo thứ tự nào" — README Ponytail không nói về việc kết hợp (chưa xác minh).

## Hạn chế và rủi ro

- MIT, bảo trì rất tích cực (commit trong ngày đọc, release v5.4.0 hôm trước).
- Số liệu benchmark do chính repo công bố (39 task, Opus 5.5, 5 lần chạy mỗi task): đọc như số của tác giả, không phải benchmark độc lập (chưa xác minh).
- Rủi ro thực tế: "lười" có thể thành bỏ qua yêu cầu ngầm; README tự đặt ranh giới (không cắt validation/bảo mật/accessibility) nhưng người dùng vẫn phải review.
- `/ponytail-task-to-pr` tạo PR và chạy vòng review tối đa 10 lượt; nó **không bao giờ merge** — đúng theo thiết kế, nhưng nghĩa là vẫn cần người quyết định.
- Repo tự cảnh báo: chỉ cài từ `DietrichGebert/ponytail` hoặc npm `@dietrichgebert/ponytail`; bản có file `.exe`/`.dll` không phải của tác giả.
- Band ghi số liệu phiên vào `~/.config/ponytail/band/` (local); README không nói có telemetry gửi ra ngoài.

## Dùng được cho code-ladder?

Có, ở hai chỗ:
- Làm việc với agent trong repo này: prompt "nấc thang" hợp với luật ponytail đang dùng; `/ponytail-debt` hữu ích để gom các `shortcut:` comment khi soạn bài.
- Nội dung track `llm` và kỹ năng nghề: đây là ví dụ rõ nhất cho câu "agent viết code ít đi nhờ đâu" — có số đo, có trước/sau, có so sánh.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm (kỹ năng làm việc với agent) · Độ dài ước tính: 9 phút
- Tiêu đề: "Vì sao agent viết 335 dòng khi chỉ cần 10? Cách Ponytail bắt agent viết ít lại"
- Dàn ý:
  1. Mồi: xin agent một date picker, nhận về 335 dòng và một dependency mới.
  2. Hứa: xem xong bạn biết cách đặt "nấc thang" cho agent và đo được code giảm bao nhiêu.
  3. Giải thích + sơ đồ động: cái thang 7 nấc, con trỏ dừng ở nấc đầu tiên đúng.
  4. Vùng cấm cắt: validation, xử lý lỗi, bảo mật, accessibility — vẽ như vùng đỏ không được bước vào.
  5. Code/demo: chiếu `examples/debounce.md` hoặc `url-params.md` (nội dung repo) và so với bản "không skill".
  6. So sánh: Ponytail và superpowers — một bên "viết gì", một bên "làm theo thứ tự nào".
  7. Lỗi hay gặp: lười quá thành bỏ requirement; đọc số benchmark của tác giả như số độc lập.
  8. Chốt: code tốt nhất là code không phải viết; bài sau nói về review diff.
- Sơ đồ động cần vẽ: cái thang 7 nấc + vùng cấm cắt + dòng chảy "yêu cầu → nấc → code".

## Nguồn

- https://github.com/DietrichGebert/ponytail
- https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md (đường dẫn theo README; chưa mở riêng)
- https://github.com/DietrichGebert/ponytail/blob/main/benchmarks/results/2026-10-07-agentic.md (đường dẫn theo README)
- https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md (đường dẫn theo README)
