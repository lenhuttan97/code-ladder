# Roadmap: python/fastapi

- Track: `python/fastapi`
- Học trước: `python/core` L2 (tối thiểu `python/core#038` type hint, `#040` pytest, `#049` asyncio), `database/core` L1
- Level: bắt đầu ở L1 (không có L0)
- Nguồn chính:
  - https://fastapi.tiangolo.com/tutorial/
  - https://docs.pydantic.dev/latest/
  - https://docs.sqlalchemy.org/en/20/
  - https://alembic.sqlalchemy.org/en/latest/
  - https://docs.celeryq.dev/en/stable/
  - https://www.freecodecamp.org/news/how-to-use-sqlalchemy-orm-to-work-with-databases-in-python/

Track này dạy FastAPI và hệ sinh thái quanh nó. Không dạy lại ngôn ngữ:
mọi bài trỏ về `python/core#nnn` ở cột "Học trước". Khái niệm cơ sở dữ liệu
(transaction, migration, N+1) nằm ở `database/core`; khái niệm queue nằm ở
`queue/core`.

## L1 — Junior
Mục tiêu bậc: xây được API nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `first-app` — App FastAPI đầu tiên | Chạy app bằng `fastapi dev`, viết route và xem tài liệu OpenAPI tự sinh | `python/core#023`, `python/core#038` | https://fastapi.tiangolo.com/tutorial/first-steps/ |
| 002 | `path-params` — Tham số đường dẫn | Khai báo path parameter có kiểu và hiểu thứ tự route | 001 | https://fastapi.tiangolo.com/tutorial/path-params/ |
| 003 | `query-params` — Tham số truy vấn | Dùng query parameter, giá trị mặc định, tham số tùy chọn và validate | 002 | https://fastapi.tiangolo.com/tutorial/query-params/ |
| 004 | `request-body` — Request body với Pydantic | Nhận JSON bằng model Pydantic và đọc lỗi validate | 003, `python/core#039` | https://fastapi.tiangolo.com/tutorial/body/ |
| 005 | `response-model` — Response model | Giới hạn dữ liệu trả về bằng `response_model`, không lộ trường nhạy cảm | 004 | https://fastapi.tiangolo.com/tutorial/response-model/ |
| 006 | `errors-and-status` — Lỗi và mã trạng thái | Trả `HTTPException` và đúng mã `201/204/404/422` | 005, `python/core#016` | https://fastapi.tiangolo.com/tutorial/handling-errors/ |
| 007 | `project-todo-api` — Mini-project: API việc cần làm | CRUD trên danh sách trong bộ nhớ, có model request/response và lỗi 404 | 001–006 | https://fastapi.tiangolo.com/tutorial/first-steps/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `pydantic-validation` — Validate với Pydantic | Dùng `Field`, validator, model lồng nhau và phân biệt model vào/ra | 004, `python/core#038` | https://docs.pydantic.dev/latest/concepts/validators/ |
| 009 | `dependency-injection` — Dependency injection | Tách phần dùng chung bằng `Depends`, dependency có `yield` và override khi test | 003, `python/core#033` | https://fastapi.tiangolo.com/tutorial/dependencies/ |
| 010 | `sqlalchemy-orm` — ORM với SQLAlchemy 2.0 | Map bảng thành model và truy vấn qua `Session` kiểu 2.0 | `database/core#012`, `database/core#019`, `python/core#039` | https://docs.sqlalchemy.org/en/20/orm/quickstart.html |
| 011 | `fastapi-database` — FastAPI với database | Nối SQLAlchemy vào endpoint, session theo request và đóng đúng cách | 009, 010 | https://fastapi.tiangolo.com/tutorial/sql-databases/ |
| 012 | `alembic-migrations` — Migration với Alembic | Sinh, chạy và lùi migration; không sửa migration đã áp dụng | 010, `database/core#020` | https://alembic.sqlalchemy.org/en/latest/tutorial.html |
| 013 | `project-notes-api` — Mini-project: API ghi chú có database | CRUD ghi chú trên SQLite, có Alembic và phân trang | 008–012 | https://fastapi.tiangolo.com/tutorial/sql-databases/ |
| 014 | `async-endpoints` — Endpoint bất đồng bộ | Chọn `async def` hay `def` và tránh chặn event loop | 009, `python/core#049` | https://fastapi.tiangolo.com/async/ |
| 015 | `settings` — Cấu hình với pydantic-settings | Đọc cấu hình và bí mật từ biến môi trường, `.env`, có kiểu | 008, `python/core#053` | https://fastapi.tiangolo.com/advanced/settings/ |
| 016 | `testing-testclient` — Test API | Test endpoint bằng `TestClient`, pytest và override dependency | 009, `python/core#040`, `python/core#041` | https://fastapi.tiangolo.com/tutorial/testing/ |
| 017 | `project-bookmarks-api` — Mini-project: API bookmark có test | Dựng API bookmark với cấu hình, DB, test tự động trên DB tạm | 014–016 | https://fastapi.tiangolo.com/tutorial/testing/ |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 018 | `auth-oauth2-jwt` — Xác thực OAuth2 password + JWT | Băm mật khẩu, cấp và kiểm token JWT, bảo vệ route bằng dependency | 009, 015 | https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/ |
| 019 | `roles-and-scopes` — Phân quyền | Phân quyền theo vai trò và scope, không tin dữ liệu client | 018 | https://fastapi.tiangolo.com/advanced/security/oauth2-scopes/ |
| 020 | `background-tasks` — Tác vụ nền | Dùng `BackgroundTasks` cho việc nhẹ và biết giới hạn của nó | 014 | https://fastapi.tiangolo.com/tutorial/background-tasks/ |
| 021 | `celery-queue` — Celery và message queue | Đẩy job nền qua Celery, theo dõi kết quả; job idempotent và có retry | 020, `queue/core#002`, `queue/core#009`, `queue/core#010` | https://docs.celeryq.dev/en/stable/getting-started/first-steps-with-celery.html |
| 022 | `n-plus-one-and-async-db` — N+1 và SQLAlchemy async | Nhận N+1 trong log, sửa bằng `selectinload`/`joinedload`; dùng `AsyncSession` | 011, 014, `database/core#029` | https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html |
| 023 | `middleware-and-lifespan` — Middleware và lifespan | Thêm middleware, quản lý tài nguyên khi khởi động và tắt | 014 | https://fastapi.tiangolo.com/advanced/events/ |
| 024 | `project-secured-service` — Mini-project: dịch vụ có đăng nhập | Dịch vụ có auth, phân quyền, tác vụ nền và test cho từng vai trò | 018–023 | https://fastapi.tiangolo.com/tutorial/security/ |
| 025 | `docker-deployment` — Đóng gói bằng Docker | Viết Dockerfile cho app FastAPI, chạy bằng uv và biến môi trường | 015, `python/core#023` | https://fastapi.tiangolo.com/deployment/docker/ |
| 026 | `uvicorn-workers` — Uvicorn, worker và proxy | Chạy nhiều worker, đặt sau reverse proxy và đặt health check | 025 | https://fastapi.tiangolo.com/deployment/server-workers/ |
| 027 | `observability` — Log, metric, trace | Log có cấu trúc kèm request id, đo metric và trace bằng OpenTelemetry | 023, `python/core#042` | https://opentelemetry.io/docs/languages/python/ |
| 028 | `project-deploy-compose` — Mini-project: triển khai bằng Compose | Chạy API, PostgreSQL và worker bằng Docker Compose, có health check và log | 025–027 | https://fastapi.tiangolo.com/deployment/docker/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 029 | `asgi-and-starlette` — ASGI và Starlette | Giải thích ASGI, vòng đời request qua Starlette tới FastAPI | 023, `python/core#061` | https://asgi.readthedocs.io/en/latest/ |
| 030 | `di-internals` — Dependency injection bên trong | Giải thích cách FastAPI dựng đồ thị dependency và cache trong một request | 009, 029 | https://github.com/fastapi/fastapi/blob/master/fastapi/dependencies/utils.py |
| 031 | `performance-case-study` — Case study: API chậm | Đo, tìm điểm nghẽn (async sai chỗ, model lớn, N+1) và chứng minh cải thiện | 022, `python/core#063`, `python/core#064` | https://fastapi.tiangolo.com/benchmarks/ |
| 032 | `architecture-tradeoffs` — Trade-off kiến trúc | So sánh monolith, service và batch job bằng chi phí thật | 021, 026, `python/core#062` | — |
| 033 | `case-study-scaling-api` — Case study: nới quy mô API | Mở rộng một API từ một máy lên nhiều: cache, replica đọc, hàng đợi | 031, 032, `database/core#031` | https://fastapi.tiangolo.com/deployment/concepts/ |
| 034 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề FastAPI cho người mới | 030, 033 | — |

Bài mới (không có trong `roadmap/python.md`): `#002`, `#003`, `#005`–`#007`, `#012`–`#013`, `#015`, `#017`, `#019`–`#020`, `#022`–`#031`, `#033`. Đối chiếu bài cũ nằm ở `roadmap/python/core.md`.
