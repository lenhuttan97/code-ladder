# Plan: các bài còn lại của mọi track

- Ngày: 2026-12-23
- Nơi làm: checkout chính, nhánh `master`. Mỗi người chỉ sửa thư mục bài được giao. opus-1 commit từng phần sau khi nhận bài (Q yêu cầu ngày 2026-12-23); người viết không commit. Chưa push.
- Phạm vi: 404 bài còn thiếu trong 801 bài của `roadmap/`. Nối tiếp bốn plan L1–L4 ngày 2026-12-22.
- Điều phối và nhận bài: opus-1. Người viết: sonnet-1, sonnet-2, sonnet-3.
- Quy trình và tiêu chí nhận bài: `docs/lesson-workflow.md`.

## Thứ tự

1. `llm/core` L1, L2, L3, L4 (39 bài).
2. Các track khác: hết L1, rồi L2, L3, L4. L0 đã đủ.

## Đợt 1: llm/core

| Người viết | Bài | Đã nhận |
|---|---|---|
| sonnet-1 | L1 013–021, rồi L3 034–039 và 043 | 15/16 |
| sonnet-2 | L2 022–033 | 10/12 |
| sonnet-3 | L4 044–049, rồi L3 040–042, rồi L4 050–051 | 11/11 |

## Đợt 2: các track khác

Số trong bảng là số bài còn thiếu. Người viết:

- sonnet-1: fastapi, django, postgresql, mysql, react/core, nextjs.
- sonnet-2: queue/core, redis, rabbitmq, kafka, react-native/core, expo.
- sonnet-3: java/core, nodejs/core, spring, spring-boot, express, nestjs.

| Track | L1 | L2 | L3 | L4 | Đã nhận |
|---|---|---|---|---|---|
| queue/core | – | 013–020 (8) | – | 025–027 (3) | 0/11 |
| java/core | – | 032, 033, 035, 037 (4) | 044–051 (8) | – | 0/12 |
| nodejs/core | – | 014, 017, 020 (3) | – | – | 0/3 |
| database/redis | 001–005 (5) | 006–013 (8) | 014–021 (8) | 022–025 (4) | 0/25 |
| database/postgresql | – | 006–014 (9) | 015–023 (9) | 024–029 (6) | 0/24 |
| database/mysql | – | 006–012 (7) | 013–020 (8) | 021–025 (5) | 0/20 |
| queue/rabbitmq | 001–005 (5) | 006–012 (7) | 013–015 (3) | 016–018 (3) | 0/18 |
| queue/kafka | 001–005 (5) | 006–013 (8) | 014–017 (4) | 018–021 (4) | 0/21 |
| java/spring | 001–006 (6) | 007–012 (6) | 013–019 (7) | 020–022 (3) | 6/22 |
| java/spring-boot | 001–005 (5) | 006–012 (7) | 013–018 (6) | 019–028 (10) | 5/28 |
| python/fastapi | 001–007 (7) | – | 018–028 (11) | 029–034 (6) | 0/24 |
| python/django | 001–007 (7) | – | 019–029 (11) | 030–035 (6) | 0/24 |
| nodejs/express | 001–005 (5) | 006–018 (13) | 019–025 (7) | 026–029 (4) | 0/29 |
| nodejs/nestjs | – | 001–011 (11) | 012–022 (11) | 023–027 (5) | 0/27 |
| react/core | 008–014 (7) | 015–021 (7) | 022–028 (7) | 029–032 (4) | 0/25 |
| react/nextjs | – | 001–006 (6) | 007–012 (6) | 013–015 (3) | 0/15 |
| react-native/core | 001–007 (7) | 008–014 (7) | 015–021 (7) | 022–024 (3) | 0/24 |
| react-native/expo | 001–003 (3) | 004–008 (5) | 009–013 (5) | – | 0/13 |

## Quy ước

- Code và output trong `lesson.md` lấy từ file trong `code/` và từ lần chạy thật, không gõ tay. File `broken_*` phải lỗi, file `misconception_*` chạy được nhưng cho kết quả sai.
- Phần mềm chưa có trên máy thì chạy trong Docker, không cài lên máy. Bài chạy trong một image thì `run.sh` có dòng `# image: <tên>`. Bài cần server (PostgreSQL, Redis, Kafka…) thì `run.sh` tự bật container tạm và tự dọn khi thoát. Không cố định tên container và cổng, vì ba người chạy song song.
- Thư viện ghim phiên bản trong `requirements.txt`, `package.json` hoặc `pom.xml`.
- Kết quả phụ thuộc máy hoặc ngẫu nhiên (thời gian, câu chữ của mô hình) không đưa vào `expected/`.
- Ví dụ cần tên người thì dùng "Code Ladder" (Q yêu cầu 2026-12-23), áp dụng cho bài viết từ ngày đó; bài cũ giữ nguyên.
- Bài chỉ do người viết để `status: draft`. opus-1 kiểm tra xong mới đổi thành `verified`.

### Riêng llm/core

- Máy không có khóa API và không gọi API trả phí. Code dùng SDK `anthropic` thật; khi chạy `run.sh`, `base_url` trỏ vào server giả `fake_claude.py` nằm trong `code/`. Bài phải nói rõ output nào đến từ server giả và cách chạy với khóa thật.
- Không trình bày output của server giả như câu trả lời hay chất lượng thật của mô hình. Số liệu so sánh chất lượng phải đến từ mô hình chạy cục bộ thật (Ollama), hoặc từ nguồn có trích dẫn.
- Nguồn NonCommercial (AI Fluency, `rlhfbook.com`) chỉ để kiểm chứng.

## Rà soát các bài đã có trước ngày 2026-12-23

Q yêu cầu ngày 2026-12-23: rà L0 trước, rồi tới các bài khác đã có. Người rà: opus-1.
"Chạy lại" là mọi `run.sh` in `PASS`. "Đọc" là đọc `lesson.md` và `quiz.md`.

| Phần | Số bài | Chạy lại | Đọc | Đã sửa |
|---|---|---|---|---|
| L0, 9 track | 77 | xong | xong | định danh tiếng Anh ở `database/core`, `nodejs/javascript`, `react/core`; test chập chờn ở `react/core#003`; `llm/core#002` thêm việc Claude API bỏ temperature |
| database/core L1–L4 | 32 | xong | xong | |
| dsa/core L1–L4 | 52 | xong | đọc quiz, soát câu theo phiên bản trong lesson | đáp án quiz 021 câu 2, đề câu 3; quiz 018 ẩn đáp án |
| git/core L1–L4 | 29 | xong | đọc quiz, soát câu theo phiên bản trong lesson | |
| java/core L1–L3 (tới 043), L4 | 39 | xong | đọc quiz, soát câu theo phiên bản trong lesson | `run.sh` của L3 rớt khi JVM in "Picked up JAVA_TOOL_OPTIONS"; 043 chạy trong image Maven |
| nodejs/core L1–L4 | 29 | xong | đọc quiz, soát câu theo phiên bản trong lesson | 026: npm 12 chặn script lúc cài theo mặc định |
| nodejs/javascript L1–L4 | 40 | xong | đọc quiz, soát câu theo phiên bản trong lesson | 037: đoạn `Temporal` đã chạy trên Node.js 26 |
| python/core L1–L4 | 58 | xong | đọc quiz, soát câu theo phiên bản trong lesson | |
| python/django L2 | 11 | xong | xong | 011: câu về `SECRET_KEY` |
| python/fastapi L2 | 10 | xong | xong | |
| queue/core L1, L3 | 10 | xong | xong | |
| database/mysql, postgresql L1 | 10 | xong | xong | postgresql 002: câu SQL trong quiz câu 6 |

Bảy bài `python/core` (038, 040, 041, 044, 046, 047, 048) cần image `ladder-pycore`; FastAPI và Django cần `ladder-pyweb`.
`java/core` 044–051 mới có `code/`, chưa có `lesson.md` và `quiz.md`.
