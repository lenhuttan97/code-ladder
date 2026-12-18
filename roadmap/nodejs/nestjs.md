# Roadmap: nodejs/nestjs

- Track: `nodejs/nestjs`
- Học trước: `nodejs/core` L2 (xong `nodejs/core#022`), `nodejs/javascript#040` (TypeScript, generic); nên biết `nodejs/express` L2 để so sánh
- Level bắt đầu từ L2 (không có L0, L1)
- Nguồn chính:
  - https://docs.nestjs.com/
  - https://docs.nestjs.com/faq/request-lifecycle
  - https://typeorm.io/
  - https://www.prisma.io/docs

Track này chỉ dạy NestJS. Không dạy lại TypeScript, runtime hay kiến thức
cơ sở dữ liệu: trỏ sang `nodejs/javascript`, `nodejs/core`, `database/core`
và `queue/core`. Mẫu DI tương tự `java/spring` (IoC/DI) nên có thể đối chiếu.

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-steps` — Bước đầu với NestJS | Dùng Nest CLI tạo dự án, hiểu cấu trúc thư mục và chạy server | `nodejs/javascript#040`, `nodejs/core#016` | https://docs.nestjs.com/first-steps |
| 002 | `controllers` — Controller | Viết controller với decorator route và lấy tham số bằng `@Param`, `@Body`, `@Query` | 001 | https://docs.nestjs.com/controllers |
| 003 | `providers-di` — Provider và DI | Viết provider `@Injectable()` và inject qua constructor | 002 | https://docs.nestjs.com/providers |
| 004 | `modules` — Module | Chia ứng dụng thành module, `exports` và `imports` | 003 | https://docs.nestjs.com/modules |
| 005 | `project-todo-api` — Mini-project: API việc cần làm | CRUD todo trong bộ nhớ với controller, service và module | 001–004 | https://docs.nestjs.com/first-steps |
| 006 | `pipes-validation` — Pipe và validation | Kiểm tra DTO bằng `ValidationPipe` và `class-validator` | 005 | https://docs.nestjs.com/techniques/validation |
| 007 | `exception-filters` — Exception filter | Dùng `HttpException`, viết filter đưa lỗi về một định dạng chuẩn | 006 | https://docs.nestjs.com/exception-filters |
| 008 | `configuration` — Cấu hình | Dùng `ConfigModule` đọc biến môi trường, kiểm tra cấu hình | 004, `nodejs/core#006` | https://docs.nestjs.com/techniques/configuration |
| 009 | `typeorm` — TypeORM | Định nghĩa entity, repository, migration, transaction | 008, `database/core#019`, `database/core#020` | https://docs.nestjs.com/techniques/database |
| 010 | `prisma` — Prisma | Dùng Prisma Client với schema, migration và truy vấn kiểu an toàn; so với TypeORM | 009, `database/core#029` | https://docs.nestjs.com/recipes/prisma |
| 011 | `testing` — Test trong NestJS | Test unit service bằng `Test.createTestingModule`, test e2e bằng supertest | 010, `nodejs/core#016` | https://docs.nestjs.com/fundamentals/testing |
| 012 | `project-notes-api-nest` — Mini-project: API ghi chú | CRUD có DB, validation, lỗi chuẩn và test e2e | 006–011 | https://docs.nestjs.com/recipes/prisma |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `guards-auth` — Guard và xác thực | Viết guard JWT và guard phân quyền theo vai trò | 012 | https://docs.nestjs.com/security/authentication |
| 014 | `interceptors` — Interceptor | Dùng interceptor để log, đo thời gian và định dạng phản hồi | 012 | https://docs.nestjs.com/interceptors |
| 015 | `middleware-decorators` — Middleware và decorator tùy biến | Viết middleware, decorator tham số và `SetMetadata` với `Reflector` | 013, 014 | https://docs.nestjs.com/custom-decorators |
| 016 | `project-secured-api` — Mini-project: API có phân quyền | Đăng nhập, vai trò, log request, đo thời gian bằng interceptor | 013–015 | https://docs.nestjs.com/security/authentication |
| 017 | `queues-bullmq` — Hàng đợi với BullMQ | Dùng `@nestjs/bullmq`: producer, processor, retry, idempotent | 016, `queue/core#002`, `queue/core#009`, `queue/core#010`, `queue/core#018` | https://docs.nestjs.com/techniques/queues |
| 018 | `microservices-transport` — Microservice và transport | Dùng transport TCP/Redis/RabbitMQ/Kafka, mẫu request-response và event | 017 | https://docs.nestjs.com/microservices/basics |
| 019 | `cqrs-basics` — CQRS căn bản | Tách command, query, event bằng `@nestjs/cqrs` | 018 | https://docs.nestjs.com/recipes/cqrs |
| 020 | `performance-caching` — Hiệu năng và cache | Dùng cache manager, adapter Fastify, tránh N+1 | 016, `database/core#029` | https://docs.nestjs.com/techniques/caching |
| 021 | `openapi-swagger` — OpenAPI | Sinh tài liệu API từ decorator và dùng làm hợp đồng | 016 | https://docs.nestjs.com/openapi/introduction |
| 022 | `deployment` — Đóng gói và triển khai | Build Docker, chạy migration khi triển khai, health check với Terminus | 021 | https://docs.nestjs.com/recipes/terminus |
| 023 | `project-order-services` — Mini-project: hệ thống đơn hàng | Hai dịch vụ giao tiếp qua queue, có CQRS, test và Docker | 017–022 | https://docs.nestjs.com/microservices/basics |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 024 | `di-container-internals` — Bên trong DI container | Giải thích custom provider, scope (singleton, request, transient) và cách Nest giải quyết phụ thuộc | 023 | https://docs.nestjs.com/fundamentals/custom-providers |
| 025 | `request-lifecycle` — Vòng đời request | Vẽ thứ tự middleware, guard, interceptor, pipe, handler, filter | 024 | https://docs.nestjs.com/faq/request-lifecycle |
| 026 | `dynamic-modules` — Module động | Viết module cấu hình được bằng `forRoot`/`forRootAsync` | 024 | https://docs.nestjs.com/fundamentals/dynamic-modules |
| 027 | `nestjs-trade-offs` — Trade-off của NestJS | So sánh NestJS với Express, Fastify và Spring bằng một bài toán; nêu khi nào không nên dùng | 025, `nodejs/express#027` | https://docs.nestjs.com/faq/serverless |
| 028 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích DI cho người mới | 024–027 | — |

## Đối chiếu từ `roadmap/nodejs.md`

Roadmap cũ không có NestJS; track này là mới hoàn toàn (bản nghiên cứu mục
4.3 mục 6: Fastify, Hono, NestJS). Một số chủ đề cũ có bản NestJS riêng:

| Cũ | Mới |
|---|---|
| 019 database-connection | `nodejs/nestjs#009`, `#010` |
| 020 testing-api | `#011` |
| 021 queue-connection | `#017` |
| 022 validation | `#006` |
| 023 error-handling | `#007` |
| 024 authentication | `#013` |
| 026 architecture | `#004` (module), `#024` |

Bài mới: toàn bộ `#001`–`#028`.
