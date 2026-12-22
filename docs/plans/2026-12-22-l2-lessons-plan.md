# Plan: các bài L2 của mọi track

- Ngày: 2026-12-22
- Nhánh: `feat/l2-core-lessons`, worktree `.worktrees/l2-core-lessons`, tách từ `master` tại `ea80b62`.
- Phạm vi (Q chọn, 2026-12-22): toàn bộ 240 bài L2 trên 24 track, theo `roadmap/`.
- Quy trình và tiêu chí nhận bài: `docs/lesson-workflow.md`.

## Tiến độ

Làm theo thứ tự trong bảng: track khác cần tới, hoặc chạy được bằng công cụ có sẵn, thì làm trước.

| Track | Bài | Đã xong |
|---|---|---|
| database/core | 016–025 | 10/10 |
| dsa/core | 029–045 | 17/17 |
| python/core | 030–050 | 13/21 (còn 038, 040, 041, 044–048: cần cài công cụ) |
| nodejs/javascript | 020–038 | 19/19 |
| java/core | 025–037 | 9/13 (còn 032, 033, 035, 037: cần Maven, Gradle, JUnit) |
| git/core | 015–023 | 9/9 |
| llm/core | 022–033 | 0/12 |
| nodejs/core | 013–021 | 6/9 (còn 014, 017, 020: cần pino, pm2) |
| database/postgresql | 006–014 | 0/9 |
| database/mysql | 006–012 | 0/7 |
| database/redis | 006–013 | 0/8 |
| queue/core | 013–020 | 0/8 |
| queue/rabbitmq | 006–012 | 0/7 |
| queue/kafka | 006–013 | 0/8 |
| java/spring | 007–012 | 0/6 |
| java/spring-boot | 006–012 | 0/7 |
| python/fastapi | 008–017 | 0/10 |
| python/django | 008–018 | 0/11 |
| nodejs/express | 006–018 | 0/13 |
| nodejs/nestjs | 001–011 | 0/11 |
| react/core | 015–021 | 0/7 |
| react/nextjs | 001–006 | 0/6 |
| react-native/core | 008–014 | 0/7 |
| react-native/expo | 004–008 | 0/5 |

## Quy ước của đợt này

- Khối code và output trong `lesson.md` được sinh từ file trong `code/` và từ kết quả chạy thật.
- `run.sh` so toàn bộ output với `code/expected/`. File `broken_*` phải cho đúng thông báo lỗi; file
  `misconception_*` chạy được nhưng cho kết quả sai.
- Tên bảng, cột và biến viết bằng tiếng Anh theo `AGENTS.md`. Các bài L0 của `database/core` đang dùng
  tên tiếng Việt không dấu.

## Phụ thuộc vào L1

L1 do một agent khác làm trên nhánh riêng, và phần lớn chưa viết. Bài L2 lấy số bài, slug và mục tiêu
L1 trong roadmap làm kiến thức đầu vào. Khi nhánh L1 xong, kiểm tra lại `prereqs` và các chỗ nhắc tới
bài L1.
