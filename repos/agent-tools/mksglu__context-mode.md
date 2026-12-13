# mksglu/context-mode

- Link: https://github.com/mksglu/context-mode
- Nhóm: agent-tools · Ngôn ngữ: JavaScript · License: ELv2 (source-available; GitHub API báo NOASSERTION)
- Sao: 38,605 lúc 2026-12-13 · Release / commit mới nhất: v2.2.18 (2026-12-13)
- Đọc ngày: 2026-12-13

## Là gì

Context Mode là plugin local cho coding agent, giữ output của tool **ngoài** context window: agent chạy việc trong một sandbox, output đầy đủ vào index SQLite trên máy, agent chỉ nhận phần nó hỏi. Plugin đi kèm 9 MCP tool (`ctx_execute`, `ctx_batch`, `ctx_index`, `ctx_search`, `ctx_resume`, `ctx_stats`, `ctx_doctor`, `ctx_upgrade`, `ctx_purge`) và 11 harness (Claude Code, Codex, Gemini CLI, Qwen Code, Pi, OMP, OpenCode, Copilot CLI, Kiro, VS Code, ZCode).

README công bố số đo: trên 36 dòng bench có ≥10 KB output thô, câu trả lời trung vị nhỏ hơn **99,4%**; một phiên debug 281.261 B thô còn 3.266 B trong context (khoảng 70K → 817 token, ước tính 4 B/token).

Có một sản phẩm riêng là **Context Mode Gateway** (hosted, có subscription) làm việc tương tự ở mức toàn bộ cuộc hội thoại; plugin local thì hoàn chỉnh một mình.

## Vấn đề nó giải quyết

Agent đọc file, chạy lệnh, fetch trang — mọi kết quả đổ vào context window. Một lần `cat` file 1 MB hoặc một log npm dài làm context đầy, agent phải compaction, mất chi tiết, tốn token. Cách cũ: dặn agent "đừng đọc cả file" (không hiệu quả), hoặc tự viết grep/head (mất thông tin). Context Mode chặn ở tầng hook: thấy lệnh sẽ sinh output lớn thì không cho chạy, chỉ cho chạy qua `ctx_execute`/`ctx_batch`/`ctx_index`, output vào index, agent nhận snippet.

## Cách hoạt động

Chuỗi theo README (`docs/how-it-works` + mã trong `src/core/`):
1. Cài: lệnh của từng agent thêm MCP server + hook + skill (`ctx-doctor`, `ctx-stats`, `ctx-upgrade`); `context-mode setup` vá phần thiếu.
2. `SessionStart` mở database của project; phiên cũ thì gợi ý gọi `ctx_resume` (`src/core/hooks/dispatch.ts`).
3. `PreToolUse` kiểm theo thứ tự cố định: deny list của người dùng → WebFetch/curl/wget → lệnh build có HTTP → `Read` cả file vượt `OUTPUT_CAP` (16.384 B) → lệnh dump một file (`cat`, `tail`) (`src/core/policy/decide.ts`).
4. Khi khớp, hook chặn và trả về **đúng tên lệnh `ctx_*` cần dùng** kèm tham số (`src/core/policy/read-deny.ts`).
5. Sandbox = "Code Mode": agent gửi một script ngắn, chỉ phần script in ra quay về (`src/core/tools/execute.ts`); timeout `EXEC_TIMEOUT_MS` = 600.000 ms.
6. Index: output chia chunk ≤ `MAX_CHUNK_BYTES` (4.096 B), mỗi chunk vào hai bảng SQLite FTS5 (Porter-stemmed cho từ, trigram cho path/tên) (`src/core/store/fts.ts`).
7. Search: BM25 trên hai bảng, hợp nhất bằng Reciprocal Rank Fusion (`RRF_K` = 60), snippet ≤ 800 B (`src/core/tools/search.ts`).
8. Trên host chạy tool trước rồi mới hook: `PostToolUse` thay output > `REPLACE_TRIGGER_BYTES` (4.096 B) bằng các chunk khớp nhất + một dòng `ctx_search`.
9. Journal + compaction: sau compaction agent nhận state block ≤ `STATE_BUDGET` (2.048 B), dòng dài thành con trỏ `ctx_resume(seq)`.

Sơ đồ động gợi ý: một ống ba nhánh — (a) tool call thường, (b) hook chặn và đổi thành `ctx_execute`, (c) output lớn chảy vào SQLite (hai bảng FTS5) rồi agent chỉ nhận snippet. Vẽ con số byte ở mỗi mũi tên (1.039.898 B → 254 B là ví dụ trong README).

## Cài đặt và dùng thử

Claude Code (**chưa chạy thử**):

```sh
claude plugin marketplace add mksglu/context-mode
claude plugin install context-mode@context-mode
```

OpenCode (**chưa chạy thử**, lệnh trong block riêng của README — chưa đọc chi tiết).

Yêu cầu: Node 24.15.0+; trên Windows cần Git for Windows (shell tool chạy trong Git Bash). Gói npm tên `context-mode`. Không cần GPU: chạy tốt trên CPU 16 nhân/30 GB RAM; tải chính là SQLite FTS5 + sandbox process.

## Ví dụ cụ thể

README in hai lời gọi thật (Claude Code 2.1.312, Context Mode 2.0.0-next.26):
- `ctx_execute` trên 5.000 JSON record (1.039.898 B): agent nhận **254 B** — `{"total":5000,"longest":{...},"titlesContainingEst":892}`.
- `ctx_index` trên `docs/how-it-works.md` (11.577 B): trả về `Indexed 1 source(s), 17 chunk(s) from s1. Label: how-it-works.md` (64 B).
- `ctx_batch` trên log npm + git log (228.881 B thô): agent nhận 8.667 B là phần khớp hai query `cache miss` và `feat commit`.

## So sánh

| | context-mode | Ponytail | Không plugin, tự grep/head |
|---|---|---|---|
| Việc chính | Giữ output tool ngoài context | Viết ít code hơn | Tự cắt output bằng tay |
| Cơ chế | Hook + sandbox + SQLite FTS5 | Prompt + skill | Kinh nghiệm người dùng |
| Số đo | Bench 36 dòng, 99,4% giảm byte | Bench 39 task | Không |
| Đa harness | 11 | ~20 | – |

Dùng context-mode khi: phiên hay bị compaction vì output tool lớn, hoặc cần tra lại output cũ. Dùng Ponytail khi: muốn agent viết ít code. Không dùng cả hai khi: máy/harness không cài được hook — khi đó phải dặn agent đọc theo dòng.

## Hạn chế và rủi ro

- **License ELv2** (source-available, không phải OSI): được dùng miễn phí, nhưng có giới hạn (không bán lại như dịch vụ…). README ghi "free forever" nhưng điều khoản ELv2 do Elastic quy định — đọc `LICENSE` trước khi dùng thương mại (chưa xác minh chi tiết).
- "Sandbox" ở đây **không** phải cách ly bảo mật: README nói rõ code `ctx_execute` chạy trên host, bằng user của bạn, với file/network của bạn; và lệnh do code sinh ra lúc chạy (nối/giải mã chuỗi) có thể lọt khỏi deny list.
- Zero telemetry theo README, có test `D-PRIVACY-NET-1` quét source tìm HTTP client/socket/DNS; chỉ 4 loại network call được liệt kê.
- Phụ thuộc hook của từng agent: nơi không có hook thì chỉ được MCP (giảm hiệu quả).
- Có sản phẩm Gateway trả tiền đứng cạnh — dễ nhầm plugin free với dịch vụ; README phân biệt rõ nhưng vẫn là điểm cần nói khi giới thiệu.
- Dữ liệu index nằm ở `~/.context-mode` (mỗi project một `context.db`): cần `ctx_purge`/backup như mọi dữ liệu nhạy cảm.

## Dùng được cho code-ladder?

Có, rất thực dụng: phiên làm video/lesson trong repo này đọc nhiều file lớn (README trending, log render) — plugin này giữ context cho phần viết. Cũng là ví dụ tốt cho track `llm` (context engineering) và `nodejs` (hook, MCP, SQLite FTS5, RRF).

## Ý tưởng video

- Loại: tech · Level: L2 · Track: llm (và nodejs cho phần hook) · Độ dài ước tính: 10 phút
- Tiêu đề: "Nhét 1 MB log vào agent mà không tốn context: Context Mode làm thế nào?"
- Dàn ý:
  1. Mồi: một lần `cat` file log 1 MB làm agent phải compaction ngay giữa việc.
  2. Hứa: xem xong bạn hiểu hook chặn đọc, sandbox Code Mode và index FTS5 hoạt động ra sao.
  3. Giải thích + sơ đồ động: ba nhánh tool call — chạy thường, bị đổi thành `ctx_execute`, output lớn vào index.
  4. Sơ đồ động: 1.039.898 B → chunk 4 KB → hai bảng FTS5 → BM25 + RRF → 254 B về agent.
  5. Code/demo: chiếu `src/core/policy/decide.ts` và `src/core/store/fts.ts` (đọc, không chạy).
  6. So sánh: context-mode vs tự grep/head vs Ponytail (một bên cắt context, một bên cắt code).
  7. Lỗi hay gặp: tưởng sandbox là cách ly bảo mật; ELv2 không phải MIT; quên `ctx_purge` dữ liệu nhạy cảm.
  8. Chốt: context window là tài nguyên; giữ nó sạch là một kỹ năng thiết kế.
- Sơ đồ động cần vẽ: chuỗi byte thu nhỏ dần qua hook → sandbox → index → snippet, kèm điểm "compaction" hiện state block 2 KB.

## Nguồn

- https://github.com/mksglu/context-mode
- https://github.com/mksglu/context-mode/blob/main/src/core/policy/decide.ts (theo dẫn của README, chưa mở)
- https://contextmode.ai/docs/engine/how-it-works (đường dẫn theo README, chưa mở)
