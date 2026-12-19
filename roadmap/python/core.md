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

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình Python đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | `install-and-run` — Cài Python và chạy script | Cài Python, chạy file `.py` và dùng REPL | — | https://docs.python.org/3/tutorial/interpreter.html |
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
| 015 | `exceptions` — Ngoại lệ | Bắt ngoại lệ cụ thể, `raise`, `finally`; tự viết ngoại lệ đơn giản | 012 | https://docs.python.org/3/tutorial/errors.html |
| 016 | `modules-and-stdlib` — Module và thư viện chuẩn | Tách code thành module và dùng vài module chuẩn | 012 | https://docs.python.org/3/tutorial/modules.html |
| 017 | `project-contact-book` — Mini-project: sổ liên lạc | Quản lý danh bạ trong dict, tách thành module, xử lý nhập sai | 012–016 | https://docs.python.org/3/tutorial/modules.html |
| 018 | `file-io` — Đọc và ghi file | Dùng `open`, chế độ đọc/ghi và `pathlib` để thao tác đường dẫn | 015 | https://docs.python.org/3/tutorial/inputoutput.html |
| 019 | `csv-and-json` — CSV và JSON | Đọc/ghi CSV bằng `csv`, đọc/ghi JSON bằng `json` | 018 | Automate the Boring Stuff 1st ed. ch. 14; https://docs.python.org/3/library/csv.html |
| 020 | `datetime-zoneinfo` — Ngày giờ và múi giờ | Dùng `datetime`, `timedelta`, `zoneinfo`; tránh lỗi naive/aware | 016 | https://docs.python.org/3/library/datetime.html |
| 021 | `virtualenv-and-pip` — venv và pip | Tạo môi trường ảo và cài package bằng pip | 016 | https://www.freecodecamp.org/news/how-to-setup-virtual-environments-in-python |
| 022 | `uv-basics` — Làm quen uv | Tạo project, thêm dependency và chạy lệnh bằng `uv` thay venv + pip | 021 | https://docs.astral.sh/uv/getting-started/ |
| 023 | `project-expense-report` — Mini-project: báo cáo chi tiêu | Đọc CSV chi tiêu, gom theo tháng, xuất JSON; chạy trong project `uv` | 018–022 | https://docs.python.org/3/library/csv.html |
| 024 | `classes` — Lớp và đối tượng | Tạo lớp, `__init__` và phương thức | 015 | https://docs.python.org/3/tutorial/classes.html |
| 025 | `inheritance` — Kế thừa và đa hình | Tái dùng lớp cha và ghi đè phương thức | 024 | https://docs.python.org/3/tutorial/classes.html |
| 026 | `project-bank-accounts` — Mini-project: tài khoản ngân hàng | Mô hình hóa tài khoản bằng lớp, kế thừa và ngoại lệ riêng | 024, 025 | https://docs.python.org/3/tutorial/classes.html |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 027 | `comprehensions` — Comprehension | Viết list/dict/set comprehension dễ đọc | 013, 025 | https://docs.python.org/3/tutorial/datastructures.html |
| 028 | `iterators-generators` — Iterator và generator | Viết `__iter__`/`__next__`, hàm `yield` và generator expression; xử lý dữ liệu lười | 027 | Fluent Python 1st ed. ch. 14; https://docs.python.org/3/howto/functional.html |
| 029 | `decorators` — Decorator | Viết decorator bọc hàm mà không đổi chữ ký (`functools.wraps`) | 014 | Fluent Python 1st ed. ch. 7; Python Tricks ch. 3; https://docs.python.org/3/library/functools.html |
| 030 | `context-managers` — Context manager | Viết `with` bằng `__enter__/__exit__` và `contextlib` | 015, 029 | Fluent Python 1st ed. ch. 15; Python Tricks ch. 2; https://docs.python.org/3/library/contextlib.html |
| 031 | `dunder-and-overloading` — Dunder method | Nạp chồng toán tử qua `__add__`, `__repr__` | 025 | Fluent Python 1st ed. ch. 1, 13; https://docs.python.org/3/reference/datamodel.html |
| 032 | `enums` — Enum | Thay hằng số rời rạc bằng `Enum`, `IntEnum`, `auto` | 025 | https://docs.python.org/3/library/enum.html |
| 033 | `project-text-pipeline` — Mini-project: xử lý file log lớn | Đọc file lớn bằng generator, đếm và lọc dòng, không nạp hết vào RAM | 027–032 | https://docs.python.org/3/howto/functional.html |
| 034 | `type-hints` — Type hint | Chú thích kiểu cho hàm và biến, đọc lỗi từ mypy | 012 | https://docs.python.org/3/library/typing.html |
| 035 | `dataclasses` — Dataclass | Thay lớp dữ liệu thủ công bằng `@dataclass` | 034 | https://docs.python.org/3/library/dataclasses.html |
| 036 | `pytest-basics` — Test với pytest | Viết test hàm, chạy pytest và đọc kết quả | 034 | Mastering Python 2nd ed. ch. 10; https://docs.pytest.org/en/stable/getting-started.html |
| 037 | `fixtures-and-parametrize` — Fixture và parametrize | Dùng fixture, marker và parametrize cho test lặp lại | 036 | https://docs.pytest.org/en/stable/how-to/fixtures.html |
| 038 | `logging` — Logging | Dùng module `logging`: level, handler, formatter; không log dữ liệu nhạy cảm | 016 | https://docs.python.org/3/howto/logging.html |
| 039 | `sqlite3-from-python` — SQL từ Python | Dùng `sqlite3` với tham số ràng buộc, đóng transaction đúng cách | 030, `database/core#024` | https://docs.python.org/3/library/sqlite3.html |
| 040 | `project-tested-inventory` — Mini-project: kho hàng có test | Quản lý kho bằng dataclass và SQLite, có pytest và log | 034–039 | https://docs.pytest.org/en/stable/getting-started.html |
| 041 | `pyproject-toml` — pyproject.toml | Khai báo metadata, dependency và cấu hình công cụ trong `pyproject.toml` | 022, 036 | https://packaging.python.org/en/latest/guides/writing-pyproject-toml/ |
| 042 | `build-and-publish` — Build và publish package | Build wheel/sdist, thử trên TestPyPI và biết quy trình lên PyPI | 041 | https://packaging.python.org/en/latest/tutorials/packaging-projects/ |
| 043 | `poetry-vs-uv` — Poetry và uv | So sánh Poetry và uv: khóa dependency, lệnh, tốc độ; chọn theo tình huống | 022, 041 | https://www.freecodecamp.org/news/how-to-manage-your-python-projects-with-poetry |
| 044 | `asyncio-basics` — async/await cơ bản | Viết coroutine, `await`, `asyncio.run`, `gather`; phân biệt với thread | 028, 030 | Fluent Python 1st ed. ch. 18 (ý tưởng; cú pháp `yield from` của bản 1e đã cũ); https://docs.python.org/3/library/asyncio-task.html |
| 045 | `project-async-fetcher` — Mini-project: gọi nhiều tác vụ song song | Chạy 20 tác vụ giả lập chờ I/O bằng `asyncio` và đo thời gian so với tuần tự | 044 | https://docs.python.org/3/library/asyncio-task.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 046 | `debugging` — Debug có hệ thống | Dùng breakpoint, `pdb` và đọc traceback để tìm gốc lỗi | 029, 036 | https://www.freecodecamp.org/news/python-debugging-handbook |
| 047 | `project-layout` — Cấu trúc project | Tách `src/`, `tests/`, config và entry point rõ ràng | 041, 043 | https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/ |
| 048 | `type-checking-mypy` — Kiểm tra kiểu bằng mypy | Chạy mypy với cấu hình strict dần, xử lý `Optional`, generic, `Protocol` | 034, 047 | https://mypy.readthedocs.io/en/stable/getting_started.html |
| 049 | `app-config` — Cấu hình theo môi trường | Đọc cấu hình từ biến môi trường, tách dev/prod, không đưa bí mật vào code | 038, 047 | https://12factor.net/config |
| 050 | `threading` — Thread | Tạo thread, `Lock`, `Queue`; nhận ra race condition | 044 | https://docs.python.org/3/library/threading.html |
| 051 | `multiprocessing` — Đa tiến trình | Chạy việc nặng CPU bằng `multiprocessing` và hiểu chi phí chia sẻ dữ liệu | 050 | https://docs.python.org/3/library/multiprocessing.html |
| 052 | `concurrent-futures` — ThreadPool và ProcessPool | Dùng `ThreadPoolExecutor`, `ProcessPoolExecutor` và `Future` | 050, 051 | https://docs.python.org/3/library/concurrent.futures.html |
| 053 | `project-parallel-tasks` — Mini-project: xử lý ảnh song song | Resize hàng loạt file bằng pool, đo tăng tốc và giải thích kết quả | 050–052 | https://docs.python.org/3/library/concurrent.futures.html |
| 054 | `data-pipeline` — Pipeline dữ liệu | Đọc, biến đổi và ghi dữ liệu có kiểm tra kiểu và log | 035, 038, 048 | https://www.freecodecamp.org/news/the-etl-pipeline-handbook-how-to-build-a-production-grade-pipeline-in-python |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 055 | `cpython-bytecode` — Bytecode và trình thông dịch | Đọc bytecode bằng `dis`, giải thích frame và vòng lặp đánh giá | 031 | https://docs.python.org/3/library/dis.html |
| 056 | `object-model-and-gc` — Object model và bộ nhớ | Giải thích đối tượng, đếm tham chiếu, GC chu trình và vòng đời biến | 055 | https://docs.python.org/3/library/gc.html |
| 057 | `gil-internals` — GIL bên trong | Giải thích GIL, khi nào nhả, và hướng free-threading | 050, 056 | https://docs.python.org/3/glossary.html |
| 058 | `gil-case-study` — Case study: thread, process hay async | Chọn thread, process hay async cho ba bài toán thật dựa trên đo đạc | 044, 051, 057 | https://docs.python.org/3/howto/free-threading-python.html |
| 059 | `profiling-tools` — Công cụ profile | Dùng `cProfile`, `tracemalloc`, `timeit`; đọc kết quả | 056 | https://docs.python.org/3/library/profile.html |
| 060 | `profiling-case-study` — Case study: tối ưu một chương trình chậm | Profile, sửa điểm nghẽn và chứng minh cải thiện bằng số | 059 | https://docs.python.org/3/library/tracemalloc.html |
| 061 | `project-speed-up` — Mini-project: làm nhanh pipeline | Áp dụng profile lên `data-pipeline` và giảm thời gian chạy có chứng cứ | 054, 059, 060 | https://docs.python.org/3/library/profile.html |
| 062 | `type-checking-at-scale` — Type checking quy mô lớn | Áp dụng mypy dần cho codebase cũ mà không chặn CI | 048 | https://mypy.readthedocs.io/en/stable/existing_code.html |
| 063 | `packaging-strategy` — Chiến lược đóng gói | So sánh pip, Poetry, uv và chọn theo team | 042, 043, 062 | https://packaging.python.org/en/latest/guides/tool-recommendations/ |
| 064 | `llm-pipeline-foundation` — Nền tảng cho LLM | Chuẩn bị dữ liệu, gọi API và đánh giá kết quả có test | 054, 059 | https://docs.anthropic.com/en/api/getting-started |
| 065 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề cho người mới | 058, 060, 063 | — |

## Đối chiếu từ `roadmap/python.md`

| Cũ | Mới |
|---|---|
| 001–006 | `python/core#001–006` |
| 007 conditionals, 008 loops, 009 lists | `#007`, `#009`, `#010` |
| 010 functions, 011 tuples-and-dicts, 012 scope-and-lambda | `#012`, `#013`, `#014` |
| 013 modules-and-stdlib | `#016` |
| 014 virtualenv-and-pip | `#021` |
| 015 exceptions | `#015` (đưa lên sớm, ngay sau hàm, theo bản nghiên cứu) |
| 016 classes, 017 inheritance | `#024`, `#025` |
| 018 comprehensions | `#027` |
| 019 decorators | `#029` |
| 020 dunder-and-overloading | `#031` |
| 021 type-hints, 022 dataclasses | `#034`, `#035` |
| 023 pytest-basics, 024 fixtures-and-parametrize | `#036`, `#037` |
| 025 packaging | `#041` (`pyproject-toml`), `#042` (`build-and-publish`) |
| 026 poetry | `#043` (`poetry-vs-uv`) |
| 027 fastapi-first-app | `python/fastapi#001` |
| 028 debugging | `#046` |
| 029 project-layout | `#047` |
| 030 sqlalchemy-orm | `python/fastapi#010` |
| 031 pydantic-models | `python/fastapi#004`, `#008` |
| 032 fastapi-dependency-injection | `python/fastapi#009` |
| 033 fastapi-sqlalchemy | `python/fastapi#011` |
| 034 async-endpoints | `python/fastapi#014` (khái niệm async ở `#044`) |
| 035 fastapi-testing | `python/fastapi#016` |
| 036 migrations | `python/fastapi#012` (Alembic); Django ở `python/django#004` |
| 037 fastapi-queue | `python/fastapi#021` (nền ở `python/fastapi#020`) |
| 038 cpython-internals | `#055`, `#056` |
| 039 gil-and-concurrency | `#057`, `#058` (nền ở `#050–052`) |
| 040 performance-profiling | `#059`, `#060` |
| 041 type-checking-at-scale | `#062` (nền ở `#048`) |
| 042 packaging-strategy | `#063` |
| 043 logging-and-config | `#038` (logging), `#049` (cấu hình) |
| 044 data-pipeline | `#054` (dùng `sqlite3` thay cho SQLAlchemy; SQLAlchemy ở `python/fastapi#010`) |
| 045 llm-pipeline-foundation | `#064` |
| 046 architecture-tradeoffs | `python/fastapi#032`; so sánh FastAPI/Django ở `python/django#033` |
| 047 capstone-teaching | `#065`; mỗi track framework có capstone riêng |

Không bỏ bài nào của roadmap cũ.

Bài mới: `#008`, `#011`, `#017–020`, `#022`, `#023`, `#026`, `#028`, `#030`,
`#032`, `#033`, `#039`, `#040`, `#044`, `#045`, `#048`, `#050–053`, `#055–058`,
`#060`, `#061`.
