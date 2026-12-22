# Plan: các bài L4 của mọi track

- Ngày: 2026-12-22
- Nhánh: `feat/l4-core-lessons`, worktree `.worktrees/l4-core-lessons`, tách từ `master` tại `09889b1`.
- Phạm vi: 121 bài L4 trên 23 track, theo `roadmap/`. `react-native/expo` không có L4. L1, L2, L3 do agent khác viết trên nhánh riêng.
- Quy trình và tiêu chí nhận bài: `docs/lesson-workflow.md`.

## Tiến độ

Track chạy được bằng công cụ có sẵn thì làm trước.

| Track | Bài | Đã xong |
|---|---|---|
| database/core | 033–038 | 6/6 |
| dsa/core | 055–059 | 5/5 |
| git/core | 031–035 | 5/5 |
| python/core | 059–069 | 11/11 |
| nodejs/javascript | 048–050 | 3/3 |
| nodejs/core | 029–032 | 4/4 |
| java/core | 052–061 | 10/10 |
| database/postgresql | 024–029 | 0/6 |
| database/mysql | 021–025 | 0/5 |
| database/redis | 022–025 | 0/4 |
| queue/core | 025–027 | 0/3 |
| queue/rabbitmq | 016–018 | 0/3 |
| queue/kafka | 018–021 | 0/4 |
| llm/core | 044–051 | 0/8 |
| java/spring | 020–022 | 0/3 |
| java/spring-boot | 019–028 | 0/10 |
| python/fastapi | 029–034 | 0/6 |
| python/django | 030–035 | 0/6 |
| nodejs/express | 026–029 | 0/4 |
| nodejs/nestjs | 023–027 | 0/5 |
| react/core | 029–032 | 0/4 |
| react/nextjs | 013–015 | 0/3 |
| react-native/core | 022–024 | 0/3 |

## Quy ước của đợt này

- Khối code và output trong `lesson.md` được sinh từ file trong `code/` và từ kết quả chạy thật.
- `run.sh` so output với `code/expected/` rồi chạy test. Số đo thời gian không đưa vào `expected/` vì mỗi máy mỗi khác.
- Công cụ build nằm ngoài git, ở `.worktrees/.tools-l4/` (bản riêng, không dùng chung với L2).

## Việc cần làm khi gộp nhánh

- `prereqs` của L4 trỏ tới bài L1–L3 trên nhánh khác: gộp theo thứ tự L1, L2, L3, L4.

## Điểm dừng (2026-12-22)

- Xong 44/121 bài, 7 track, đã commit trên nhánh này. Mọi `run.sh` in `PASS`.
- Làm tiếp: `llm/core` 044–051 trước (Q yêu cầu), rồi tới các track còn lại.
- `llm/core`: chưa viết bài nào. Image Docker `ladder-llm:cpu` (Python 3.14, PyTorch 2.16.0 CPU) đã build xong và import được.
- Ví dụ cần PostgreSQL, MySQL, Redis, RabbitMQ, Kafka hoặc framework: chạy trong container Docker (Q đã đồng ý), không cài lên máy.
- Khi đủ 121 bài: merge vào `master`, rồi xóa worktree và nhánh `feat/l4-core-lessons` (Q yêu cầu). Chưa có yêu cầu push.
