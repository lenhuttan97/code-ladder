# Roadmap: nodejs/express

- Track: `nodejs/express`
- Học trước: `nodejs/core` L1 (xong `nodejs/core#012`), `database/core` L1 cho phần cơ sở dữ liệu
- Level bắt đầu từ L1 (không có L0)
- Nguồn chính:
  - https://expressjs.com/en/guide/routing.html
  - https://expressjs.com/en/advanced/best-practice-security.html
  - https://zod.dev/
  - https://www.freecodecamp.org/learn/back-end-development-and-apis

Track này chỉ dạy Express. Không dạy lại JavaScript (`nodejs/javascript#nnn`)
hay runtime (`nodejs/core#nnn`): khi cần thì trỏ sang bài tương ứng. Khái
niệm cơ sở dữ liệu (transaction, migration, SQL injection, N+1) dạy ở
`database/core`; hàng đợi ở `queue/core`.

Cài đặt: phần cài Express ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-server-and-routing` — Server đầu tiên và định tuyến | Cài Express, tạo server; viết route theo method, tham số URL và query string | `nodejs/core#010` | https://expressjs.com/en/starter/hello-world.html; https://expressjs.com/en/guide/routing.html |
| 002 | `request-response` — Request và Response | Đọc `req.params/query/body`, trả JSON và mã trạng thái | 001, `nodejs/javascript#018` | https://expressjs.com/en/api.html#req |
| 003 | `middleware` — Middleware | Viết middleware chạy trước route, hiểu thứ tự và `next()` | 002 | https://expressjs.com/en/guide/using-middleware.html |
| 004 | `static-files-templates` — File tĩnh và template | Phục vụ file tĩnh bằng `express.static` | 003 | https://expressjs.com/en/starter/static-files.html |
| 005 | `project-hello-pages` — Mini-project: trang giới thiệu | Server có 3 route, middleware ghi log và thư mục tĩnh | 001–004 | https://expressjs.com/en/starter/basic-routing.html |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `rest-api` — REST API | Thiết kế CRUD đúng method và mã trạng thái, có phân trang | 005 | https://expressjs.com/en/guide/routing.html |
| 007 | `validation-zod` — Kiểm tra đầu vào bằng zod | Kiểm tra `body`, `params`, `query` bằng schema zod ở middleware | 006 | https://zod.dev/ |
| 008 | `error-handling` — Xử lý lỗi tập trung | Viết error middleware, lỗi nghiệp vụ có mã, không lộ stack trace | 007, `nodejs/javascript#027` | https://expressjs.com/en/guide/error-handling.html |
| 009 | `project-notes-api` — Mini-project: API ghi chú | CRUD ghi chú trong bộ nhớ, có kiểm tra đầu vào và lỗi chuẩn | 006–008 | https://expressjs.com/en/guide/routing.html |
| 010 | `database-connection` — Kết nối cơ sở dữ liệu | Kết nối SQLite/PostgreSQL bằng query builder, truy vấn có tham số | 009, `database/core#024` | https://knexjs.org/guide/ |
| 011 | `migrations-repository` — Migration và repository | Viết migration có phiên bản và tách truy vấn vào repository | 010, `database/core#020` | https://knexjs.org/guide/migrations.html |
| 012 | `testing-supertest` — Test API với supertest | Test route bằng supertest và `node:test`, dùng DB thử | 011, `nodejs/core#015` | https://github.com/ladjs/supertest |
| 013 | `project-notes-api-db` — Mini-project: ghi chú có DB | Chuyển API ghi chú sang DB, có migration, transaction và test | 010–012, `database/core#019` | https://knexjs.org/guide/transactions.html |
| 014 | `auth-session-vs-jwt` — Xác thực: session và JWT | Đăng nhập với mật khẩu băm, so sánh session cookie và JWT | 013 | https://expressjs.com/en/advanced/best-practice-security.html |
| 015 | `authorization-roles` — Phân quyền | Kiểm quyền theo vai trò bằng middleware | 014 | https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html |
| 016 | `security-helmet-cors-rate-limit` — Bảo mật API | Bật `helmet`, CORS, giới hạn tốc độ; chặn injection | 015, `database/core#024` | https://helmetjs.github.io/ |
| 017 | `queue-connection` — Kết nối hàng đợi | Đẩy công việc nền vào hàng đợi bằng BullMQ, worker idempotent và có retry | 013, `queue/core#002`, `queue/core#009`, `queue/core#010`, `queue/core#018` | https://docs.bullmq.io/ |
| 018 | `project-auth-api` — Mini-project: API có đăng nhập | Đăng ký, đăng nhập, route cần quyền, rate limit và test | 014–017 | https://expressjs.com/en/advanced/best-practice-security.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 019 | `layered-architecture` — Kiến trúc nhiều lớp | Tách controller, service, repository và quy tắc phụ thuộc | 018 | https://github.com/goldbergyoni/nodebestpractices |
| 020 | `config-logging` — Cấu hình và log cho API | Cấu hình theo môi trường, log mỗi request có correlation id (pino-http) | 019, `nodejs/core#005`, `nodejs/core#014` | https://github.com/pinojs/pino-http |
| 021 | `performance-caching` — Hiệu năng và cache | Nén, cache phản hồi, chống N+1 và đo bằng profiling | 020, `database/core#029`, `nodejs/core#024` | https://expressjs.com/en/advanced/best-practice-performance.html |
| 022 | `docker-deployment` — Đóng gói bằng Docker | Viết Dockerfile nhiều giai đoạn cho API và chạy bằng compose | 020 | https://docs.docker.com/build/building/multi-stage/ |
| 023 | `ci-cd` — CI/CD | Chạy test và build trên GitHub Actions, triển khai tự động | 022 | https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-nodejs |
| 024 | `observability` — Quan sát hệ thống | Thêm metrics, health/readiness và tracing bằng OpenTelemetry | 020, 022 | https://opentelemetry.io/docs/languages/js/ |
| 025 | `project-deploy-api` — Mini-project: đưa API lên chạy | Đóng gói, CI, health check và log của API mẫu | 019–024 | https://docs.docker.com/build/building/multi-stage/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 026 | `express-vs-fastify-vs-nestjs` — So sánh framework | Chạy cùng một API trên Express, Fastify, NestJS rồi so sánh hiệu năng, kiểu và độ phức tạp | 025, `nodejs/nestjs#003` | https://fastify.dev/docs/latest/ |
| 027 | `express-internals` — Bên trong Express | Giải thích router, ngăn xếp layer và cách `next()` hoạt động | 003, `nodejs/core#022` | https://github.com/pillarjs/router |
| 028 | `microservices-scaling` — Microservice và mở rộng | Tách dịch vụ, load balancing, giao tiếp bất đồng bộ qua `queue/core` | 026, `nodejs/core#031` | https://microservices.io/ |
| 029 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích middleware cho người mới | 026–028 | — |

## Đối chiếu từ `roadmap/nodejs.md`

| Cũ | Mới |
|---|---|
| 015 express-server | `nodejs/express#001` |
| 016 routing | `#001`, `#002` |
| 017 middleware | `#003` |
| 018 rest-api | `#006` |
| 019 database-connection | `#010`, `#011` |
| 020 testing-api | `#012` |
| 021 queue-connection | `#017` |
| 022 validation | `#007` |
| 023 error-handling | `#008` |
| 024 authentication | `#014`, `#015` |
| 025 performance | `#021`; clustering và stream ở `nodejs/core#009`, `#020` |
| 026 architecture | `#019` |
| 027 internals | `#027`; runtime ở `nodejs/core#022` |
| 028 scalability | `#028` |
| 029 security | `#016` |
| 030 production | `#022`, `#023`, `#024` |
| 031 teaching | `#029` |

Bài mới: `#002`, `#004`, `#005`, `#009`, `#013`, `#018`, `#020`, `#025`,
`#026`, `#027` (cùng chủ đề Fastify/Hono/NestJS từ bản nghiên cứu mục 4.3).

Cập nhật 2026-12-22 (rà cho người mới): gộp `first-server` và `routing-basics` thành `#001`.
