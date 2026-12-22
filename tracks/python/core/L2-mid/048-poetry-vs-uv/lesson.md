---
title: "Poetry và uv: chọn công cụ quản lý dự án"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/023-uv-basics
  - tracks/python/core/L2-mid/045-pyproject-toml
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/how-to-manage-your-python-projects-with-poetry
  - https://python-poetry.org/docs/basic-usage/
  - https://docs.astral.sh/uv/concepts/projects/sync/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Làm cùng một quy trình (tạo dự án, thêm thư viện, chạy, khóa) bằng cả uv và Poetry.
2. Giải thích file khóa làm gì, và phát hiện khi nó lỗi thời.
3. So sánh hai công cụ bằng số đo trên máy mình.
4. Chọn công cụ theo tình huống thay vì theo phong trào.

# Giải thích

Bài 023 dạy uv. Khi vào một dự án có sẵn, rất có thể bạn gặp `poetry.lock`. Hai công cụ giải cùng một bài toán:

1. Tạo môi trường ảo cho dự án.
2. Tìm bộ phiên bản mà **mọi** thư viện đều chấp nhận.
3. Ghi bộ đó vào file khóa, để máy khác cài giống hệt.
4. Build và phát hành gói.

## File khóa

`pyproject.toml` ghi **khoảng** chấp nhận được. File khóa ghi **đúng** phiên bản và mã băm của mọi gói, kể cả thư viện của thư viện. Không có nó, hôm nay và tháng sau cài ra hai bộ khác nhau, và lỗi "máy tôi chạy được" bắt đầu từ đó.

## Khác nhau ở đâu?

| | uv | Poetry |
|---|---|---|
| Viết bằng | Rust, một file chạy độc lập | Python, cần có Python trước |
| Tự tải Python | có | có, bằng `poetry python install` (còn thử nghiệm) |
| File khóa | `uv.lock` | `poetry.lock` |
| Chạy lệnh | `uv run` | `poetry run` |
| Thay cho `pip`, `pipx` | `uv pip`, `uvx` | không |
| Ra đời | 2024 | 2018 |

Cả hai đọc phần `[project]` chuẩn trong `pyproject.toml` (Poetry từ bản 2.0). Vì vậy chuyển qua lại dễ hơn trước nhiều.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): cùng một việc, hai công cụ

`uv_flow.sh`:

```
$ uv init shop && cd shop
README.md
pyproject.toml
src
$ uv add "httpx>=0.28,<1"
$ uv add --dev pytest
dependencies = [
    "httpx>=0.28,<1",
]

[project.scripts]
shop = "shop:main"

[build-system]
requires = ["uv_build>=0.14.0,<0.15.0"]
build-backend = "uv_build"

[dependency-groups]
dev = [
    "pytest>=...",
]
$ uv run python -c "import httpx; print(httpx.__name__)"
httpx
$ uv sync --locked
ok
```

`poetry_flow.sh`:

```
$ poetry new shop && cd shop
README.md
pyproject.toml
src
tests
$ poetry add "httpx>=0.28,<1"
$ poetry add --group dev pytest
dependencies = [
    "httpx (>=0.28,<1)"
]
[dependency-groups]
dev = [
    "pytest (...)"
]
$ poetry run python -c "import httpx; print(httpx.__name__)"
httpx
$ poetry check --lock
All set!
```

Hai quy trình gần như trùng nhau. Khác ở cách viết phiên bản: Poetry thêm ngoặc, `httpx (>=0.28,<1)`. Cả hai đều đúng chuẩn, và công cụ nào cũng đọc được của công cụ kia.

## File khóa lỗi thời

Ai đó sửa tay `pyproject.toml` mà quên cập nhật file khóa (`stale_lock.sh`):

```
$ uv sync --locked
  cause: Requirements for `shop==0.1.0` changed from `idna<3.10` to `idna<3.9`
hint: To update the lockfile, run `uv lock`.
$ uv lock && uv sync --locked
ok
```

`--locked` nghĩa là "file khóa phải khớp, không thì dừng". Đây là cờ nên dùng trong CI. Phía Poetry, `poetry check --lock` làm việc tương tự.

## Đo tốc độ

`measure.sh` tạo hai dự án có cùng năm thư viện (FastAPI, SQLAlchemy, httpx, pytest, Ruff), xóa môi trường ảo rồi cài lại từ bộ nhớ đệm. Ba lần chạy trên máy viết bài:

```text
round 1: uv 33 ms, poetry 1100 ms
round 2: uv 65 ms, poetry 1451 ms
round 3: uv 48 ms, poetry 1419 ms
```

uv nhanh hơn khoảng 20 tới 30 lần trong phép đo này. Con số của bạn sẽ khác. Với một dự án nhỏ, chênh lệch là một giây; với CI chạy hàng trăm lần mỗi ngày thì nó đáng kể.

## Cùng làm (We Do): dịch lệnh

Bạn quen uv và vừa vào dự án dùng Poetry. Điền lệnh tương đương:

| uv | Poetry |
|---|---|
| `uv sync` | `poetry ____` |
| `uv add httpx` | `poetry ____ httpx` |
| `uv add --dev ruff` | `poetry add ____ ruff` |
| `uv run pytest` | `poetry ____ pytest` |
| `uv lock --upgrade` | `poetry ____` |

Gợi ý: Poetry gọi nhóm công cụ phát triển bằng tên nhóm.

Đáp án: `install`, `add`, `--group dev`, `run`, `update`.

## Tự làm (You Do)

1. Chạy `measure.sh` trên máy bạn. Thêm một cột: thời gian khi bộ nhớ đệm trống.
2. Lấy một dự án Poetry 2 có phần `[project]`, thử `uv sync`. File nào mới xuất hiện? Những gì trong `[tool.poetry]` bị bỏ qua?
3. Chọn công cụ cho từng tình huống và nêu lý do: (a) dự án mới, một mình; (b) công ty có 30 dự án đang dùng Poetry, chạy ổn; (c) cần nhiều phiên bản Python trên CI; (d) một script dùng một lần cần `httpx`.

Gợi ý bài 3: (a) uv; (b) giữ Poetry, chuyển khi có lý do cụ thể như CI chậm; (c) uv, vì nó tải Python rất nhanh; (d) `uv run --with httpx script.py`.

# Lỗi hay gặp

1. **Để cả `uv.lock` và `poetry.lock` trong một repo.** Hai nguồn sự thật, và chúng sẽ lệch nhau. Chọn một.
2. **Không đưa file khóa vào Git.** Đồng nghiệp và CI cài ra bộ phiên bản khác.
3. **Sửa tay file khóa, hoặc giải xung đột trong nó bằng tay.** Giải xung đột ở `pyproject.toml`, rồi chạy lại `uv lock` hoặc `poetry lock`.
4. **Dùng `pip install` bên trong dự án có uv hay Poetry.** Gói có trong môi trường của bạn nhưng không có trong `pyproject.toml`, nên máy khác thiếu nó.
5. **Chuyển công cụ chỉ vì cái mới nhanh hơn.** Tính cả công sửa CI, Dockerfile và hướng dẫn cho nhóm.

# Tóm tắt

- Hai công cụ giải cùng bài toán, và cùng đọc `[project]`.
- File khóa bảo đảm mọi máy cài giống nhau; đưa nó vào Git.
- Trong CI dùng `uv sync --locked` hoặc `poetry check --lock`.
- uv nhanh hơn nhiều và gọn hơn; Poetry lâu đời và có sẵn ở nhiều dự án.
- Trong dự án có sẵn, theo công cụ của dự án.

Bài tiếp theo: `049-asyncio-basics`, làm việc khác trong lúc chờ.
