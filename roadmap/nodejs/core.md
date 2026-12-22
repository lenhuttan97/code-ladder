# Roadmap: nodejs/core

- Track: `nodejs/core`
- Học trước: `nodejs/javascript` L1 (xong `nodejs/javascript#019`)
- Level bắt đầu từ L1 (không có L0)
- Nguồn chính:
  - https://nodejs.org/docs/latest/api/
  - https://nodejs.org/en/learn/
  - https://www.freecodecamp.org/learn/back-end-development-and-apis
  - https://getpino.io/

Track này dạy runtime Node.js, không phụ thuộc framework. `nodejs/express` và
`nodejs/nestjs` không dạy lại các bài ở đây mà trỏ về bằng `nodejs/core#nnn`.
Ngôn ngữ (closure, Promise, `async/await`) đã học ở `nodejs/javascript`.

Cài đặt: phần cài Node.js ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `node-runtime-and-scripts` — Node.js là gì và chạy script | Cài Node.js, giải thích Node là runtime chứ không phải ngôn ngữ; dùng REPL, đọc `process.argv`, mã thoát, chạy bằng `node --watch` | `nodejs/javascript#010` | https://nodejs.org/en/learn/getting-started/introduction-to-nodejs; https://nodejs.org/en/learn/command-line/run-nodejs-scripts-from-the-command-line |
| 002 | `npm-package-json` — npm và `package.json` | Khởi tạo dự án, cài gói, đọc `package.json`, lockfile, npm scripts, `npx` | 001 | https://docs.npmjs.com/cli/v10/configuring-npm/package-json |
| 003 | `commonjs-vs-esm` — CommonJS và ESM | Dùng `require` và `import`, chọn bằng `"type"` trong `package.json` | 002, `nodejs/javascript#026` | https://nodejs.org/docs/latest/api/esm.html |
| 004 | `fs-path` — `fs` và `path` | Đọc, ghi, liệt kê thư mục bằng `fs/promises`, ghép đường dẫn bằng `path` | 003 | https://nodejs.org/docs/latest/api/fs.html |
| 005 | `process-env-config` — `process.env` và cấu hình | Đọc biến môi trường, dùng `node --env-file`, tách cấu hình khỏi code | 002 | https://nodejs.org/docs/latest/api/process.html#processenv |
| 006 | `project-file-organizer` — Mini-project: sắp xếp thư mục | Quét thư mục, nhóm file theo đuôi, nhận đường dẫn từ đối số và `.env` | 001–005 | https://nodejs.org/en/learn/manipulating-files/working-with-folders-in-nodejs |
| 007 | `events-emitter` — `EventEmitter` | Phát và lắng nghe sự kiện, xử lý sự kiện `error` | 003, `nodejs/javascript#024` | https://nodejs.org/docs/latest/api/events.html |
| 008 | `buffers` — Buffer | Đọc, ghi, chuyển mã nhị phân và chuỗi UTF-8, hex, base64 | 004 | https://nodejs.org/docs/latest/api/buffer.html |
| 009 | `streams` — Stream | Dùng `Readable`, `Writable`, `pipeline` để xử lý file lớn mà không nạp hết vào RAM | 007, 008 | https://nodejs.org/docs/latest/api/stream.html |
| 010 | `http-module-server` — Server bằng `http` | Tạo server `node:http`, đọc request, trả JSON, định tuyến thủ công | 007, 009 | https://nodejs.org/docs/latest/api/http.html |
| 011 | `fetch-http-client` — Gọi HTTP bằng `fetch` | Gọi API ngoài với `fetch` có timeout và kiểm tra mã trạng thái | 010, `nodejs/javascript#030` | https://nodejs.org/en/learn/getting-started/fetch |
| 012 | `project-static-server` — Mini-project: server file tĩnh | Phục vụ thư mục bằng `http` và stream, có 404 và content-type | 007–011 | https://nodejs.org/en/learn/http/anatomy-of-an-http-transaction |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `debugging-inspector` — Debug bằng inspector | Dùng `node --inspect`, breakpoint trong DevTools/VS Code, đọc stack trace | 012 | https://nodejs.org/en/learn/getting-started/debugging |
| 014 | `logging-pino` — Ghi log với pino | Ghi log có cấu trúc, mức log, child logger, không ghi bí mật | 005 | https://getpino.io/#/docs/api |
| 015 | `testing-node-test` — Test với `node:test` | Viết test với `node:test` và `assert`, chạy `node --test`, mock | 003 | https://nodejs.org/docs/latest/api/test.html |
| 016 | `process-errors-shutdown` — Lỗi tiến trình và tắt êm | Bắt `uncaughtException`, `unhandledRejection`, tắt êm với `SIGTERM` | 014 | https://nodejs.org/docs/latest/api/process.html#event-uncaughtexception |
| 017 | `project-log-cli` — Mini-project: công cụ log | CLI đọc file log lớn bằng stream, in thống kê bằng pino, có test | 013–016 | https://getpino.io/ |
| 018 | `child-processes` — Tiến trình con | Chạy lệnh bằng `spawn`/`exec`, truyền dữ liệu qua stdin/stdout | 009 | https://nodejs.org/docs/latest/api/child_process.html |
| 019 | `worker-threads` — Worker threads | Đẩy tác vụ nặng sang thread, trao đổi bằng `postMessage` | 018 | https://nodejs.org/docs/latest/api/worker_threads.html |
| 020 | `cluster-pm2` — Cluster và pm2 | Chạy nhiều tiến trình bằng `cluster`, giữ app sống bằng pm2 | 018 | https://nodejs.org/docs/latest/api/cluster.html |
| 021 | `project-parallel-hasher` — Mini-project: băm file song song | Băm thư mục lớn bằng worker pool, so sánh với chạy tuần tự | 018–020 | https://nodejs.org/docs/latest/api/worker_threads.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 022 | `event-loop-libuv` — Event loop, libuv, các pha | Giải thích các pha của event loop, `nextTick`, `setImmediate` và thread pool | 019, `nodejs/javascript#031` | https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick |
| 023 | `backpressure` — Back-pressure trong stream | Nhận ra và xử lý tắc nghẽn với `pipeline` và `highWaterMark` | 009, 022 | https://nodejs.org/en/learn/modules/backpressuring-in-streams |
| 024 | `profiling-performance` — Đo hiệu năng | Dùng `--cpu-prof`, `perf_hooks`, benchmark để tìm điểm nghẽn | 022 | https://nodejs.org/en/learn/getting-started/profiling |
| 025 | `memory-gc` — Bộ nhớ và GC | Đọc heap snapshot, tìm rò rỉ bộ nhớ, hiểu V8 GC | 024 | https://nodejs.org/en/learn/diagnostics/memory/using-heap-snapshot |
| 026 | `security-dependencies` — Bảo mật phụ thuộc | Chạy `npm audit`, khóa phiên bản, nhận ra gói độc hại và prototype pollution | 002 | https://nodejs.org/en/learn/getting-started/security-best-practices |
| 027 | `project-leak-hunt` — Mini-project: săn rò rỉ | Tái hiện rò rỉ trong app mẫu, đo, sửa và chứng minh bằng số liệu | 024–026 | https://nodejs.org/en/learn/diagnostics/memory/understanding-and-tuning-memory |
| 028 | `production-runtime` — Chạy production | Khác biệt dev và production, `NODE_ENV`, health check, giới hạn bộ nhớ | 016, 020 | https://nodejs.org/en/learn/getting-started/nodejs-the-difference-between-development-and-production |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 029 | `module-loader-internals` — Bộ nạp module | Giải thích cách Node phân giải và nạp CJS/ESM, cache module | 003, 022 | https://nodejs.org/docs/latest/api/modules.html |
| 030 | `native-addons-napi` — Native addon và N-API | Giải thích khi nào cần addon và đọc một ví dụ N-API | 029 | https://nodejs.org/docs/latest/api/n-api.html |
| 031 | `scaling-patterns` — Mở rộng quy mô | So sánh cluster, worker, nhiều instance sau load balancer, tách dịch vụ; trỏ sang `queue/core#002`, `queue/core#018` | 020, 028 | https://12factor.net/ |
| 032 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích event loop cho người mới | 022–031 | — |

## Đối chiếu từ `roadmap/nodejs.md`

| Cũ | Mới |
|---|---|
| 011 node-runtime | `nodejs/core#001` |
| 012 npm-packages | `#002` |
| 013 modules | `#003`; ESM ở `nodejs/javascript#026` |
| 014 file-system | `#004` |
| 025 performance (clustering, cache, stream) | `#009`, `#019`, `#020`, `#023`, `#024`; cache ở `nodejs/express#021` |
| 027 internals | `#019`, `#022`, `#029`, `#030` |
| 028 scalability | `#031`; microservice ở `nodejs/express#028` |
| 029 security | `#026` (phụ thuộc); API ở `nodejs/express#016` |
| 030 production | `#028`; Docker, CI/CD ở `nodejs/express#022`, `#023` |
| 031 teaching | `#032` |

Bài mới (từ bản nghiên cứu mục 4.3): `#005` (dotenv/cấu hình), `#008`–`#009`
(stream, buffer), `#013` (debug), `#014` (logging), `#018`–`#020` (child
process, worker threads, cluster/pm2), `#015`, `#016`, `#023`–`#025`, `#030`,
cùng các mini-project `#006`, `#012`, `#017`, `#021`, `#027`. Framework thay
thế (Fastify, Hono, NestJS) xử lý ở `nodejs/express#026` và `nodejs/nestjs`.

Cập nhật 2026-12-22 (rà cho người mới): gộp `node-runtime-repl` và `running-scripts` thành `#001`.
