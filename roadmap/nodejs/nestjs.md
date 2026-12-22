# Roadmap: nodejs/nestjs

- Track: `nodejs/nestjs`
- Học trước: `nodejs/core` L2 (xong `nodejs/core#021`), `nodejs/javascript#041` (TypeScript, generic); nên biết `nodejs/express` L2 để so sánh
- Level bắt đầu từ L2 (không có L0, L1)
- Nguồn chính:
  - https://docs.nestjs.com/
  - https://docs.nestjs.com/faq/request-lifecycle
  - https://typeorm.io/
  - https://www.prisma.io/docs

Track này chỉ dạy NestJS. Không dạy lại TypeScript, runtime hay kiến thức
cơ sở dữ liệu: trỏ sang `nodejs/javascript`, `nodejs/core`, `database/core`
và `queue/core`. Mẫu DI tương tự `java/spring` (IoC/DI) nên có thể đối chiếu.

Phiên bản: dạy theo NestJS 12 (cần Node.js 20.19+ hoặc 22.12+): https://docs.nestjs.com/migration-guide

Cài đặt: phần cài Nest CLI ngắn nên gộp trong bài `#001`, kèm một video ngắn riêng.

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-steps-and-controllers` — Dự án đầu tiên và controller | Tạo dự án bằng Nest CLI, hiểu cấu trúc thư mục; viết controller, lấy tham số bằng `@Param`, `@Body`, `@Query` | `nodejs/javascript#041`, `nodejs/core#015` | https://docs.nestjs.com/first-steps; https://docs.nestjs.com/controllers |
| 002 | `providers-di` — Provider và DI | Viết provider `@Injectable()` và inject qua constructor | 001 | https://docs.nestjs.com/providers |
| 003 | `modules` — Module | Chia ứng dụng thành module, `exports` và `imports` | 002 | https://docs.nestjs.com/modules |
| 004 | `project-todo-api` — Mini-project: API việc cần làm | CRUD todo trong bộ nhớ với controller, service và module | 001–003 | https://docs.nestjs.com/first-steps |
| 005 | `pipes-validation` — Pipe và validation | Kiểm tra đầu vào bằng schema Zod qua `StandardSchemaValidationPipe` (NestJS 12); đọc được cách cũ `ValidationPipe` và `class-validator` | 004 | https://docs.nestjs.com/techniques/validation; https://github.com/nestjs/nest/releases/tag/v12.0.0 |
| 006 | `exception-filters` — Exception filter | Dùng `HttpException`, viết filter đưa lỗi về một định dạng chuẩn | 005 | https://docs.nestjs.com/exception-filters |
| 007 | `configuration` — Cấu hình | Dùng `ConfigModule` đọc biến môi trường, kiểm tra cấu hình | 003, `nodejs/core#005` | https://docs.nestjs.com/techniques/configuration |
| 008 | `typeorm` — TypeORM | Định nghĩa entity, repository, migration, transaction; dạy theo TypeORM 1.0 | 007, `database/core#019`, `database/core#020` | https://docs.nestjs.com/techniques/database; https://typeorm.io/docs/releases/1.0/upgrading-from-0.3/ |
| 009 | `prisma` — Prisma | Dùng Prisma Client với schema, migration và truy vấn kiểu an toàn; so với TypeORM; ghim `prisma@7` khi Prisma 8 còn là bản RC, kiểm tra lại trước khi viết bài | 008, `database/core#029` | https://docs.nestjs.com/recipes/prisma; https://www.prisma.io/docs/orm/release-status |
| 010 | `testing` — Test trong NestJS | Test unit service bằng `Test.createTestingModule`, test e2e bằng supertest; biết dự án ESM mới dùng Vitest | 009, `nodejs/core#015` | https://docs.nestjs.com/fundamentals/testing; https://docs.nestjs.com/migration-guide |
| 011 | `project-notes-api-nest` — Mini-project: API ghi chú | CRUD có DB, validation, lỗi chuẩn và test e2e | 005–010 | https://docs.nestjs.com/recipes/prisma |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 012 | `guards-auth` — Guard và xác thực | Viết guard JWT và guard phân quyền theo vai trò | 011 | https://docs.nestjs.com/security/authentication |
| 013 | `interceptors` — Interceptor | Dùng interceptor để log, đo thời gian và định dạng phản hồi | 011 | https://docs.nestjs.com/interceptors |
| 014 | `middleware-decorators` — Middleware và decorator tùy biến | Viết middleware, decorator tham số và `SetMetadata` với `Reflector` | 012, 013 | https://docs.nestjs.com/custom-decorators |
| 015 | `project-secured-api` — Mini-project: API có phân quyền | Đăng nhập, vai trò, log request, đo thời gian bằng interceptor | 012–014 | https://docs.nestjs.com/security/authentication |
| 016 | `queues-bullmq` — Hàng đợi với BullMQ | Dùng `@nestjs/bullmq`: producer, processor, retry, idempotent | 015, `queue/core#002`, `queue/core#009`, `queue/core#010`, `queue/core#018` | https://docs.nestjs.com/techniques/queues |
| 017 | `microservices-transport` — Microservice và transport | Dùng transport TCP/Redis/RabbitMQ/Kafka, mẫu request-response và event | 016 | https://docs.nestjs.com/microservices/basics |
| 018 | `cqrs-basics` — CQRS căn bản | Tách command, query, event bằng `@nestjs/cqrs` | 017 | https://docs.nestjs.com/recipes/cqrs |
| 019 | `performance-caching` — Hiệu năng và cache | Dùng cache manager, adapter Fastify, tránh N+1 | 015, `database/core#029` | https://docs.nestjs.com/techniques/caching |
| 020 | `openapi-swagger` — OpenAPI | Sinh tài liệu API từ decorator và dùng làm hợp đồng | 015 | https://docs.nestjs.com/openapi/introduction |
| 021 | `deployment` — Đóng gói và triển khai | Build Docker, chạy migration khi triển khai, health check với Terminus | 020 | https://docs.nestjs.com/recipes/terminus |
| 022 | `project-order-services` — Mini-project: hệ thống đơn hàng | Hai dịch vụ giao tiếp qua queue, có CQRS, test và Docker | 016–021 | https://docs.nestjs.com/microservices/basics |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 023 | `di-container-internals` — Bên trong DI container | Giải thích custom provider, scope (singleton, request, transient) và cách Nest giải quyết phụ thuộc | 022 | https://docs.nestjs.com/fundamentals/custom-providers |
| 024 | `request-lifecycle` — Vòng đời request | Vẽ thứ tự middleware, guard, interceptor, pipe, handler, filter | 023 | https://docs.nestjs.com/faq/request-lifecycle |
| 025 | `dynamic-modules` — Module động | Viết module cấu hình được bằng `forRoot`/`forRootAsync` | 023 | https://docs.nestjs.com/fundamentals/dynamic-modules |
| 026 | `nestjs-trade-offs` — Trade-off của NestJS | So sánh NestJS với Express, Fastify và Spring bằng một bài toán; nêu khi nào không nên dùng | 024, `nodejs/express#026` | https://docs.nestjs.com/faq/serverless |
| 027 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích DI cho người mới | 023–026 | — |

## Đối chiếu từ `roadmap/nodejs.md`

Roadmap cũ không có NestJS; track này là mới hoàn toàn (bản nghiên cứu mục
4.3 mục 6: Fastify, Hono, NestJS). Một số chủ đề cũ có bản NestJS riêng:

| Cũ | Mới |
|---|---|
| 019 database-connection | `nodejs/nestjs#008`, `#009` |
| 020 testing-api | `#010` |
| 021 queue-connection | `#016` |
| 022 validation | `#005` |
| 023 error-handling | `#006` |
| 024 authentication | `#012` |
| 026 architecture | `#003` (module), `#023` |

Bài mới: toàn bộ `#001`–`#027`.

Cập nhật 2026-12-22 (rà cho người mới): gộp `first-steps` và `controllers` thành `#001`; chuyển sang NestJS 12, TypeORM 1.0.
