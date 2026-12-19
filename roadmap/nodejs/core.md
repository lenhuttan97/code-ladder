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

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `node-runtime-repl` — Node.js và REPL | Cài Node.js, chạy `.js`, dùng REPL, giải thích Node là runtime chứ không phải ngôn ngữ | `nodejs/javascript#010` | https://nodejs.org/en/learn/getting-started/introduction-to-nodejs |
| 002 | `running-scripts` — Chạy script và đối số | Đọc `process.argv`, mã thoát, chạy bằng `node --watch` | 001 | https://nodejs.org/en/learn/command-line/run-nodejs-scripts-from-the-command-line |
| 003 | `npm-package-json` — npm và `package.json` | Khởi tạo dự án, cài gói, đọc `package.json`, lockfile, npm scripts, `npx` | 001 | https://docs.npmjs.com/cli/v10/configuring-npm/package-json |
| 004 | `commonjs-vs-esm` — CommonJS và ESM | Dùng `require` và `import`, chọn bằng `"type"` trong `package.json` | 003, `nodejs/javascript#026` | https://nodejs.org/docs/latest/api/esm.html |
| 005 | `fs-path` — `fs` và `path` | Đọc, ghi, liệt kê thư mục bằng `fs/promises`, ghép đường dẫn bằng `path` | 004 | https://nodejs.org/docs/latest/api/fs.html |
| 006 | `process-env-config` — `process.env` và cấu hình | Đọc biến môi trường, dùng `node --env-file`, tách cấu hình khỏi code | 003 | https://nodejs.org/docs/latest/api/process.html#processenv |
| 007 | `project-file-organizer` — Mini-project: sắp xếp thư mục | Quét thư mục, nhóm file theo đuôi, nhận đường dẫn từ đối số và `.env` | 002–006 | https://nodejs.org/en/learn/manipulating-files/working-with-folders-in-nodejs |
| 008 | `events-emitter` — `EventEmitter` | Phát và lắng nghe sự kiện, xử lý sự kiện `error` | 004, `nodejs/javascript#024` | https://nodejs.org/docs/latest/api/events.html |
| 009 | `buffers` — Buffer | Đọc, ghi, chuyển mã nhị phân và chuỗi UTF-8, hex, base64 | 005 | https://nodejs.org/docs/latest/api/buffer.html |
| 010 | `streams` — Stream | Dùng `Readable`, `Writable`, `pipeline` để xử lý file lớn mà không nạp hết vào RAM | 008, 009 | https://nodejs.org/docs/latest/api/stream.html |
| 011 | `http-module-server` — Server bằng `http` | Tạo server `node:http`, đọc request, trả JSON, định tuyến thủ công | 008, 010 | https://nodejs.org/docs/latest/api/http.html |
| 012 | `fetch-http-client` — Gọi HTTP bằng `fetch` | Gọi API ngoài với `fetch` có timeout và kiểm tra mã trạng thái | 011, `nodejs/javascript#030` | https://nodejs.org/en/learn/getting-started/fetch |
| 013 | `project-static-server` — Mini-project: server file tĩnh | Phục vụ thư mục bằng `http` và stream, có 404 và content-type | 008–012 | https://nodejs.org/en/learn/http/anatomy-of-an-http-transaction |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 014 | `debugging-inspector` — Debug bằng inspector | Dùng `node --inspect`, breakpoint trong DevTools/VS Code, đọc stack trace | 013 | https://nodejs.org/en/learn/getting-started/debugging |
| 015 | `logging-pino` — Ghi log với pino | Ghi log có cấu trúc, mức log, child logger, không ghi bí mật | 006 | https://getpino.io/#/docs/api |
| 016 | `testing-node-test` — Test với `node:test` | Viết test với `node:test` và `assert`, chạy `node --test`, mock | 004 | https://nodejs.org/docs/latest/api/test.html |
| 017 | `process-errors-shutdown` — Lỗi tiến trình và tắt êm | Bắt `uncaughtException`, `unhandledRejection`, tắt êm với `SIGTERM` | 015 | https://nodejs.org/docs/latest/api/process.html#event-uncaughtexception |
| 018 | `project-log-cli` — Mini-project: công cụ log | CLI đọc file log lớn bằng stream, in thống kê bằng pino, có test | 014–017 | https://getpino.io/ |
| 019 | `child-processes` — Tiến trình con | Chạy lệnh bằng `spawn`/`exec`, truyền dữ liệu qua stdin/stdout | 010 | https://nodejs.org/docs/latest/api/child_process.html |
| 020 | `worker-threads` — Worker threads | Đẩy tác vụ nặng sang thread, trao đổi bằng `postMessage` | 019 | https://nodejs.org/docs/latest/api/worker_threads.html |
| 021 | `cluster-pm2` — Cluster và pm2 | Chạy nhiều tiến trình bằng `cluster`, giữ app sống bằng pm2 | 019 | https://nodejs.org/docs/latest/api/cluster.html |
| 022 | `project-parallel-hasher` — Mini-project: băm file song song | Băm thư mục lớn bằng worker pool, so sánh với chạy tuần tự | 019–021 | https://nodejs.org/docs/latest/api/worker_threads.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 023 | `event-loop-libuv` — Event loop, libuv, các pha | Giải thích các pha của event loop, `nextTick`, `setImmediate` và thread pool | 020, `nodejs/javascript#031` | https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick |
| 024 | `backpressure` — Back-pressure trong stream | Nhận ra và xử lý tắc nghẽn với `pipeline` và `highWaterMark` | 010, 023 | https://nodejs.org/en/learn/modules/backpressuring-in-streams |
| 025 | `profiling-performance` — Đo hiệu năng | Dùng `--cpu-prof`, `perf_hooks`, benchmark để tìm điểm nghẽn | 023 | https://nodejs.org/en/learn/getting-started/profiling |
| 026 | `memory-gc` — Bộ nhớ và GC | Đọc heap snapshot, tìm rò rỉ bộ nhớ, hiểu V8 GC | 025 | https://nodejs.org/en/learn/diagnostics/memory/using-heap-snapshot |
| 027 | `security-dependencies` — Bảo mật phụ thuộc | Chạy `npm audit`, khóa phiên bản, nhận ra gói độc hại và prototype pollution | 003 | https://nodejs.org/en/learn/getting-started/security-best-practices |
| 028 | `project-leak-hunt` — Mini-project: săn rò rỉ | Tái hiện rò rỉ trong app mẫu, đo, sửa và chứng minh bằng số liệu | 025–027 | https://nodejs.org/en/learn/diagnostics/memory/understanding-and-tuning-memory |
| 029 | `production-runtime` — Chạy production | Khác biệt dev và production, `NODE_ENV`, health check, giới hạn bộ nhớ | 017, 021 | https://nodejs.org/en/learn/getting-started/nodejs-the-difference-between-development-and-production |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 030 | `module-loader-internals` — Bộ nạp module | Giải thích cách Node phân giải và nạp CJS/ESM, cache module | 004, 023 | https://nodejs.org/docs/latest/api/modules.html |
| 031 | `native-addons-napi` — Native addon và N-API | Giải thích khi nào cần addon và đọc một ví dụ N-API | 030 | https://nodejs.org/docs/latest/api/n-api.html |
| 032 | `scaling-patterns` — Mở rộng quy mô | So sánh cluster, worker, nhiều instance sau load balancer, tách dịch vụ; trỏ sang `queue/core#002`, `queue/core#018` | 021, 029 | https://12factor.net/ |
| 033 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích event loop cho người mới | 023–032 | — |

## Đối chiếu từ `roadmap/nodejs.md`

| Cũ | Mới |
|---|---|
| 011 node-runtime | `nodejs/core#001`, `#002` |
| 012 npm-packages | `#003` |
| 013 modules | `#004`; ESM ở `nodejs/javascript#026` |
| 014 file-system | `#005` |
| 025 performance (clustering, cache, stream) | `#010`, `#020`, `#021`, `#024`, `#025`; cache ở `nodejs/express#022` |
| 027 internals | `#020`, `#023`, `#030`, `#031` |
| 028 scalability | `#032`; microservice ở `nodejs/express#029` |
| 029 security | `#027` (phụ thuộc); API ở `nodejs/express#017` |
| 030 production | `#029`; Docker, CI/CD ở `nodejs/express#023`, `#024` |
| 031 teaching | `#033` |

Bài mới (từ bản nghiên cứu mục 4.3): `#006` (dotenv/cấu hình), `#009`–`#010`
(stream, buffer), `#014` (debug), `#015` (logging), `#019`–`#021` (child
process, worker threads, cluster/pm2), `#016`, `#017`, `#024`–`#026`, `#031`,
cùng các mini-project `#007`, `#013`, `#018`, `#022`, `#028`. Framework thay
thế (Fastify, Hono, NestJS) xử lý ở `nodejs/express#027` và `nodejs/nestjs`.
