# Plan: các bài L3 của mọi track

- Ngày: 2026-12-22
- Nhánh: `feat/l3-core-lessons`, worktree `.worktrees/l3-core-lessons`, tách từ `master` tại `09889b1`.
- Phạm vi: 185 bài L3 trên 24 track, theo `roadmap/`. L1 và L2 do agent khác viết trên nhánh riêng.
- Quy trình và tiêu chí nhận bài: `docs/lesson-workflow.md`.

## Tiến độ

Thứ tự giống plan L2, để bài L2 của mỗi track có trước.

| Track | Bài | Đã xong |
|---|---|---|
| database/core | 026–032 | 7/7 |
| dsa/core | 046–054 | 9/9 |
| python/core | 051–058 | 8/8 |
| nodejs/javascript | 039–047 | 9/9 |
| java/core | 038–051 | 0/14 |
| git/core | 024–030 | 0/7 |
| llm/core | 034–043 | 0/10 |
| nodejs/core | 022–028 | 0/7 |
| database/postgresql | 015–023 | 0/9 |
| database/mysql | 013–020 | 0/8 |
| database/redis | 014–021 | 0/8 |
| queue/core | 021–024 | 0/4 |
| queue/rabbitmq | 013–015 | 0/3 |
| queue/kafka | 014–017 | 0/4 |
| java/spring | 013–019 | 0/7 |
| java/spring-boot | 013–018 | 0/6 |
| python/fastapi | 018–028 | 0/11 |
| python/django | 019–029 | 0/11 |
| nodejs/express | 019–025 | 0/7 |
| nodejs/nestjs | 012–022 | 0/11 |
| react/core | 022–028 | 0/7 |
| react/nextjs | 007–012 | 0/6 |
| react-native/core | 015–021 | 0/7 |
| react-native/expo | 009–013 | 0/5 |

## Quy ước của đợt này

- Khối code và output trong `lesson.md` được sinh từ file trong `code/` và từ kết quả chạy thật.
- `run.sh` so output với `code/expected/` rồi chạy test.
- Ví dụ cần PostgreSQL hoặc MySQL mà máy chưa có thì ghi rõ "không chạy trong bài" và dẫn tài liệu chính thức.

## Việc cần làm khi gộp nhánh

- `prereqs` của L3 trỏ tới bài L2 trên `feat/l2-core-lessons`: gộp L2 trước L3.
