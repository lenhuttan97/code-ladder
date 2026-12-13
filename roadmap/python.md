# Roadmap: Python

- Track: `python`
- Học trước: none
- Nguồn chính:
  - https://www.freecodecamp.org/news/the-python-handbook/
  - https://www.freecodecamp.org/news/learn-python-basics/
  - https://www.freecodecamp.org/news/how-to-setup-virtual-environments-in-python
  - https://www.freecodecamp.org/news/the-incredible-hulk-ython-making-python-strong-ly-typed-adc1b6ccf686
  - https://www.freecodecamp.org/news/how-to-use-pytest-a-guide-to-testing-in-python
  - https://www.freecodecamp.org/news/how-to-create-and-upload-your-first-python-package-to-pypi
  - https://www.freecodecamp.org/news/how-to-manage-your-python-projects-with-poetry
  - https://www.freecodecamp.org/news/python-debugging-handbook
  - https://www.freecodecamp.org/news/how-to-use-sqlalchemy-orm-to-work-with-databases-in-python/
  - https://www.freecodecamp.org/news/the-etl-pipeline-handbook-how-to-build-a-production-grade-pipeline-in-python
  - https://fastapi.tiangolo.com/tutorial/first-steps/
  - https://fastapi.tiangolo.com/tutorial/query-params/
  - https://fastapi.tiangolo.com/tutorial/dependencies/
  - https://fastapi.tiangolo.com/tutorial/sql-databases/
  - https://fastapi.tiangolo.com/async/
  - https://fastapi.tiangolo.com/tutorial/testing/
  - https://docs.pydantic.dev/latest/
  - https://docs.sqlalchemy.org/en/20/orm/quickstart.html
  - https://docs.celeryq.dev/en/stable/

Track `llm` học tiếp sau track này. Track `database` và `queue` là track chung; bài FastAPI dùng lại kiến thức ở đó.

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình Python đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `install-and-run` — Cài Python và chạy script | Cài Python, chạy file `.py` và dùng REPL | — | https://www.freecodecamp.org/news/the-python-handbook/ |
| 002 | `hello-world` — Biến và in ra màn hình | Khai báo biến và in bằng `print` | 001 | https://www.freecodecamp.org/news/learn-python-basics/ |
| 003 | `data-types` — Kiểu dữ liệu cơ bản | Phân biệt `int`, `float`, `str`, `bool` | 002 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 004 | `operators` — Toán tử | Dùng toán tử số học, so sánh và logic | 003 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 005 | `strings` — Xử lý chuỗi | Cắt, nối, định dạng và so sánh chuỗi | 003 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 006 | `input-and-cast` — Nhập và ép kiểu | Nhận dữ liệu bằng `input` và ép kiểu an toàn | 004, 005 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 007 | `conditionals` — Rẽ nhánh | Viết `if/elif/else` và hiểu thụt lề | 006 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 008 | `loops` — Vòng lặp | Dùng `while`, `for`, `break`, `continue` | 007 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 009 | `lists` — List | Tạo, duyệt, cắt và sửa list | 008 | https://www.freecodecamp.org/news/the-python-handbook/ |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 010 | `functions` — Hàm | Viết hàm có tham số, giá trị mặc định và `return` | 009 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 011 | `tuples-and-dicts` — Tuple, dict, set | Chọn tuple, dict hay set theo nhu cầu lưu trữ | 009 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 012 | `scope-and-lambda` — Phạm vi và lambda | Hiểu scope, closure đơn giản và lambda | 010 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 013 | `modules-and-stdlib` — Module và thư viện chuẩn | Tách code thành module và dùng vài module chuẩn | 010 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 014 | `virtualenv-and-pip` — venv và pip | Tạo môi trường ảo và cài package bằng pip | 013 | https://www.freecodecamp.org/news/how-to-setup-virtual-environments-in-python |
| 015 | `exceptions` — Ngoại lệ | Bắt ngoại lệ cụ thể và dọn tài nguyên bằng `with` | 013 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 016 | `classes` — Lớp và đối tượng | Tạo lớp, `__init__` và phương thức | 015 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 017 | `inheritance` — Kế thừa và đa hình | Tái dùng lớp cha và ghi đè phương thức | 016 | https://www.freecodecamp.org/news/the-python-handbook/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 018 | `comprehensions` — Comprehension | Viết list/dict comprehension dễ đọc | 011, 017 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 019 | `decorators` — Decorator | Viết decorator bọc hàm mà không đổi chữ ký | 012 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 020 | `dunder-and-overloading` — Dunder method | Nạp chồng toán tử qua `__add__`, `__repr__` | 017 | https://www.freecodecamp.org/news/the-python-handbook/ |
| 021 | `type-hints` — Type hint | Chú thích kiểu cho hàm và biến, đọc lỗi từ mypy | 010 | https://www.freecodecamp.org/news/the-incredible-hulk-ython-making-python-strong-ly-typed-adc1b6ccf686 |
| 022 | `dataclasses` — Dataclass | Thay lớp dữ liệu thủ công bằng `@dataclass` | 021 | https://www.freecodecamp.org/news/the-etl-pipeline-handbook-how-to-build-a-production-grade-pipeline-in-python |
| 023 | `pytest-basics` — Test với pytest | Viết test hàm, chạy pytest và đọc kết quả | 021 | https://www.freecodecamp.org/news/how-to-use-pytest-a-guide-to-testing-in-python |
| 024 | `fixtures-and-parametrize` — Fixture và parametrize | Dùng fixture, marker và parametrize cho test lặp lại | 023 | https://www.freecodecamp.org/news/how-to-use-pytest-a-guide-to-testing-in-python |
| 025 | `packaging` — Đóng gói project | Viết `pyproject.toml`, build và publish package | 014, 023 | https://www.freecodecamp.org/news/how-to-create-and-upload-your-first-python-package-to-pypi |
| 026 | `poetry` — Quản lý project bằng Poetry | Khoá dependency và chạy project qua Poetry | 025 | https://www.freecodecamp.org/news/how-to-manage-your-python-projects-with-poetry |
| 027 | `fastapi-first-app` — App FastAPI đầu tiên | Chạy app, viết route và đọc query parameter | 014, 021 | https://fastapi.tiangolo.com/tutorial/first-steps/ |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 028 | `debugging` — Debug có hệ thống | Dùng breakpoint, pdb và đọc traceback để tìm gốc lỗi | 019, 023 | https://www.freecodecamp.org/news/python-debugging-handbook |
| 029 | `project-layout` — Cấu trúc project | Tách `src/`, `tests/`, config và entry point rõ ràng | 026 | https://www.freecodecamp.org/news/how-to-create-and-upload-your-first-python-package-to-pypi |
| 030 | `sqlalchemy-orm` — ORM với SQLAlchemy | Map bảng thành model và truy vấn qua session | 029 | https://docs.sqlalchemy.org/en/20/orm/quickstart.html |
| 031 | `pydantic-models` — Model dữ liệu với Pydantic | Khai báo schema, validate input và serialize output | 021, 027 | https://docs.pydantic.dev/latest/ |
| 032 | `fastapi-dependency-injection` — Dependency injection | Tách phần dùng chung bằng `Depends` và override khi test | 027, 031 | https://fastapi.tiangolo.com/tutorial/dependencies/ |
| 033 | `fastapi-sqlalchemy` — FastAPI với database | Nối SQLAlchemy vào endpoint và đóng session đúng cách | 030, 031, database/013 | https://fastapi.tiangolo.com/tutorial/sql-databases/ |
| 034 | `async-endpoints` — Endpoint bất đồng bộ | Chọn `async def` hay `def` và tránh chặn event loop | 032 | https://fastapi.tiangolo.com/async/ |
| 035 | `fastapi-testing` — Test API | Test endpoint bằng `TestClient` và pytest | 023, 033 | https://fastapi.tiangolo.com/tutorial/testing/ |
| 036 | `migrations` — Migration cơ sở dữ liệu | Thay đổi schema có kiểm soát và rollback được | 030, database/017 | (ngoài freeCodeCamp) |
| 037 | `fastapi-queue` — Kết nối message queue | Đẩy job nền và theo dõi kết quả từ worker | 033, queue/002 | https://docs.celeryq.dev/en/stable/ |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 038 | `cpython-internals` — Bên trong CPython | Giải thích bytecode, object model và vòng đời biến | 020 | (ngoài freeCodeCamp) |
| 039 | `gil-and-concurrency` — GIL và đồng thời | Chọn thread, process hay async dựa trên GIL | 034, 038 | (ngoài freeCodeCamp) |
| 040 | `performance-profiling` — Đo và tối ưu hiệu năng | Profile CPU/bộ nhớ và chứng minh cải thiện | 038 | (ngoài freeCodeCamp) |
| 041 | `type-checking-at-scale` — Type checking quy mô lớn | Áp dụng mypy dần cho codebase cũ mà không chặn CI | 021, 029 | https://www.freecodecamp.org/news/the-incredible-hulk-ython-making-python-strong-ly-typed-adc1b6ccf686 |
| 042 | `packaging-strategy` — Chiến lược đóng gói | So sánh pip, Poetry, uv và chọn theo team | 026, 041 | https://www.freecodecamp.org/news/how-to-manage-your-python-projects-with-poetry |
| 043 | `logging-and-config` — Logging và cấu hình | Cấu hình log theo môi trường, không log dữ liệu nhạy cảm | 029 | (ngoài freeCodeCamp) |
| 044 | `data-pipeline` — Pipeline dữ liệu | Đọc, biến đổi và ghi dữ liệu có kiểm tra kiểu | 022, 030 | https://www.freecodecamp.org/news/the-etl-pipeline-handbook-how-to-build-a-production-grade-pipeline-in-python |
| 045 | `llm-pipeline-foundation` — Nền tảng cho LLM | Chuẩn bị dữ liệu, gọi API và đánh giá kết quả có test | 044, 040 | (ngoài freeCodeCamp) |
| 046 | `architecture-tradeoffs` — Trade-off kiến trúc | So sánh monolith, service và batch job bằng chi phí thật | 037, 039 | (ngoài freeCodeCamp) |
| 047 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề cho người mới | 042, 046 | (ngoài freeCodeCamp) |
