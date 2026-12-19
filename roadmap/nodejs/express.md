# Roadmap: nodejs/express

- Track: `nodejs/express`
- Học trước: `nodejs/core` L1 (xong `nodejs/core#013`), `database/core` L1 cho phần cơ sở dữ liệu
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

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-server` — Server Express đầu tiên | Cài Express, tạo server và trả `Hello World` | `nodejs/core#011` | https://expressjs.com/en/starter/hello-world.html |
| 002 | `routing-basics` — Định tuyến | Viết route theo method, tham số URL và query string | 001 | https://expressjs.com/en/guide/routing.html |
| 003 | `request-response` — Request và Response | Đọc `req.params/query/body`, trả JSON và mã trạng thái | 002, `nodejs/javascript#018` | https://expressjs.com/en/api.html#req |
| 004 | `middleware` — Middleware | Viết middleware chạy trước route, hiểu thứ tự và `next()` | 003 | https://expressjs.com/en/guide/using-middleware.html |
| 005 | `static-files-templates` — File tĩnh và template | Phục vụ file tĩnh bằng `express.static` | 004 | https://expressjs.com/en/starter/static-files.html |
| 006 | `project-hello-pages` — Mini-project: trang giới thiệu | Server có 3 route, middleware ghi log và thư mục tĩnh | 001–005 | https://expressjs.com/en/starter/basic-routing.html |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `rest-api` — REST API | Thiết kế CRUD đúng method và mã trạng thái, có phân trang | 006 | https://expressjs.com/en/guide/routing.html |
| 008 | `validation-zod` — Kiểm tra đầu vào bằng zod | Kiểm tra `body`, `params`, `query` bằng schema zod ở middleware | 007 | https://zod.dev/ |
| 009 | `error-handling` — Xử lý lỗi tập trung | Viết error middleware, lỗi nghiệp vụ có mã, không lộ stack trace | 008, `nodejs/javascript#027` | https://expressjs.com/en/guide/error-handling.html |
| 010 | `project-notes-api` — Mini-project: API ghi chú | CRUD ghi chú trong bộ nhớ, có kiểm tra đầu vào và lỗi chuẩn | 007–009 | https://expressjs.com/en/guide/routing.html |
| 011 | `database-connection` — Kết nối cơ sở dữ liệu | Kết nối SQLite/PostgreSQL bằng query builder, truy vấn có tham số | 010, `database/core#024` | https://knexjs.org/guide/ |
| 012 | `migrations-repository` — Migration và repository | Viết migration có phiên bản và tách truy vấn vào repository | 011, `database/core#020` | https://knexjs.org/guide/migrations.html |
| 013 | `testing-supertest` — Test API với supertest | Test route bằng supertest và `node:test`, dùng DB thử | 012, `nodejs/core#016` | https://github.com/ladjs/supertest |
| 014 | `project-notes-api-db` — Mini-project: ghi chú có DB | Chuyển API ghi chú sang DB, có migration, transaction và test | 011–013, `database/core#019` | https://knexjs.org/guide/transactions.html |
| 015 | `auth-session-vs-jwt` — Xác thực: session và JWT | Đăng nhập với mật khẩu băm, so sánh session cookie và JWT | 014 | https://expressjs.com/en/advanced/best-practice-security.html |
| 016 | `authorization-roles` — Phân quyền | Kiểm quyền theo vai trò bằng middleware | 015 | https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html |
| 017 | `security-helmet-cors-rate-limit` — Bảo mật API | Bật `helmet`, CORS, giới hạn tốc độ; chặn injection | 016, `database/core#024` | https://helmetjs.github.io/ |
| 018 | `queue-connection` — Kết nối hàng đợi | Đẩy công việc nền vào hàng đợi bằng BullMQ, worker idempotent và có retry | 014, `queue/core#002`, `queue/core#009`, `queue/core#010`, `queue/core#018` | https://docs.bullmq.io/ |
| 019 | `project-auth-api` — Mini-project: API có đăng nhập | Đăng ký, đăng nhập, route cần quyền, rate limit và test | 015–018 | https://expressjs.com/en/advanced/best-practice-security.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 020 | `layered-architecture` — Kiến trúc nhiều lớp | Tách controller, service, repository và quy tắc phụ thuộc | 019 | https://github.com/goldbergyoni/nodebestpractices |
| 021 | `config-logging` — Cấu hình và log cho API | Cấu hình theo môi trường, log mỗi request có correlation id (pino-http) | 020, `nodejs/core#006`, `nodejs/core#015` | https://github.com/pinojs/pino-http |
| 022 | `performance-caching` — Hiệu năng và cache | Nén, cache phản hồi, chống N+1 và đo bằng profiling | 021, `database/core#029`, `nodejs/core#025` | https://expressjs.com/en/advanced/best-practice-performance.html |
| 023 | `docker-deployment` — Đóng gói bằng Docker | Viết Dockerfile nhiều giai đoạn cho API và chạy bằng compose | 021 | https://docs.docker.com/build/building/multi-stage/ |
| 024 | `ci-cd` — CI/CD | Chạy test và build trên GitHub Actions, triển khai tự động | 023 | https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-nodejs |
| 025 | `observability` — Quan sát hệ thống | Thêm metrics, health/readiness và tracing bằng OpenTelemetry | 021, 023 | https://opentelemetry.io/docs/languages/js/ |
| 026 | `project-deploy-api` — Mini-project: đưa API lên chạy | Đóng gói, CI, health check và log của API mẫu | 020–025 | https://docs.docker.com/build/building/multi-stage/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 027 | `express-vs-fastify-vs-nestjs` — So sánh framework | Chạy cùng một API trên Express, Fastify, NestJS rồi so sánh hiệu năng, kiểu và độ phức tạp | 026, `nodejs/nestjs#004` | https://fastify.dev/docs/latest/ |
| 028 | `express-internals` — Bên trong Express | Giải thích router, ngăn xếp layer và cách `next()` hoạt động | 004, `nodejs/core#023` | https://github.com/pillarjs/router |
| 029 | `microservices-scaling` — Microservice và mở rộng | Tách dịch vụ, load balancing, giao tiếp bất đồng bộ qua `queue/core` | 027, `nodejs/core#032` | https://microservices.io/ |
| 030 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích middleware cho người mới | 027–029 | — |

## Đối chiếu từ `roadmap/nodejs.md`

| Cũ | Mới |
|---|---|
| 015 express-server | `nodejs/express#001` |
| 016 routing | `#002`, `#003` |
| 017 middleware | `#004` |
| 018 rest-api | `#007` |
| 019 database-connection | `#011`, `#012` |
| 020 testing-api | `#013` |
| 021 queue-connection | `#018` |
| 022 validation | `#008` |
| 023 error-handling | `#009` |
| 024 authentication | `#015`, `#016` |
| 025 performance | `#022`; clustering và stream ở `nodejs/core#010`, `#021` |
| 026 architecture | `#020` |
| 027 internals | `#028`; runtime ở `nodejs/core#023` |
| 028 scalability | `#029` |
| 029 security | `#017` |
| 030 production | `#023`, `#024`, `#025` |
| 031 teaching | `#030` |

Bài mới: `#003`, `#005`, `#006`, `#010`, `#014`, `#019`, `#021`, `#026`,
`#027`, `#028` (cùng chủ đề Fastify/Hono/NestJS từ bản nghiên cứu mục 4.3).
