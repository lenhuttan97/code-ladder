---
title: "Môi trường ảo venv và cài package bằng pip"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/017-modules-and-stdlib
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/venv.html  # tạo, kích hoạt môi trường ảo, pip install, pip freeze
  - https://docs.python.org/3/library/venv.html  # cấu trúc thư mục, sys.prefix
  - https://packaging.python.org/en/latest/specifications/externally-managed-environments/  # lỗi externally-managed-environment
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích vì sao mỗi dự án cần một môi trường riêng.
- Tạo, kích hoạt và thoát môi trường ảo trên Linux, macOS và Windows.
- Cài, xem, gỡ package bằng `pip`, và ghi lại danh sách vào `requirements.txt`.
- Kiểm tra chương trình đang chạy bằng Python nào khi gặp
  `ModuleNotFoundError`.

# Giải thích

Bài 017 dùng thư viện chuẩn có sẵn. Còn rất nhiều thư viện do người khác viết,
đăng ở https://pypi.org. Một thư viện đóng gói để cài gọi là **package**, và
`pip` là công cụ đi kèm Python để tải và cài chúng.

## 1. Vì sao không cài thẳng vào máy

Dự án A cần thư viện X bản 1, dự án B cần bản 2. Cài chung một chỗ thì bản sau
đè bản trước, một trong hai dự án hỏng. Trên Ubuntu và Debian còn thêm một lý do:
hệ điều hành dùng chính Python đó cho công cụ của mình, nên `pip install` vào
Python của hệ thống bị chặn.

**Môi trường ảo** (virtual environment) là một thư mục có Python và chỗ cài
package riêng. Mỗi dự án một thư mục, không đụng nhau.

## 2. Tạo và kích hoạt

Trong thư mục dự án:

| Việc | Linux, macOS | Windows (PowerShell) |
|---|---|---|
| Tạo | `python3 -m venv .venv` | `py -m venv .venv` |
| Kích hoạt | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| Thoát | `deactivate` | `deactivate` |

`-m venv` chạy module `venv` của thư viện chuẩn; `.venv` là tên thư mục theo thói
quen chung. Trên Ubuntu, nếu báo thiếu `ensurepip` thì cài gói hệ thống
`python3-venv`.

Kích hoạt xong, đầu dòng lệnh có `(.venv)`, và lệnh `python`, `pip` trỏ vào thư
mục này. Kích hoạt chỉ có hiệu lực trong cửa sổ terminal đó. Không kích hoạt cũng
chạy được, chỉ cần gọi thẳng `.venv/bin/python app.py`.

## 3. Các lệnh `pip`

- `python -m pip install httpx`: cài bản mới nhất; `httpx==0.29.0` cài đúng bản.
- `python -m pip list`: xem đã cài gì.
- `python -m pip uninstall httpx`: gỡ.

Viết `python -m pip` thay cho `pip` để chắc chắn package vào đúng Python đang
dùng.

## 4. `requirements.txt`: công thức dựng lại môi trường

Người khác không cần chép `.venv` của bạn, họ cần danh sách package:

- `python -m pip freeze > requirements.txt` ghi tên và phiên bản.
- `python -m pip install -r requirements.txt` cài lại đúng như vậy.

Đưa `requirements.txt` vào Git, còn `.venv/` thì ghi vào `.gitignore`: thư mục này
lớn, phụ thuộc máy, và tạo lại được bất cứ lúc nào.

## Dễ nhầm

- Đã có `httpx` thì `pip install httpx` báo `Requirement already satisfied` rồi dừng.
  Nâng cấp bằng `python -m pip install --upgrade httpx`, chạy thử, rồi `freeze` lại.
- `pip uninstall httpx` chỉ gỡ đúng `httpx`; các package cài kèm như `idna` vẫn còn.
  Muốn sạch thì xóa `.venv`, tạo lại và cài những gói cần dùng.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` tạo môi trường ảo trong thư mục
tạm và kiểm tra tất cả, không cần mạng.

## Ví dụ mẫu (I Do): đang chạy Python nào?

File `where_am_i.py`:

```python
import sys

in_venv = sys.prefix != sys.base_prefix
print("Trong môi trường ảo:", in_venv)
```

Chạy lần lượt trong terminal:

```bash
python3 where_am_i.py
python3 -m venv .venv
source .venv/bin/activate
python where_am_i.py
python -m pip list
deactivate
```

Kết quả của hai lần chạy `where_am_i.py`:

```text
Trong môi trường ảo: False
Trong môi trường ảo: True
```

Vì sao làm thế này?

- `sys.prefix` là thư mục của Python đang chạy, `sys.base_prefix` là Python gốc
  đã tạo ra nó. Khác nhau nghĩa là đang ở trong môi trường ảo.
- Trước khi kích hoạt gõ `python3`; sau khi kích hoạt gõ `python` là đủ.
- `pip list` lúc này chỉ có `pip`: môi trường mới bắt đầu trống, không kéo theo
  package của máy.
- Muốn xem cả đường dẫn, thêm `print(sys.executable)`.

## Cùng làm (We Do): dựng dự án có `requirements.txt`

Yêu cầu: tạo môi trường ảo, cài `httpx`, ghi lại danh sách, xóa môi trường rồi
dựng lại từ danh sách. Bước này cần mạng.

Điền các chỗ trống. Gợi ý: một lệnh **ghi ra** danh sách, một lệnh **cài từ** danh
sách.

```bash
python3 -m ____ .venv
source .venv/bin/activate
python -m pip install httpx
python -m pip ____ > requirements.txt
deactivate
rm -r .venv

python3 -m venv .venv
source .venv/bin/activate
python -m pip install ____ requirements.txt
```

Đáp án: `venv`, `freeze`, `-r`.

Mở `requirements.txt` sẽ thấy nhiều dòng hơn một package đã cài, dạng
`httpx==0.29.0`, `idna==...`. Các dòng còn lại là package mà `httpx` cần, `pip`
tự cài theo.

`rm -r .venv` xóa cả thư mục. Kiểm tra kỹ bạn đang đứng đúng thư mục dự án trước
khi gõ. Môi trường ảo xóa được thoải mái vì nó không chứa code của bạn.

## Tự làm (You Do)

1. **`you_do_1_warn.py`** — viết chương trình in `Đã sẵn sàng` khi chạy trong môi
   trường ảo, ngược lại in `Hãy kích hoạt .venv trước`. Chạy cả hai cách.
2. **`you_do_2_parse.py`** — viết `parse_requirement(line)` tách `"httpx==0.29.0"`
   thành tuple `("httpx", "0.29.0")`; dòng không ghi phiên bản thì phần thứ hai
   là `None`. Thử với `"httpx==0.29.0"` và `"rich"`. Kết quả:
   `('httpx', '0.29.0')`, `('rich', None)`.
3. **`you_do_3_installed.py`** — tra docs `importlib.metadata`, viết
   `installed_version(name)` trả về phiên bản hoặc `chưa cài`. Thử với
   `"khong-co-goi-nay"`. Kết quả: `chưa cài`.

# Lỗi hay gặp

## 1. Cài vào Python của hệ thống

Sai, trên Ubuntu hoặc Debian khi chưa kích hoạt môi trường ảo:

```bash
pip install httpx
```

Lỗi thật:

```text
error: externally-managed-environment
```

Vì sao: hệ điều hành quản lý Python này và chặn `pip` để công cụ hệ thống không
hỏng. Cách sửa: tạo và kích hoạt `.venv`. Trên mạng hay có người khuyên thêm
`--break-system-packages`; đúng như tên gọi, nó bỏ qua lớp bảo vệ đó, đừng dùng.

## 2. Đã cài mà vẫn báo không có

Sai (`broken_not_installed.py`), chạy bằng Python ngoài môi trường ảo:

```python
import goi_chua_cai

print(goi_chua_cai)
```

Lỗi thật:

```text
ModuleNotFoundError: No module named 'goi_chua_cai'
```

Vì sao: package nằm trong `.venv` nhưng chương trình chạy bằng Python khác: mở
terminal mới quên kích hoạt, hoặc trình soạn thảo chọn Python khác. Cách sửa: in
`sys.executable` xem đang dùng Python nào, kích hoạt lại, và chọn đúng Python của
`.venv` trong trình soạn thảo.

## 3. Đưa `.venv` lên Git hoặc chép sang máy khác

Không báo lỗi ngay, nhưng máy khác chạy không được. Vì sao: bên trong `.venv` có
đường dẫn cố định của máy bạn, và có file biên dịch riêng cho hệ điều hành. Cách
sửa: ghi `.venv/` vào `.gitignore`, chỉ chia sẻ `requirements.txt`. Đổi chỗ thư
mục dự án thì cũng nên xóa và tạo lại `.venv`.

# Tóm tắt

- Mỗi dự án một môi trường ảo: `python3 -m venv .venv`, rồi kích hoạt.
- `python -m pip install`, `list`, `uninstall` làm việc trong môi trường đang
  kích hoạt.
- `pip freeze > requirements.txt` ghi lại, `pip install -r requirements.txt` dựng
  lại.
- `ModuleNotFoundError` dù đã cài: xem `sys.executable` trước.
- Không đưa `.venv` lên Git.

Bài tiếp theo: `023-uv-basics` — một công cụ làm gọn tất cả các bước này.
