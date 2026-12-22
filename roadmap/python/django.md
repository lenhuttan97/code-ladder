# Roadmap: python/django

- Track: `python/django`
- Học trước: `python/core` L2 (tối thiểu `python/core#027` lớp, `#040` pytest), `database/core` L1
- Level: bắt đầu ở L1 (không có L0)
- Nguồn chính:
  - https://docs.djangoproject.com/en/5.2/
  - https://www.django-rest-framework.org/
  - https://docs.celeryq.dev/en/stable/

Track này dạy Django (bản 5.2 LTS, hỗ trợ tới tháng 4/2028; tính năng của 6.0 và 6.1 ghi rõ phiên bản trong bài) và Django REST Framework. Không dạy lại
ngôn ngữ (`python/core#nnn`) hay khái niệm cơ sở dữ liệu (`database/core#nnn`).
So với `python/fastapi`: Django có sẵn ORM, admin và auth; FastAPI mạnh ở API
bất đồng bộ. Bài so sánh nằm ở L4.

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `project-and-app` — Project và app | Tạo project, app và chạy server dev; hiểu cấu trúc thư mục | `python/core#023`, `python/core#017` | https://docs.djangoproject.com/en/5.2/intro/tutorial01/ |
| 002 | `views-and-urls` — View và URL | Viết view, gắn `urls.py` và trả về `HttpResponse` | 001 | https://docs.djangoproject.com/en/5.2/topics/http/urls/ |
| 003 | `models-and-orm` — Model và ORM cơ bản | Khai báo model, tạo/đọc bản ghi qua shell | 002, `database/core#012`, `python/core#027` | https://docs.djangoproject.com/en/5.2/intro/tutorial02/ |
| 004 | `migrations` — Migration | Tạo, chạy và lùi migration; không sửa migration đã áp dụng | 003, `database/core#020` | https://docs.djangoproject.com/en/5.2/topics/migrations/ |
| 005 | `admin` — Trang admin | Đăng ký model và tùy chỉnh danh sách, lọc, tìm kiếm trong admin | 004 | https://docs.djangoproject.com/en/5.2/ref/contrib/admin/ |
| 006 | `templates` — Template | Render HTML bằng template, kế thừa layout và tệp tĩnh | 002 | https://docs.djangoproject.com/en/5.2/topics/templates/ |
| 007 | `project-polls` — Mini-project: ứng dụng bình chọn | Làm app bình chọn có model, admin, view và template theo hướng dẫn chính thức | 001–006 | https://docs.djangoproject.com/en/5.2/intro/tutorial01/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 008 | `queries-orm` — Truy vấn ORM | Dùng `filter`, `exclude`, `Q`, `annotate`, `aggregate` | 004, `database/core#011` | https://docs.djangoproject.com/en/5.2/topics/db/queries/ |
| 009 | `model-relationships` — Quan hệ giữa model | Dùng `ForeignKey`, `ManyToManyField`, `OneToOneField` và `on_delete` | 008, `database/core#016` | https://docs.djangoproject.com/en/5.2/topics/db/models/ |
| 010 | `forms` — Form | Dùng `Form`/`ModelForm`, validate và chống CSRF | 006, 009 | https://docs.djangoproject.com/en/5.2/topics/forms/ |
| 011 | `auth` — Xác thực và phân quyền | Đăng nhập, đăng xuất, `login_required`, permission và group | 010 | https://docs.djangoproject.com/en/5.2/topics/auth/ |
| 012 | `class-based-views` — Class-based view | Dùng `ListView`, `DetailView`, `CreateView` và mixin | 010, `python/core#028` | https://docs.djangoproject.com/en/5.2/topics/class-based-views/ |
| 013 | `project-blog` — Mini-project: blog | Blog có đăng nhập, bài viết, bình luận, form và phân trang | 008–012 | https://docs.djangoproject.com/en/5.2/topics/pagination/ |
| 014 | `drf-serializers` — DRF: serializer | Khai báo `ModelSerializer`, validate và serialize quan hệ | 009 | https://www.django-rest-framework.org/tutorial/1-serialization/ |
| 015 | `drf-viewsets-routers` — DRF: viewset và router | Dựng CRUD bằng `ModelViewSet` và router | 014 | https://www.django-rest-framework.org/tutorial/6-viewsets-and-routers/ |
| 016 | `drf-auth-permissions` — DRF: xác thực và quyền | Dùng token/session auth, permission class và quyền theo đối tượng | 011, 015 | https://www.django-rest-framework.org/api-guide/permissions/ |
| 017 | `project-drf-api` — Mini-project: API cho blog | Mở API cho blog có token, phân trang và quyền chủ bài viết | 014–016 | https://www.django-rest-framework.org/tutorial/quickstart/ |
| 018 | `testing` — Test trong Django | Viết `TestCase`, dùng test client và test API bằng `APIClient` | 013, `python/core#040` | https://docs.djangoproject.com/en/5.2/topics/testing/ |

## L3 — Senior
Mục tiêu bậc: thiết kế được hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 019 | `orm-performance` — Hiệu năng ORM | Đọc SQL sinh ra, `explain()`, index trên model, `only`/`defer`, `bulk_create` | 008, `database/core#018`, `database/core#026` | https://docs.djangoproject.com/en/5.2/topics/db/optimization/ |
| 020 | `select-related-prefetch` — select_related và prefetch_related | Phát hiện N+1 và sửa bằng `select_related`/`prefetch_related`; chống N+1 trong serializer; biết fetch mode mới từ Django 6.1 | 019, `database/core#029` | https://docs.djangoproject.com/en/5.2/ref/models/querysets/; https://docs.djangoproject.com/en/6.1/topics/db/fetch-modes/ |
| 021 | `caching` — Cache | Cache theo view, theo đoạn và theo dữ liệu; xóa cache đúng lúc | 019 | https://docs.djangoproject.com/en/5.2/topics/cache/ |
| 022 | `settings-environments` — Cấu hình theo môi trường | Tách settings dev/prod, đọc bí mật từ biến môi trường | 011, `python/core#053` | https://docs.djangoproject.com/en/5.2/topics/settings/ |
| 023 | `signals-middleware` — Signal và middleware | Dùng signal và viết middleware; biết khi nào không nên dùng signal | 018 | https://docs.djangoproject.com/en/5.2/topics/http/middleware/ |
| 024 | `celery-django` — Celery với Django | Chạy tác vụ nền với Celery; task idempotent, có retry; so với Tasks framework có sẵn từ Django 6.0 (vẫn cần worker bên ngoài) | 022, `queue/core#002`, `queue/core#009`, `queue/core#010` | https://docs.celeryq.dev/en/stable/django/first-steps-with-django.html; https://docs.djangoproject.com/en/6.1/topics/tasks/ |
| 025 | `async-django` — Django bất đồng bộ | Dùng view async, ORM async và biết giới hạn | 023, `python/core#049` | https://docs.djangoproject.com/en/5.2/topics/async/ |
| 026 | `project-optimize-blog` — Mini-project: tối ưu blog | Đo số truy vấn, sửa N+1, thêm cache và chứng minh bằng số | 019–021 | https://docs.djangoproject.com/en/5.2/topics/db/optimization/ |
| 027 | `security-checklist` — Kiểm tra bảo mật | Chạy `check --deploy`; CSRF, XSS, clickjacking, HTTPS, bí mật; biết CSP có sẵn từ Django 6.0 | 022 | https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/; https://docs.djangoproject.com/en/6.1/howto/csp/ |
| 028 | `deployment` — Triển khai | Chạy bằng Gunicorn/ASGI, file tĩnh, migration khi release và Docker | 022, 027 | https://docs.djangoproject.com/en/5.2/howto/deployment/ |
| 029 | `project-deploy-django` — Mini-project: triển khai blog | Đưa blog lên container với PostgreSQL, health check và log | 027, 028 | https://docs.djangoproject.com/en/5.2/howto/deployment/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 030 | `request-lifecycle` — Vòng đời request | Theo dấu một request qua WSGI/ASGI, handler, middleware, URL resolver, view | 023, `python/core#059` | https://docs.djangoproject.com/en/5.2/topics/http/ |
| 031 | `middleware-internals` — Middleware bên trong | Giải thích cách Django xâu chuỗi middleware và thứ tự gọi ngoài/trong | 030 | https://docs.djangoproject.com/en/5.2/topics/http/middleware/ |
| 032 | `orm-query-compilation` — ORM biên dịch truy vấn | Giải thích `QuerySet` lười, `Query` và `SQLCompiler` sinh SQL ra sao | 020, `database/core#026` | https://github.com/django/django/blob/main/django/db/models/sql/compiler.py |
| 033 | `fastapi-vs-django` — Trade-off FastAPI và Django | So sánh hai framework cho một bài toán thật: ORM, admin, async, đội ngũ, tốc độ | 028, `python/fastapi#032` | — |
| 034 | `case-study-modular-monolith` — Case study: monolith theo module | Chia một project Django lớn thành app độc lập và tránh phụ thuộc vòng | 026, 033 | https://docs.djangoproject.com/en/5.2/intro/reusable-apps/ |
| 035 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề Django cho người mới | 032, 034 | — |

Bài `#033` cần `python/fastapi#032` nên học sau track FastAPI hoặc song song.
Đối chiếu bài cũ nằm ở `roadmap/python/core.md`; track này không có bài nào
trong `roadmap/python.md` (Django chưa từng có roadmap), nên mọi bài ở đây là
bài mới.
