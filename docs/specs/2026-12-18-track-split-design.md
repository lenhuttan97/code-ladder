# Tách track: lõi ngôn ngữ và framework riêng (spec light)

- Ngày: 2026-12-18
- Trạng thái: Q duyệt 2026-12-18; làm trên `master`. Đã chuyển đủ: java, python, nodejs, database, queue (roadmap cũ đã xóa); react, react-native, llm viết đủ.
- Mức SDD: light (Q chọn)
- Nguồn: `docs/specs/2026-12-18-youtube-curriculum-research.md` (mục 3–4, danh
  sách chủ đề roadmap.sh), `roadmap/*.md` hiện có.

## 1. Mục tiêu

Mỗi ngôn ngữ, mỗi loại hệ thống có một track **lõi** và các track **framework
hoặc sản phẩm** riêng, vì phần đi sâu của chúng khác nhau và đáng làm bài
riêng (Q: "Java riêng, sau đó Spring và Spring Boot riêng; PostgreSQL, MySQL
có phần chung cơ bản nhưng đi sâu thì khác nhau").

Đồng thời viết lại roadmap theo bản nghiên cứu: thêm các chủ đề còn thiếu ở
từng level, tách các bài quá lớn, thêm mini-project sau mỗi khối.

## 2. Cấu trúc (Q chọn: lồng trong ngôn ngữ)

```
roadmap/<group>/<track>.md
tracks/<group>/<track>/L<n>-<level>/<nnn>-<slug>/
video-engine/productions/<group>/<track>/<nnn>-<slug>/
```

`<group>/<track>` là tên đầy đủ của track, ví dụ `java/core`,
`java/spring-boot`, `database/postgresql`. Mỗi track là một playlist; `nnn`
đánh số riêng trong từng track, bắt đầu từ `000` hoặc `001`.

## 3. Danh sách track

| Nhóm | Track | Nội dung | Học trước |
|---|---|---|---|
| `java` | `core` | ngôn ngữ, OOP, collections, generics, lambda/stream, exceptions, I/O, concurrency, JVM, build (Maven, Gradle), test (JUnit) | none |
| `java` | `spring` | Spring Framework: IoC/DI, bean lifecycle, AOP, Spring MVC, data access, transaction, Spring Security nền | `java/core` L2 |
| `java` | `spring-boot` | auto-configuration, starters, cấu hình, REST, Spring Data JPA + Hibernate, validation, testing, Actuator, triển khai | `java/spring` L1, `database/core` L1 |
| `python` | `core` | ngôn ngữ, OOP, comprehension, iterator/generator, decorator, typing, file I/O, async, packaging (`uv`, Poetry), pytest, CPython internals | none |
| `python` | `fastapi` | FastAPI, Pydantic, SQLAlchemy, DI, async, auth, test, triển khai | `python/core` L2, `database/core` L1 |
| `python` | `django` | Django ORM, admin, view/template, DRF | `python/core` L2, `database/core` L1 |
| `nodejs` | `javascript` | ngôn ngữ JavaScript: kiểu, hàm, closure, prototype, class, async/Promise, module | none |
| `nodejs` | `core` | runtime Node.js: event loop, module, fs, stream, buffer, process, debug, logging, cluster, worker threads, internals | `nodejs/javascript` L1 |
| `nodejs` | `express` | Express: routing, middleware, REST, validation, lỗi, auth | `nodejs/core` L1 |
| `nodejs` | `nestjs` | NestJS: module, DI, controller/provider, pipe/guard, TypeORM/Prisma, microservice | `nodejs/core` L2 |
| `database` | `core` | SQL chuẩn, mô hình hóa, chuẩn hóa, join, index (khái niệm), transaction, isolation (khái niệm); thực hành trên SQLite | none |
| `database` | `postgresql` | MVCC, kiểu dữ liệu riêng (JSONB, array), index (B-tree, GIN, GiST, BRIN), EXPLAIN ANALYZE, VACUUM, replication, extension | `database/core` L2 |
| `database` | `mysql` | InnoDB, clustered index, lock và isolation của InnoDB, EXPLAIN, binlog, replication | `database/core` L2 |
| `database` | `redis` | cấu trúc dữ liệu, TTL, cache, pub/sub, persistence (đợt sau) | `database/core` L1 |
| `queue` | `core` | vì sao cần queue, producer/consumer, delivery guarantee, idempotency, retry, dead letter, ordering, back-pressure | none |
| `queue` | `rabbitmq` | exchange, routing, ack, prefetch, DLX, cluster | `queue/core` L1 |
| `queue` | `kafka` | topic, partition, consumer group, offset, retention, exactly-once, Connect/Streams | `queue/core` L1 |
| `react` | `core` | component, state, hook, effect, form, routing, data fetching | `nodejs/javascript` L2 |
| `react` | `nextjs` | App Router, server component, data fetching, triển khai | `react/core` L2 |
| `react-native` | `core` | component native, navigation, state, API thiết bị | `react/core` L2 |
| `react-native` | `expo` | Expo, EAS build, OTA update | `react-native/core` L1 |
| `llm` | `core` | giữ như hiện tại, tách sau khi có roadmap | none |
| `git` | `core` | Git dòng lệnh, GitHub, làm việc nhóm, internals (thêm 2026-12-22) | none |

`redis`, `nextjs`, `react-native/*`, `llm/*` chỉ là khung (tên + mục tiêu), viết
chi tiết ở đợt sau. Đợt này viết đủ: `java/*`, `python/*`, `nodejs/*`,
`database/*` (trừ `redis`), `queue/*`.

## 4. Quy tắc phân chia lõi và framework

- Chủ đề dùng được không cần framework nằm ở track lõi (ví dụ transaction là
  khái niệm ở `database/core`; `@Transactional` ở `java/spring`).
- Track framework không dạy lại nội dung lõi: nó trỏ sang bài lõi trong cột
  "Học trước".
- Phần chung của PostgreSQL và MySQL nằm ở `database/core`; track sản phẩm chỉ
  dạy điều khác nhau hoặc chỉ có ở sản phẩm đó, và có một bài so sánh với sản
  phẩm kia.
- Mỗi track framework có level riêng: thường bắt đầu ở L1 (L0 chỉ khi có bài
  "X là gì" cho người mới). Level vẫn theo bảng L0–L4 của `AGENTS.md`.
- Mỗi khối (3–6 bài) kết thúc bằng một mini-project nhỏ chạy được.
- Bài quá lớn cho một video 5–15 phút thì tách (ví dụ `build-tools` → `maven`,
  `gradle`; các bài L4 → internals + case study).

## 5. Tiêu chí chấp nhận

1. Có `roadmap/<group>/<track>.md` cho mọi track ở mục 3; các track "đợt sau"
   có khung (mục tiêu, học trước, level dự kiến).
2. Mọi chủ đề trong `roadmap/java.md`, `python.md`, `nodejs.md`,
   `database.md`, `queue.md` cũ đều có chỗ trong roadmap mới (hoặc ghi lý do
   bỏ); không mất bài.
3. Các chủ đề "thiếu" trong mục 4 của bản nghiên cứu được thêm hoặc ghi rõ lý
   do không thêm; mỗi bài có nguồn.
4. Mỗi bài có cột "Học trước" trỏ đúng tên track đầy đủ (`java/core#017`).
5. Bài đã viết `tracks/java/L0-beginner/000-what-is-java/` được dời
   (`git mv`) sang `tracks/java/core/L0-beginner/000-what-is-java/`.
6. `AGENTS.md` (Layout, Tracks), `README.md`, `templates/lesson.md`,
   `docs/video-workflow.md`, mẫu storyboard và `video_tools.scaffold` dùng
   đường dẫn mới; test của `video-engine/tools` vẫn qua.
7. Roadmap cũ `roadmap/<track>.md` bị xóa sau khi chuyển (git giữ lịch sử).

## 6. Ngoài phạm vi

- Viết nội dung bài học.
- Track `dsa` trên nhánh `feat/dsa-track` (worktree `.claude/worktrees/dsa-track`):
  Q tự rebase; khi rebase, `dsa` thành `roadmap/dsa/core.md` theo cùng quy tắc.
- Đổi tên hay sắp xếp lại video đã sản xuất (chưa có video nào được xuất bản).

## 7. Cách làm

1. Lead dời đường dẫn và sửa công cụ, docs (mục 5.5–5.6).
2. Worker viết roadmap theo nhóm, song song: mỗi worker một nhóm
   (`java`, `python`, `nodejs`, `database` + `queue`), theo mục 3–4 và bản
   nghiên cứu; báo bảng đối chiếu bài cũ → bài mới (tiêu chí 2).
3. Lead kiểm từng nhóm theo mục 5, rồi Q xem.
