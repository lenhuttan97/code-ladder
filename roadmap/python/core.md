# Roadmap: python/core

- Track: `python/core`
- Học trước: none
- Nguồn chính:
  - https://docs.python.org/3/tutorial/
  - https://docs.python.org/3/library/
  - https://packaging.python.org/en/latest/
  - https://docs.astral.sh/uv/
  - https://docs.pytest.org/en/stable/
  - https://www.freecodecamp.org/news/the-python-handbook/

Track này dạy ngôn ngữ Python và thư viện chuẩn, không cần framework. Track
`python/fastapi` và `python/django` không dạy lại các bài ở đây. Bài về
cơ sở dữ liệu trỏ sang `database/core`; track `llm` học tiếp sau track này.
Cuối mỗi khối 3–6 bài có một mini-project (`project-<slug>`).

Phiên bản: code chạy trên Python 3.14. Python 3.15 đã phát hành
(https://devguide.python.org/versions/); kiểm tra lại trước khi viết bài mới.

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình Python đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 000 | `what-is-python` — Python là gì | Giải thích Python, triết lý, cách chạy, lịch sử, ưu nhược điểm và vì sao gắn với AI | — | https://docs.python.org/3/faq/general.html; https://peps.python.org/pep-0020/; https://arxiv.org/abs/1912.01703 |
| 001 | `install-and-run` — Cài Python và chạy script | Cài Python, chạy file `.py` và dùng REPL | 000 | https://docs.python.org/3/tutorial/interpreter.html |
| 002 | `hello-world` — Biến và in ra màn hình | Khai báo biến và in bằng `print` | 001 | https://docs.python.org/3/tutorial/introduction.html |
| 003 | `data-types` — Kiểu dữ liệu cơ bản | Phân biệt `int`, `float`, `str`, `bool` | 002 | https://docs.python.org/3/library/stdtypes.html |
| 004 | `operators` — Toán tử | Dùng toán tử số học, so sánh và logic | 003 | https://docs.python.org/3/reference/expressions.html |
| 005 | `strings` — Xử lý chuỗi | Cắt, nối, định dạng (f-string) và so sánh chuỗi | 003 | https://docs.python.org/3/tutorial/introduction.html |
| 006 | `input-and-cast` — Nhập và ép kiểu | Nhận dữ liệu bằng `input` và ép kiểu an toàn | 004, 005 | https://docs.python.org/3/library/functions.html |
| 007 | `conditionals` — Rẽ nhánh | Viết `if/elif/else` và hiểu thụt lề | 006 | https://docs.python.org/3/tutorial/controlflow.html |
| 008 | `match-case` — Câu lệnh match-case | Thay chuỗi `elif` dài bằng `match` và khớp mẫu đơn giản | 007 | https://docs.python.org/3/tutorial/controlflow.html |
| 009 | `loops` — Vòng lặp | Dùng `while`, `for`, `break`, `continue` | 007 | https://docs.python.org/3/tutorial/controlflow.html |
| 010 | `lists` — List | Tạo, duyệt, cắt và sửa list | 009 | https://docs.python.org/3/tutorial/datastructures.html |
| 011 | `project-number-guess` — Mini-project: đoán số | Viết trò đoán số dùng vòng lặp, rẽ nhánh, `input` | 006–010 | https://docs.python.org/3/tutorial/controlflow.html |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 012 | `functions` — Hàm | Viết hàm có tham số, giá trị mặc định và `return` | 010 | https://docs.python.org/3/tutorial/controlflow.html |
| 013 | `tuples-dicts-sets` — Tuple, dict, set | Chọn tuple, dict hay set theo nhu cầu lưu trữ | 010 | https://docs.python.org/3/tutorial/datastructures.html |
| 014 | `scope-and-lambda` — Phạm vi và lambda | Hiểu scope, closure đơn giản và lambda | 012 | https://docs.python.org/3/tutorial/classes.html |
| 015 | `sorting-with-key` — Sắp xếp với `key` | Dùng `sorted`, `list.sort`, `key`, `reverse`; sắp theo nhiều tiêu chí và hiểu sắp xếp ổn định | 013, 014 | https://docs.python.org/3/howto/sorting.html |
| 016 | `exceptions` — Ngoại lệ | Bắt ngoại lệ cụ thể, `raise`, `finally`; tự viết ngoại lệ đơn giản | 012 | https://docs.python.org/3/tutorial/errors.html |
| 017 | `modules-and-stdlib` — Module và thư viện chuẩn | Tách code thành module và dùng vài module chuẩn | 012 | https://docs.python.org/3/tutorial/modules.html |
| 018 | `project-contact-book` — Mini-project: sổ liên lạc | Quản lý danh bạ trong dict, tách thành module, xử lý nhập sai | 012–017 | https://docs.python.org/3/tutorial/modules.html |
| 019 | `file-io` — Đọc và ghi file | Dùng `open`, chế độ đọc/ghi và `pathlib` để thao tác đường dẫn | 016 | https://docs.python.org/3/tutorial/inputoutput.html |
| 020 | `csv-and-json` — CSV và JSON | Đọc/ghi CSV bằng `csv`, đọc/ghi JSON bằng `json` | 019 | https://docs.python.org/3/library/csv.html; https://docs.python.org/3/library/json.html |
| 021 | `datetime-zoneinfo` — Ngày giờ và múi giờ | Dùng `datetime`, `timedelta`, `zoneinfo`; tránh lỗi naive/aware | 017 | https://docs.python.org/3/library/datetime.html |
| 022 | `virtualenv-and-pip` — venv và pip | Tạo môi trường ảo và cài package bằng pip | 017 | https://www.freecodecamp.org/news/how-to-setup-virtual-environments-in-python |
| 023 | `uv-basics` — Làm quen uv | Tạo project, thêm dependency và chạy lệnh bằng `uv` thay venv + pip | 022 | https://docs.astral.sh/uv/getting-started/ |
| 024 | `project-expense-report` — Mini-project: báo cáo chi tiêu | Đọc CSV chi tiêu, gom theo tháng, xuất JSON; chạy trong project `uv` | 019–023 | https://docs.python.org/3/library/csv.html |
| 025 | `http-requests` — Gọi HTTP bằng httpx | Gọi API công khai, đọc JSON, đặt timeout và xử lý lỗi mạng | 016, 020, 023 | https://www.python-httpx.org/quickstart/ |
| 026 | `debugging` — Debug có hệ thống | Đọc traceback, đặt `breakpoint()` và dùng `pdb` để tìm gốc lỗi | 016, 017 | https://www.freecodecamp.org/news/python-debugging-handbook; https://docs.python.org/3/library/pdb.html |
| 027 | `classes` — Lớp và đối tượng | Tạo lớp, `__init__` và phương thức | 016 | https://docs.python.org/3/tutorial/classes.html |
| 028 | `inheritance` — Kế thừa và đa hình | Tái dùng lớp cha và ghi đè phương thức | 027 | https://docs.python.org/3/tutorial/classes.html |
| 029 | `project-bank-accounts` — Mini-project: tài khoản ngân hàng | Mô hình hóa tài khoản bằng lớp, kế thừa và ngoại lệ riêng | 026, 027, 028 | https://docs.python.org/3/tutorial/classes.html |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 030 | `comprehensions` — Comprehension | Viết list/dict/set comprehension dễ đọc | 013, 028 | https://docs.python.org/3/tutorial/datastructures.html |
| 031 | `iterators-generators` — Iterator và generator | Viết `__iter__`/`__next__`, hàm `yield` và generator expression; xử lý dữ liệu lười | 030 | https://docs.python.org/3/howto/functional.html |
| 032 | `decorators` — Decorator | Viết decorator bọc hàm mà không đổi chữ ký (`functools.wraps`) | 014 | https://docs.python.org/3/library/functools.html |
| 033 | `context-managers` — Context manager | Viết `with` bằng `__enter__/__exit__` và `contextlib` | 016, 032 | https://docs.python.org/3/library/contextlib.html |
| 034 | `dunder-and-overloading` — Dunder method | Nạp chồng toán tử qua `__add__`, `__repr__` | 028 | https://docs.python.org/3/reference/datamodel.html |
| 035 | `enums` — Enum | Thay hằng số rời rạc bằng `Enum`, `IntEnum`, `auto` | 028 | https://docs.python.org/3/library/enum.html |
| 036 | `regex` — Biểu thức chính quy | Tìm, trích và thay chuỗi bằng module `re`; biết khi nào phương thức chuỗi là đủ | 005, 019 | https://docs.python.org/3/howto/regex.html |
| 037 | `project-text-pipeline` — Mini-project: xử lý file log lớn | Đọc file lớn bằng generator, trích dữ liệu bằng regex, đếm và lọc dòng, không nạp hết vào RAM | 030–036 | https://docs.python.org/3/howto/functional.html |
| 038 | `type-hints` — Type hint | Chú thích kiểu cho hàm và biến, đọc lỗi từ mypy | 012 | https://docs.python.org/3/library/typing.html |
| 039 | `dataclasses` — Dataclass | Thay lớp dữ liệu thủ công bằng `@dataclass` | 038 | https://docs.python.org/3/library/dataclasses.html |
| 040 | `pytest-basics` — Test với pytest | Viết test hàm, chạy pytest và đọc kết quả | 038 | https://docs.pytest.org/en/stable/getting-started.html |
| 041 | `fixtures-and-parametrize` — Fixture và parametrize | Dùng fixture, marker và parametrize cho test lặp lại | 040 | https://docs.pytest.org/en/stable/how-to/fixtures.html |
| 042 | `logging` — Logging | Dùng module `logging`: level, handler, formatter; không log dữ liệu nhạy cảm | 017 | https://docs.python.org/3/howto/logging.html |
| 043 | `sqlite3-from-python` — SQL từ Python | Dùng `sqlite3` với tham số ràng buộc, đóng transaction đúng cách | 033, `database/core#024` | https://docs.python.org/3/library/sqlite3.html |
| 044 | `project-tested-inventory` — Mini-project: kho hàng có test | Quản lý kho bằng dataclass và SQLite, có pytest và log | 038–043 | https://docs.pytest.org/en/stable/getting-started.html |
| 045 | `pyproject-toml` — pyproject.toml | Khai báo metadata, dependency và cấu hình công cụ trong `pyproject.toml` | 023, 040 | https://packaging.python.org/en/latest/guides/writing-pyproject-toml/ |
| 046 | `ruff` — Lint và format bằng ruff | Chạy `ruff check`, `ruff format`; cấu hình trong `pyproject.toml` | 045 | https://docs.astral.sh/ruff/tutorial/ |
| 047 | `build-and-publish` — Build và publish package | Build wheel/sdist, thử trên TestPyPI và biết quy trình lên PyPI | 045 | https://packaging.python.org/en/latest/tutorials/packaging-projects/ |
| 048 | `poetry-vs-uv` — Poetry và uv | So sánh Poetry và uv: khóa dependency, lệnh, tốc độ; chọn theo tình huống | 023, 045 | https://www.freecodecamp.org/news/how-to-manage-your-python-projects-with-poetry |
| 049 | `asyncio-basics` — async/await cơ bản | Viết coroutine, `await`, `asyncio.run`, `gather`; phân biệt với thread | 031, 033 | https://docs.python.org/3/library/asyncio-task.html |
| 050 | `project-async-fetcher` — Mini-project: gọi nhiều tác vụ song song | Chạy 20 tác vụ giả lập chờ I/O bằng `asyncio` và đo thời gian so với tuần tự | 049 | https://docs.python.org/3/library/asyncio-task.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 051 | `project-layout` — Cấu trúc project | Tách `src/`, `tests/`, config và entry point rõ ràng | 045, 048 | https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/ |
| 052 | `type-checking-mypy` — Kiểm tra kiểu bằng mypy | Chạy mypy với cấu hình strict dần, xử lý `Optional`, generic, `Protocol` | 038, 051 | https://mypy.readthedocs.io/en/stable/getting_started.html |
| 053 | `app-config` — Cấu hình theo môi trường | Đọc cấu hình từ biến môi trường, tách dev/prod, không đưa bí mật vào code | 042, 051 | https://12factor.net/config |
| 054 | `threading` — Thread | Tạo thread, `Lock`, `Queue`; nhận ra race condition | 049 | https://docs.python.org/3/library/threading.html |
| 055 | `multiprocessing` — Đa tiến trình | Chạy việc nặng CPU bằng `multiprocessing` và hiểu chi phí chia sẻ dữ liệu | 054 | https://docs.python.org/3/library/multiprocessing.html |
| 056 | `concurrent-futures` — ThreadPool và ProcessPool | Dùng `ThreadPoolExecutor`, `ProcessPoolExecutor` và `Future` | 054, 055 | https://docs.python.org/3/library/concurrent.futures.html |
| 057 | `project-parallel-tasks` — Mini-project: xử lý ảnh song song | Resize hàng loạt file bằng pool, đo tăng tốc và giải thích kết quả | 054–056 | https://docs.python.org/3/library/concurrent.futures.html |
| 058 | `data-pipeline` — Pipeline dữ liệu | Đọc, biến đổi và ghi dữ liệu có kiểm tra kiểu và log | 039, 042, 052 | https://www.freecodecamp.org/news/the-etl-pipeline-handbook-how-to-build-a-production-grade-pipeline-in-python |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 059 | `cpython-bytecode` — Bytecode và trình thông dịch | Đọc bytecode bằng `dis`, giải thích frame và vòng lặp đánh giá | 034 | https://docs.python.org/3/library/dis.html |
| 060 | `object-model-and-gc` — Object model và bộ nhớ | Giải thích đối tượng, đếm tham chiếu, GC chu trình và vòng đời biến | 059 | https://docs.python.org/3/library/gc.html |
| 061 | `gil-internals` — GIL bên trong | Giải thích GIL, khi nào nhả; bản free-threaded được hỗ trợ chính thức từ Python 3.14 và cái giá của nó | 054, 060 | https://docs.python.org/3/glossary.html; https://docs.python.org/3/whatsnew/3.14.html |
| 062 | `gil-case-study` — Case study: thread, process hay async | Chọn thread, process hay async cho ba bài toán thật dựa trên đo đạc | 049, 055, 061 | https://docs.python.org/3/howto/free-threading-python.html |
| 063 | `profiling-tools` — Công cụ profile | Dùng `cProfile`, `tracemalloc`, `timeit`; đọc kết quả; biết package `profiling` và bộ lấy mẫu Tachyon mới từ Python 3.15 | 060 | https://docs.python.org/3/library/profile.html; https://docs.python.org/3/whatsnew/3.15.html |
| 064 | `profiling-case-study` — Case study: tối ưu một chương trình chậm | Profile, sửa điểm nghẽn và chứng minh cải thiện bằng số | 063 | https://docs.python.org/3/library/tracemalloc.html |
| 065 | `project-speed-up` — Mini-project: làm nhanh pipeline | Áp dụng profile lên `data-pipeline` và giảm thời gian chạy có chứng cứ | 058, 063, 064 | https://docs.python.org/3/library/profile.html |
| 066 | `type-checking-at-scale` — Type checking quy mô lớn | Áp dụng mypy dần cho codebase cũ mà không chặn CI | 052 | https://mypy.readthedocs.io/en/stable/existing_code.html |
| 067 | `packaging-strategy` — Chiến lược đóng gói | So sánh pip, Poetry, uv và chọn theo team | 047, 048, 066 | https://packaging.python.org/en/latest/guides/tool-recommendations/ |
| 068 | `llm-pipeline-foundation` — Nền tảng cho LLM | Chuẩn bị dữ liệu, gọi API và đánh giá kết quả có test | 025, 058, 063 | https://platform.claude.com/docs/en/get-started |
| 069 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề cho người mới | 062, 064, 067 | — |

## Đối chiếu từ `roadmap/python.md`

| Cũ | Mới |
|---|---|
| 001–006 | `python/core#001–006` |
| 007 conditionals, 008 loops, 009 lists | `#007`, `#009`, `#010` |
| 010 functions, 011 tuples-and-dicts, 012 scope-and-lambda | `#012`, `#013`, `#014` |
| 013 modules-and-stdlib | `#017` |
| 014 virtualenv-and-pip | `#022` |
| 015 exceptions | `#016` (đưa lên sớm, ngay sau hàm, theo bản nghiên cứu) |
| 016 classes, 017 inheritance | `#027`, `#028` |
| 018 comprehensions | `#030` |
| 019 decorators | `#032` |
| 020 dunder-and-overloading | `#034` |
| 021 type-hints, 022 dataclasses | `#038`, `#039` |
| 023 pytest-basics, 024 fixtures-and-parametrize | `#040`, `#041` |
| 025 packaging | `#045` (`pyproject-toml`), `#047` (`build-and-publish`) |
| 026 poetry | `#048` (`poetry-vs-uv`) |
| 027 fastapi-first-app | `python/fastapi#001` |
| 028 debugging | `#026` |
| 029 project-layout | `#051` |
| 030 sqlalchemy-orm | `python/fastapi#010` |
| 031 pydantic-models | `python/fastapi#004`, `#008` |
| 032 fastapi-dependency-injection | `python/fastapi#009` |
| 033 fastapi-sqlalchemy | `python/fastapi#011` |
| 034 async-endpoints | `python/fastapi#014` (khái niệm async ở `#049`) |
| 035 fastapi-testing | `python/fastapi#016` |
| 036 migrations | `python/fastapi#012` (Alembic); Django ở `python/django#004` |
| 037 fastapi-queue | `python/fastapi#021` (nền ở `python/fastapi#020`) |
| 038 cpython-internals | `#059`, `#060` |
| 039 gil-and-concurrency | `#061`, `#062` (nền ở `#054–056`) |
| 040 performance-profiling | `#063`, `#064` |
| 041 type-checking-at-scale | `#066` (nền ở `#052`) |
| 042 packaging-strategy | `#067` |
| 043 logging-and-config | `#042` (logging), `#053` (cấu hình) |
| 044 data-pipeline | `#058` (dùng `sqlite3` thay cho SQLAlchemy; SQLAlchemy ở `python/fastapi#010`) |
| 045 llm-pipeline-foundation | `#068` |
| 046 architecture-tradeoffs | `python/fastapi#032`; so sánh FastAPI/Django ở `python/django#033` |
| 047 capstone-teaching | `#069`; mỗi track framework có capstone riêng |

Không bỏ bài nào của roadmap cũ.

Bài mới: `#008`, `#011`, `#018–021`, `#023`, `#024`, `#029`, `#031`, `#033`,
`#035`, `#037`, `#043`, `#044`, `#049`, `#050`, `#052`, `#054–057`, `#059–062`,
`#064`, `#065`.

Thêm 2026-12-22: `#025` (`http-requests`), `#046` (`ruff`).

Cập nhật 2026-12-22 (rà cho người mới): thêm `sorting-with-key` (`#015`), `regex` (`#036`); `debugging` từ L3 lên L1 (`#026`).
