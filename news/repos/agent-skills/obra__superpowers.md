# obra/superpowers

- Link: https://github.com/obra/superpowers
- Nhóm: agent-skills · Ngôn ngữ: Shell · License: MIT
- Sao: 337,150 lúc 2026-12-13 · Release / commit mới nhất: v7.1.0 (2026-12-12)
- Đọc ngày: 2026-12-13

## Là gì

Superpowers là một bộ skill + phương pháp phát triển phần mềm cho coding agent. Điểm khác biệt so với "prompt hay": nó là một quy trình có thứ tự, mỗi bước là một skill tự kích hoạt theo ngữ cảnh, và mỗi bước tạo ra artifact cho bước sau (spec, plan, worktree, test đỏ, diff đã review).

Theo README, khi bạn nói "làm X", agent không lao vào code: nó lùi lại, hỏi bạn thực sự muốn gì, viết spec thành từng khối dễ đọc, xin xác nhận, rồi mới lập plan và chia task nhỏ tới mức "một junior thiếu kinh nghiệm cũng theo được".

Repo có 15 skill trong `skills/`: brainstorming, writing-plans, executing-plans, using-git-worktrees, subagent-driven-development, dispatching-parallel-agents, test-driven-development, systematic-debugging, verification-before-completion, requesting-code-review, receiving-code-review, finishing-a-development-branch, writing-skills, diagnosing-superpowers, using-superpowers.

## Vấn đề nó giải quyết

Agent giỏi viết code nhanh nhưng kém kỷ luật: nhảy vào sửa, không viết test trước, không đọc lại diff, làm xong một nửa rồi báo "đã hoàn thành". Người dùng phải tự nhắc từng bước bằng prompt thủ công, mỗi phiên một kiểu. Superpowers đóng gói quy trình đó thành skill bắt buộc: agent phải kiểm tra skill trước khi làm, và skill test-driven-development thì **xóa code viết trước khi có test**.

## Cách hoạt động

Luồng trong README:
1. `brainstorming` — hỏi để lấy ý định, phản chiếu lại cho người dùng sửa; thay đổi nhỏ thì design doc ngắn, dự án lớn thì tài liệu thiết kế đầy đủ.
2. `writing-plans` — chia việc thành task nhỏ, mỗi task có đường dẫn file và bước kiểm chứng.
3. `using-git-worktrees` — tạo workspace cách ly trên branch mới, chạy setup, xác nhận baseline test sạch.
4. `subagent-driven-development` hoặc `executing-plans` — một subagent mới cho mỗi task kèm review sau từng task (đắt, kỹ), hoặc làm tuần tự trong một phiên rồi review cả branch (rẻ).
5. `test-driven-development` — RED-GREEN-REFACTOR, chạy test thấy đỏ trước.
6. `requesting-code-review` — review theo plan, báo lỗi theo mức độ; lỗi critical chặn tiến độ.
7. `finishing-a-development-branch` — kiểm test, đưa lựa chọn merge/PR/giữ, dọn worktree.

Hạ tầng: `hooks/session-start` + `hooks/hooks.json` (và `hooks-cursor.json`, `run-hook.cmd` cho Windows) chèn bootstrap `using-superpowers` vào đầu phiên; mỗi harness có thư mục đóng gói riêng (`.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.opencode/`, `.pi/`, `.hermes-plugin/`, `.muse-plugin/`, `.antigravity-plugin/`, `.kimi-plugin/`, `.devin-plugin/`). Test: `tests/` cho hạ tầng plugin, `evals/` dùng harness Quorum của superpowers-evals.

Sơ đồ động gợi ý: một đường ống 7 trạm; ở mỗi trạm có một "cổng" (design được duyệt / plan được duyệt / test đỏ / review không còn lỗi critical); agent là con trỏ chỉ đi tiếp khi cổng mở. Nhánh phụ: subagent được sinh ra ở trạm 4 và biến mất sau review.

## Cài đặt và dùng thử

Claude Code (**chưa chạy thử**):

```
/plugin install superpowers@claude-plugins-official
```

Hoặc marketplace riêng:

```
/plugin marketplace add obra/superpowers-marketplace
/plugin install superpowers@superpowers-marketplace
```

OpenCode (README chỉ cách riêng — tải file INSTALL.md của repo và làm theo), Codex/Cursor/Gemini/Copilot/Qwen/Hermes/Muse/Pi/Devin/Droid/Antigravity/Kimi đều có lệnh riêng trong README.

Yêu cầu: chỉ cần harness đọc được skill; một số harness cần hook. Không yêu cầu GPU: máy CPU 16 nhân/30 GB RAM chạy tốt — chi phí thật là token của agent (subagent làm mỗi task tốn hơn làm tuần tự).

## Ví dụ cụ thể

README dẫn kiểm chứng nhanh: sau khi cài, mở phiên mới và gửi "Let's make a react todo list" — nếu cài đúng, `brainstorming` tự kích hoạt **trước khi** có dòng code nào. Một ví dụ chạy thật khác (input/output cụ thể của một task) không có trong README — (chưa xác minh).

## So sánh

| | superpowers | Ponytail | icm-architect |
|---|---|---|---|
| Trọng tâm | Quy trình từ ý tưởng tới PR | Viết ít code, review/audit | Cấu trúc thư mục làm kiến trúc |
| Đơn vị | 15 skill quy trình | 1 prompt + lệnh | 1 skill + template |
| Có TDD bắt buộc | Có (xóa code viết trước test) | Không (chỉ giữ 1 test nhỏ) | Không (có "check" mỗi bước) |
| Cài cho nhiều harness | ~17 harness | ~20 adapter | Mọi agent đọc file |
| Chi phí token | Cao (subagent + review từng task) | Thấp | Thấp |

Dùng superpowers khi: dự án nhiều bước, cần spec/plan/review, làm một mình mà muốn kỷ luật. Dùng Ponytail khi: chỉ cần diff nhỏ trên codebase có sẵn. Dùng icm-architect khi: cần cấu trúc tri thức cho nhiều người/agent đọc, không cần quy trình phát triển.

## Hạn chế và rủi ro

- MIT, bảo trì rất tích cực (v7.1.0 ngày 2026-12-12).
- Chi phí: `subagent-driven-development` sinh subagent cho từng task, review sau từng task — token cao hơn hẳn cách làm tuần tự (README tự nói "most thorough" so với "cheapest").
- Telemetry: logo trong tính năng "visual companion" của brainstorming được tải từ website và mang version — tắt bằng `SUPERPOWERS_DISABLE_TELEMETRY`; README nói không gửi prompt/project.
- README tự nói không nhận PR skill mới, và không nhận PR do agent viết để sửa issue của người khác.
- Phụ thuộc hook của từng harness: Hermes không có hook sau compaction nên phiên rất dài có thể mất bootstrap (README nêu).
- Không có benchmark độc lập cho "chất lượng phần mềm tốt hơn"; eval hiện có đo hành vi skill, không đo kết quả dự án (chưa xác minh).

## Dùng được cho code-ladder?

Có. Đây là bộ skill đang chạy trong phiên này; repo code-ladder cũng đã có luật brainstorm → spec → plan → checkpoint. Dùng làm chuẩn tham chiếu cho `writing-plans` / TDD khi viết bài track `llm`, và để dạy "agent có quy trình" ở L2–L3.

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm · Độ dài ước tính: 11 phút
- Tiêu đề: "Vì sao agent viết code nhanh mà vẫn hỏng? Superpowers ép nó làm theo 7 bước"
- Dàn ý:
  1. Mồi: agent báo "xong" nhưng test chưa từng chạy đỏ lần nào.
  2. Hứa: xem xong bạn biết quy trình 7 trạm và trạm nào đáng trả token.
  3. Giải thích + sơ đồ động: đường ống 7 trạm với cổng duyệt.
  4. Sơ đồ động: agent chính sinh subagent ở trạm 4, review xong thì subagent biến mất, kết quả quay lại.
  5. Code/demo: chiếu `skills/test-driven-development/SKILL.md` và một vòng RED → GREEN thật (chưa chạy thử).
  6. So sánh: superpowers vs Ponytail — quy trình vs độ tối thiểu; khi nào dùng cái nào.
  7. Lỗi hay gặp: bật subagent cho task 5 phút (tốn token); quên rằng review critical chặn tiến độ; phiên quá dài mất bootstrap.
  8. Chốt: kỷ luật là thứ phải cài, không phải thứ nhắc miệng.
- Sơ đồ động cần vẽ: 7 trạm + cổng duyệt + vòng đời subagent.

## Nguồn

- https://github.com/obra/superpowers
- https://github.com/obra/superpowers/tree/main/skills (danh sách đọc qua GitHub API)
- https://blog.fsck.com/2025/10/09/superpowers/ (đường dẫn theo README, chưa mở)
