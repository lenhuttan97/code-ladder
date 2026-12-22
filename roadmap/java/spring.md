# Roadmap: Java Spring Framework

- Track: `java/spring`
- Học trước: `java/core` L2
- Nhóm: `java` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `java/spring`)
- Nguồn chính:
  - https://docs.spring.io/spring-framework/reference/core/beans.html
  - https://spring.io/guides
  - https://spring.io/guides/gs/validating-form-input/
  - https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html
  - https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html
  - https://docs.spring.io/spring-framework/reference/data-access/transaction.html
  - https://spring.io/projects/spring-security (UNVERIFIED)
  - https://spring.io/projects/spring-data-jpa (UNVERIFIED — chủ yếu thuộc spring-boot)
  - https://github.com/Snailclimb/JavaGuide (UNVERIFIED — cộng đồng, chỉ tham khảo)
  - https://www.baeldung.com/ (UNVERIFIED — cộng đồng, chỉ tham khảo)

Track `database` và `queue` là track chung; bài Spring dùng lại kiến thức ở đó (transaction, queue). Track spring **không dạy lại** nội dung `java/core`: nó trỏ sang bài lõi trong cột "Học trước" (ví dụ `java/core#023` exceptions, `java/core#032` maven). Các bài Spring Boot-specific (autoconfig, starters, Spring Data JPA+Hibernate, validation, testing, Actuator, deploy) nằm ở track `java/spring-boot`, không nằm ở đây.

Phiên bản: dạy theo Spring Framework 7 (https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.0-Release-Notes).

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3).

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `spring-context` — Spring Context & IoC container | Khai báo bean, ApplicationContext, inject qua constructor | java/core#012, java/core#021, java/core#023 | https://docs.spring.io/spring-framework/reference/core/beans.html |
| 002 | `spring-beans-def` — Kiểu định nghĩa bean | `@Configuration`/`@Bean` vs quét thành phần (component scan) | 001 | https://docs.spring.io/spring-framework/reference/core/beans.html |
| 003 | `spring-beans-scopes` — Phạm vi & vòng đời bean | Đặt scope bằng `@Scope` (singleton, prototype), callback vòng đời (`@PostConstruct`/`@PreDestroy`) | 002 | https://docs.spring.io/spring-framework/reference/core/beans/factory-scopes.html |
| 004 | `spring-profiles` — Profiles và Environment/Thuộc tính | Chuyển môi trường, `@Profile`, `Environment`, `@PropertySource` | 003 | https://docs.spring.io/spring-framework/reference/core/beans.html |
| 005 | `spring-events` — Sự kiện ứng dụng | `ApplicationEventPublisher`, `@EventListener` | 004 | https://docs.spring.io/spring-framework/reference/core/beans.html |
| 006 | `mini-project-config-service` — Mini-project: dịch vụ cấu hình | Dùng IoC container, kiểu định nghĩa bean, profiles để xây dịch vụ cấu hình | 001, 002, 003, 004, 005 | https://docs.spring.io/spring-framework/reference/core/beans.html |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 007 | `spring-aop` — AOP với proxy (bẫy tự gọi) | `@Aspect`, `@Before`/`@After`/`@Around`, bẫy gọi tự trong cùng bean | 003 | https://docs.spring.io/spring-framework/reference/core/aop.html (UNVERIFIED) |
| 008 | `spring-mvc` — Spring MVC cơ bản | `DispatcherServlet`, `@Controller`, `@RequestMapping`, đọc tham số, ràng buộc; giới thiệu API versioning của Spring 7 | 003 | https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html; https://docs.spring.io/spring-framework/reference/web/webmvc-versioning.html |
| 009 | `spring-mvc-validation` — Xác thực & xử lý lỗi API | `@Valid`, `@ControllerAdvice`, `ProblemDetail` | 008 | https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html |
| 010 | `spring-jdbctemplate` — JdbcTemplate | `DataSource`, `JdbcTemplate`, truy vấn và ánh xạ kết quả | 009 | https://docs.spring.io/spring-framework/reference/data-access/jdbc.html (UNVERIFIED) |
| 011 | `spring-transactions` — Giao dịch khai báo | `@Transactional`, mức truyền bá, quy tắc rollback, bẫy proxy | 010, database/core#019 | https://docs.spring.io/spring-framework/reference/data-access/transaction.html |
| 012 | `mini-project-jdbc-customer-service` — Mini-project: dịch vụ khách hàng JDBC | Dùng AOP, MVC, JdbcTemplate, giao dịch để xây dịch vụ khách hàng | 007, 008, 009, 010, 011 | https://docs.spring.io/spring-framework/reference/data-access/jdbc.html (UNVERIFIED) |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 013 | `spring-security` — Kiến trúc Spring Security | Chuỗi bộ lọc, xác thực, phân quyền | 011 | https://spring.io/projects/spring-security (UNVERIFIED) |
| 014 | `spring-caching` — Trừu tượng hóa cache | `@Cacheable`/`@CacheEvict`, bộ nhớ đệm | 009 | https://docs.spring.io/spring-framework/reference/integration/cache.html (UNVERIFIED) |
| 015 | `spring-scheduling` — Lên lịch/@Async | `@Scheduled`, `@Async`, luồng nền | 013 | https://docs.spring.io/spring-framework/reference/integration/scheduling.html (UNVERIFIED) |
| 016 | `spring-resilience` — Retry và giới hạn đồng thời | Dùng `@Retryable`, `@ConcurrencyLimit` có sẵn từ Spring Framework 7; chỉ retry thao tác an toàn khi lặp lại | 007, 015 | https://docs.spring.io/spring-framework/reference/core/resilience.html |
| 017 | `spring-testing` — Kiểm thử với TestContext | Nạp context bằng `@SpringJUnitConfig`, test controller bằng `MockMvc`, thay bean bằng `@MockitoBean`; `@SpringBootTest` và `@WebMvcTest` học ở `java/spring-boot#016` | 008, 009 | https://docs.spring.io/spring-framework/reference/testing/testcontext-framework.html; https://docs.spring.io/spring-framework/reference/testing/mockmvc.html |
| 018 | `spring-webflux` — WebFlux: giới thiệu và khi không dùng | Reactive web, khi chọn WebFlux thay vì MVC | 008 | https://docs.spring.io/spring-framework/reference/web/webflux.html (UNVERIFIED) |
| 019 | `mini-project-secured-api` — Mini-project: API bảo mật | Dùng Security, caching, kiểm thử, WebFlux giới thiệu để xây API bảo mật | 013, 014, 015, 016, 017, 018 | https://spring.io/projects/spring-security (UNVERIFIED) |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 020 | `spring-internals` — Nội bộ Spring | `BeanPostProcessor`, proxy, quá trình tạo bean | 001, 003 | https://docs.spring.io/spring-framework/reference/core/beans.html (UNVERIFIED) |
| 021 | `spring-architecture` — Đánh giá kiến trúc | Phân lớp, DTO, modular monolith vs microservice | 009, 010 | https://www.baeldung.com/spring-architecture (UNVERIFIED) |
| 022 | `capstone-spring-app` — Capstone: xây ứng dụng Spring hoàn chỉnh | Dựng ứng dụng Spring đầy đủ và giải thích cho người mới | 020, 021 | https://spring.io/guides (UNVERIFIED) |

## Đối chiếu từ roadmap/java.md

| roadmap/java.md (old#) | Bài | → java/spring# | Ghi chú |
|---|---|---|---|
| 027 | spring-di | 001 | Đổi số, chuyển về Spring Context/IoC |
| 031 | spring-rest | 008 | Đổi số, chuyển về Spring MVC |
| 032 | spring-error-handling | 009 | Gộp vào `spring-mvc-validation` (`@ControllerAdvice`/`ProblemDetail`) |
| 033 | spring-data-jpa | (rời track) | Ở `java/spring-boot` |
| 034 | hibernate-mapping | (rời track) | Ở `java/spring-boot` |
| 035 | transactions | 011 | Đổi số |
| 036 | spring-testing | 017 | Đổi số |
| 037 | spring-queue | (rời track) | Ở `java/spring-boot` / `queue/core` |

Bài mới (không có trong roadmap/java.md): `spring-context` (001), `spring-beans-def` (002), `spring-beans-scopes` (003), `spring-profiles` (004), `spring-events` (005), `spring-aop` (007), `spring-mvc-validation` (009), `spring-jdbctemplate` (010), `spring-security` (013), `spring-caching` (014), `spring-scheduling` (015), `spring-webflux` (018), `spring-internals` (020), `spring-architecture` (021), mini-project `mini-project-config-service` (006), `mini-project-jdbc-customer-service` (012), `mini-project-secured-api` (019), `capstone-spring-app` (022). Nguồn: spec `docs/specs/2026-12-18-track-split-design.md` §3, roadmap.sh/java (`github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content`).