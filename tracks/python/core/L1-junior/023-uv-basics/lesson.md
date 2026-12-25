---
title: "Quản lý dự án Python bằng uv"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/022-virtualenv-and-pip
status: verified
scene3d: null
sources:
  - https://docs.astral.sh/uv/getting-started/installation/  # cài uv
  - https://docs.astral.sh/uv/guides/projects/  # uv init, add, run, uv.lock, .python-version
  - https://docs.astral.sh/uv/concepts/projects/init/  # --no-package
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo một dự án bằng `uv init` và nói được vai trò của từng file sinh ra.
- Thêm, gỡ package bằng `uv add`, `uv remove`.
- Chạy chương trình bằng `uv run` mà không cần kích hoạt môi trường ảo.
- Dựng lại dự án trên máy khác từ `uv.lock`.

# Giải thích

Bài 022 cần nhớ nhiều bước: tạo `.venv`, kích hoạt, cài, `freeze`. Quên một bước
là `requirements.txt` lệch với thực tế. **uv** gộp các bước đó vào một công cụ, và
chạy nhanh hơn `pip` nhiều. Bên dưới nó vẫn dùng môi trường ảo và package từ PyPI
như bạn đã biết.

## 1. Cài uv

| Hệ điều hành | Lệnh |
|---|---|
| Linux, macOS | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| Windows (PowerShell) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` |

Mở terminal mới, gõ `uv --version` để kiểm tra. Bài này chạy trên uv 0.13. uv tự
tải được cả Python khi dự án cần bản mà máy chưa có.

## 2. Các file của dự án

`uv init --no-package shop` tạo thư mục `shop`. Dự án có các file sau; `uv.lock`
và `.venv/` chỉ xuất hiện khi chạy `uv run`, `uv add` hoặc `uv sync` lần đầu:

| File | Vai trò | Lên Git? |
|---|---|---|
| `pyproject.toml` | tên dự án, package cần dùng | có |
| `.python-version` | phiên bản Python của dự án | có |
| `main.py` | chương trình mẫu | có |
| `uv.lock` | phiên bản chính xác của mọi package, uv tự ghi | có |
| `.venv/` | môi trường ảo, uv tự tạo khi cần | không |

`--no-package` dành cho chương trình chạy trực tiếp như ở track này. Bản uv hiện
tại nếu không có tùy chọn đó sẽ đặt code trong `src/shop/` để đóng gói; cách này
học ở L2.

## 3. `pyproject.toml` và `uv.lock` khác nhau thế nào

`pyproject.toml` ghi điều bạn **muốn**: `httpx>=0.29.0`, tức là bản 0.29.0 trở
lên. `uv.lock` ghi điều **đang dùng**: đúng bản nào, kể cả các package đi kèm. Nhờ
`uv.lock`, hai người mở dự án cách nhau nửa năm vẫn cài cùng một bộ. Không sửa
`uv.lock` bằng tay.

## 4. Các lệnh hằng ngày

| Việc | pip + venv | uv |
|---|---|---|
| Thêm package | kích hoạt, `pip install`, `pip freeze` | `uv add httpx` |
| Gỡ | `pip uninstall`, `pip freeze` | `uv remove httpx` |
| Chạy | kích hoạt, `python main.py` | `uv run main.py` |
| Dựng lại | tạo venv, `pip install -r ...` | `uv sync` |

`uv run` kiểm tra môi trường khớp với `uv.lock` rồi mới chạy, nên không cần kích
hoạt gì.

## Dễ nhầm

- `uv sync` làm môi trường khớp với `uv.lock`, không tự lên bản mới. Muốn lên bản
  mới: `uv lock --upgrade-package httpx`, rồi `uv sync`, chạy thử và commit `uv.lock`.
- Xóa dòng `import rich` trong code không gỡ package: uv chỉ nhìn `pyproject.toml`.
  Gỡ bằng `uv remove rich`.
- Đứng trong thư mục con của dự án vẫn dùng được `uv add`: uv đi ngược lên tới khi
  gặp `pyproject.toml`.

# Ví dụ

`bash code/run.sh` tạo dự án trong thư mục tạm và chạy thử, không cần mạng; phần
`uv add` cần mạng nên bạn tự gõ theo.

## Ví dụ mẫu (I Do): dự án đầu tiên

```bash
uv init --no-package shop
cd shop
uv run main.py
```

Dòng cuối in:

```text
Hello from shop!
```

Nội dung `pyproject.toml` vừa tạo (số phiên bản Python tùy máy):

```toml
[project]
name = "shop"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.14"
dependencies = []
```

Thêm một package rồi dùng nó:

```bash
uv add httpx
uv tree
```

Sau lệnh đầu, `dependencies` trong `pyproject.toml` có thêm dòng `"httpx>=..."`,
và `uv.lock` được cập nhật. `uv tree` vẽ `httpx` cùng các package nó kéo theo.

Vì sao làm thế này?

- Không có bước tạo hay kích hoạt môi trường ảo: lần `uv run` đầu tiên tự tạo
  `.venv`.
- `uv add` sửa cả ba nơi cùng lúc (`pyproject.toml`, `uv.lock`, `.venv`), nên danh
  sách package không bao giờ lệch với thực tế.
- Đừng sửa `.venv` bằng `pip install`: uv không ghi lại lần cài đó, và lần đồng bộ
  sau có thể gỡ mất.

## Cùng làm (We Do): nhận dự án từ người khác

Yêu cầu: đồng nghiệp gửi link Git của dự án `shop`. Bạn tải về, dựng môi trường,
chạy, thêm package `rich`, rồi chọn file để commit.

Điền các chỗ trống. Gợi ý: package mới ảnh hưởng tới đúng hai file do Git theo
dõi.

```bash
git clone <link> shop
cd shop
uv ____            # cài đúng các bản trong uv.lock
uv ____ main.py
uv ____ rich
git add ____ ____
```

Đáp án: `sync`, `run`, `add`, `pyproject.toml uv.lock`.

Có thể bỏ `uv sync` vì `uv run` tự làm bước đó. Gõ riêng khi muốn cài xong trước,
ví dụ trước khi mất mạng.

## Tự làm (You Do)

1. Tạo dự án `greeting`, sửa `main.py` để in `Xin chào từ uv`, chạy bằng
   `uv run main.py`.
2. Trong dự án đó, thêm `rich`, xem `uv tree`, rồi gỡ `rich` và xem lại
   `pyproject.toml`. `dependencies` phải trở về `[]`.
3. Xóa thư mục `.venv`, rồi chạy lại `uv run main.py`. Giải thích vì sao chương
   trình vẫn chạy.
4. **`you_do_4_read_toml.py`** — thư viện chuẩn có `tomllib` để đọc TOML. Viết
   chương trình đọc `sample_pyproject.toml` và in tên dự án cùng số package. Kết
   quả: `shop`, `2`.

# Lỗi hay gặp

## 1. Chạy bằng `python3` thay vì `uv run`

Sai: đã `uv add httpx`, nhưng gõ `python3 main.py`.

```text
ModuleNotFoundError: No module named 'httpx'
```

Vì sao: `python3` là Python của máy, còn `httpx` nằm trong `.venv` của dự án. Cách
sửa: `uv run main.py`.

## 2. Chạy lệnh uv ngoài thư mục dự án

Sai:

```bash
uv add httpx
```

Lỗi thật khi thư mục hiện tại (và các thư mục cha) không có `pyproject.toml`:

```text
error: No `pyproject.toml` found in current directory or any parent directory
```

Vì sao: uv tìm `pyproject.toml` từ thư mục hiện tại đi ngược lên. Cách sửa: `cd`
vào dự án, hoặc `uv init` nếu chưa có dự án.

## 3. Không đưa `uv.lock` lên Git

Không báo lỗi, nhưng máy khác có thể nhận phiên bản mới hơn và chạy khác đi. Vì
sao: thiếu `uv.lock`, uv chọn lại phiên bản theo khoảng ghi trong
`pyproject.toml`. Cách sửa: commit `uv.lock` cùng `pyproject.toml`; chỉ bỏ qua
`.venv/`.

# Tóm tắt

- `uv init --no-package <tên>` tạo dự án; `uv add`/`uv remove` quản lý package.
- `uv run <file>` chạy trong đúng môi trường, không cần kích hoạt.
- `pyproject.toml` ghi điều mong muốn, `uv.lock` ghi bản chính xác; commit cả
  hai.
- `uv sync` dựng lại môi trường từ `uv.lock`.

Bài tiếp theo: `024-project-expense-report` — một dự án uv đọc CSV và xuất JSON.
