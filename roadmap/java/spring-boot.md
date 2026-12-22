# Roadmap: Java Spring Boot

- Track: `java/spring-boot`
- Học trước: `java/spring` L1, `database/core` L1
- Nhóm: `java` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `java/spring-boot`)
- Nguồn chính:
  - https://docs.spring.io/spring-boot/
  - https://spring.io/guides
  - https://spring.io/guides/gs/validating-form-input/
  - https://spring.io/projects/spring-data-jpa
  - https://hibernate.org/orm/documentation/
  - https://docs.spring.io/spring-boot/reference/testing/
  - https://docs.spring.io/spring-boot/reference/actuator/
  - https://spring.io/projects/spring-amqp (UNVERIFIED)
  - https://spring.io/projects/spring-kafka (UNVERIFIED)
  - https://www.baeldung.com/ (UNVERIFIED — cộng đồng, chỉ tham khảo)
  - https://github.com/Snailclimb/JavaGuide (UNVERIFIED — cộng đồng, chỉ tham khảo)

Track `database` và `queue` là track chung; bài Spring Boot dùng lại kiến thức ở đó (transaction, queue). Track spring-boot **không dạy lại** nội dung `java/core` và `java/spring`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `java/spring#001` spring-context, `database/core#024` SQL từ code). Các bài framework-level (IoC/DI, bean lifecycle, AOP, Spring MVC cơ bản, transaction, security nền) nằm ở track `java/spring`, không nằm ở đây.

Phiên bản: dạy theo Spring Boot 4 (https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes). Khác Boot 3: mặc định dùng Jackson 3 (package `tools.jackson`), autoconfigure tách thành nhiều module.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `spring-boot-starters` — Starters và auto-configuration | `@SpringBootApplication`, starter dependency, cơ chế tự cấu hình | java/spring#001 | https://docs.spring.io/spring-boot/ |
| 002 | `spring-boot-autoconfig-conditions` — Đọc báo cáo điều kiện | Cơ chế `@ConditionalOnClass`, đọc báo cáo điều kiện (conditions report) | 001 | https://docs.spring.io/spring-boot/ |
| 003 | `spring-boot-config` — Cấu hình | `application.yml`, `@ConfigurationProperties`, profiles | 002 | https://docs.spring.io/spring-boot/ |
| 004 | `spring-boot-rest` — REST API đầu đến cuối | `@RestController`, `@RequestMapping`, `ResponseEntity`, trả JSON bằng Jackson 3 | 003 | https://spring.io/guides/gs/rest-service/ (UNVERIFIED); https://docs.spring.io/spring-boot/reference/features/json.html |
| 005 | `mini-project-starter-api` — Mini-project: REST API cơ bản | Dùng starters, auto-configuration, cấu hình để xây REST API | 001, 002, 003, 004 | https://docs.spring.io/spring-boot/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 006 | `spring-boot-validation` — Xác thực (Xử lý lỗi ProblemDetail) | `@Valid`, `@NotNull`, Hibernate Validator, `ProblemDetail` | 004 | https://spring.io/guides/gs/validating-form-input/ |
| 007 | `spring-boot-data-jpa` — Spring Data JPA repositories và truy vấn dẫn xuất | Repository, truy vấn dẫn xuất (derived query) | 006 | https://spring.io/projects/spring-data-jpa |
| 008 | `spring-boot-entity` — Ánh xạ thực thể và quan hệ | `@Entity`, quan hệ (1-n, n-n), ánh xạ cột (giữ hibernate-mapping cũ) | 007 | https://spring.io/projects/spring-data-jpa |
| 009 | `spring-boot-fetching` — Chiến lược lấy dữ liệu và N+1 | Fetching strategies (lazy/eager), nhận và sửa N+1 | 008, database/core#029 | https://use-the-index-luke.com/sql/join/nested-loops-join-n1-problem (UNVERIFIED) |
| 010 | `spring-boot-pagination` — Phân trang | `Pageable`, `Page`, phân trang kết quả | 007 | https://spring.io/projects/spring-data-jpa (UNVERIFIED) |
| 011 | `spring-boot-flyway` — Migration (Flyway/Liquibase) | Thay đổi lược đồ có phiên bản, có đường lùi | 008, database/core#020 | https://flywaydb.org/ (UNVERIFIED) |
| 012 | `mini-project-jpa-shop` — Mini-project: shop JPA | Dùng JPA, thực thể, fetching, phân trang, migrations để xây shop | 007, 008, 009, 010, 011 | https://spring.io/projects/spring-data-jpa |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `spring-boot-locking` — Khóa lạc quan và khóa bi quan | Khóa lạc quan (`@Version`), khóa bi quan | 009, database/core#027, database/core#028 | https://docs.spring.io/spring-data/jpa/reference/jpa/locking.html |
| 014 | `spring-boot-transactions-practice` — Giao dịch thực tế | `@Transactional` trong Spring Boot, kiểm tra rollback | 013, database/core#019 | https://docs.spring.io/spring-framework/reference/data-access/transaction.html |
| 015 | `spring-boot-security-jwt` — Bảo mật với JWT / OAuth2 resource server | Xác thực JWT, phân quyền resource server | 014 | https://spring.io/projects/spring-security (UNVERIFIED) |
| 016 | `spring-boot-testing` — Kiểm thử lát cắt | `@WebMvcTest`, `@DataJpaTest`, Testcontainers | 015 | https://docs.spring.io/spring-boot/reference/testing/ |
| 017 | `spring-boot-caching-redis` — Cache với Redis | `@Cacheable`, kết nối Redis | 015, database/redis#009 | https://spring.io/projects/spring-data-redis (UNVERIFIED) |
| 018 | `mini-project-secured-shop-api` — Mini-project: shop API bảo mật | Dùng security JWT, kiểm thử, cache, giao dịch để xây shop API bảo mật | 013, 014, 015, 016, 017 | https://spring.io/projects/spring-security (UNVERIFIED) |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 019 | `spring-boot-messaging` — Nhắn tin (spring-amqp, spring-kafka) | Gửi/nhận message bằng Spring AMQP hoặc Spring Kafka | 018 | https://spring.io/projects/spring-amqp (UNVERIFIED) |
| 020 | `spring-boot-scheduling` — Lên lịch và công việc hàng loạt | `@Scheduled`, Spring Batch | 019 | https://docs.spring.io/spring-boot/reference/ (UNVERIFIED) |
| 021 | `spring-boot-actuator` — Actuator + Micrometer + quan sát | Health, metrics, Micrometer, observability | 020 | https://docs.spring.io/spring-boot/reference/actuator/ |
| 022 | `spring-boot-docker` — Docker image (buildpacks) | Xây Docker image bằng buildpacks | 021 | https://docs.spring.io/spring-boot/reference/ (UNVERIFIED) |
| 023 | `spring-boot-graalvm` — GraalVM native image | Biên dịch native image với GraalVM | 022 | https://docs.spring.io/spring-boot/reference/ (UNVERIFIED) |
| 024 | `spring-boot-deploy` — Triển khai | Triển khai ứng dụng Spring Boot | 023 | https://docs.spring.io/spring-boot/ (UNVERIFIED) |
| 025 | `spring-boot-performance` — Tối ưu hiệu năng (HikariCP, cờ JVM) | Connection pool HikariCP, cờ JVM, tối ưu hiệu năng | 024 | https://www.baeldung.com/spring-boot-performance (UNVERIFIED) |
| 026 | `spring-boot-internals` — Nội bộ L4 (cơ chế auto-config, khởi động) | Cơ chế auto-configuration, quá trình khởi động | 001, 003 | https://docs.spring.io/spring-boot/ (UNVERIFIED) |
| 027 | `spring-boot-architecture` — Đánh giá kiến trúc | Monolith mô-đun vs microservice | 021, 025 | https://www.baeldung.com/spring-boot-architecture (UNVERIFIED) |
| 028 | `capstone-spring-boot-app` — Capstone: xây ứng dụng Spring Boot hoàn chỉnh | Dựng ứng dụng Spring Boot đầy đủ và giải thích cho người mới | 026, 027 | https://spring.io/guides (UNVERIFIED) |

## Đối chiếu từ roadmap/java.md

| roadmap/java.md (old#) | Bài | → java/spring-boot# | Ghi chú |
|---|---|---|---|
| 026 | spring-boot-project | 001 | Đổi số, chuyển về Spring Boot |
| 031 | spring-rest | 004 | Đổi số, chuyển về Spring Boot REST |
| 032 | spring-error-handling | 006 | Gộp vào `spring-boot-validation` (`ProblemDetail`) |
| 033 | spring-data-jpa | 007 | Đổi số |
| 034 | hibernate-mapping | 008 | Gộp vào `spring-boot-entity` (ánh xạ thực thể/quan hệ) |
| 035 | transactions | 014 | Đổi số, chuyển về Spring Boot (giữ database/core#019 cho khái niệm) |
| 036 | spring-testing | 016 | Đổi số |
| 037 | spring-queue | 019 | Đổi số, chuyển về Spring Boot messaging |
| 043 | hibernate-tuning | 009 | Gộp vào `spring-boot-fetching` (fetching strategies, N+1) |

Bài mới (không có trong roadmap/java.md): `spring-boot-autoconfig-conditions` (002), `spring-boot-config` (003), `spring-boot-validation` (006), `spring-boot-pagination` (010), `spring-boot-flyway` (011), `spring-boot-locking` (013), `spring-boot-security-jwt` (015), `spring-boot-caching-redis` (017), `spring-boot-messaging` (019), `spring-boot-scheduling` (020), `spring-boot-actuator` (021), `spring-boot-docker` (022), `spring-boot-graalvm` (023), `spring-boot-deploy` (024), `spring-boot-performance` (025), `spring-boot-internals` (026), `spring-boot-architecture` (027), mini-project `mini-project-starter-api` (005), `mini-project-jpa-shop` (012), `mini-project-secured-shop-api` (018), `capstone-spring-boot-app` (028). Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3, roadmap.sh/java (`github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content`).