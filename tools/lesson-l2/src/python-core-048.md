title: Poetry và uv: chọn công cụ quản lý dự án
+ https://python-poetry.org/docs/basic-usage/
+ https://docs.astral.sh/uv/concepts/projects/sync/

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

## Ví dụ mẫu (I Do): cùng một việc, hai công cụ

`uv_flow.sh`:

@@out uv_flow.sh

`poetry_flow.sh`:

@@out poetry_flow.sh

Hai quy trình gần như trùng nhau. Khác ở cách viết phiên bản: Poetry thêm ngoặc, `httpx (>=0.28,<1)`. Cả hai đều đúng chuẩn, và công cụ nào cũng đọc được của công cụ kia.

## File khóa lỗi thời

Ai đó sửa tay `pyproject.toml` mà quên cập nhật file khóa (`stale_lock.sh`):

@@out stale_lock.sh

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
=====QUIZ
# Quiz: Poetry và uv

Trả lời mà không mở lại bài.

1. Kể bốn việc mà cả hai công cụ cùng làm.
2. `pyproject.toml` ghi `httpx>=0.28,<1`. File khóa ghi gì thêm, và để làm gì?
3. CI báo file khóa không khớp. Nguyên nhân thường gặp là gì? Sửa bằng lệnh nào?
4. Vì sao CI nên dùng `uv sync --locked` thay vì `uv sync`?
5. Bạn thấy `poetry.lock` trong repo vừa clone. Lệnh nào cài thư viện, lệnh nào chạy test?
6. Đồng nghiệp chạy `pip install requests` trong môi trường của dự án và code chạy được. Vì sao CI hỏng?
7. File khóa bị xung đột khi gộp nhánh. Các bước xử lý?
8. Nêu một lý do hợp lý để **không** chuyển từ Poetry sang uv.

<details><summary>Đáp án gợi ý</summary>

1. Môi trường ảo, tìm bộ phiên bản hợp nhau, file khóa, build và phát hành.
2. Phiên bản chính xác và mã băm của mọi gói, kể cả gói gián tiếp, để cài lại giống hệt.
3. Sửa `pyproject.toml` mà quên khóa lại. `uv lock` hoặc `poetry lock`.
4. Nó dừng khi file khóa lỗi thời thay vì lặng lẽ cập nhật.
5. `poetry install`; `poetry run pytest`.
6. `requests` không có trong `pyproject.toml` nên CI không cài.
7. Giải xung đột ở `pyproject.toml`, lấy một bản file khóa bất kỳ, chạy lại lệnh khóa.
8. Dự án đang ổn, CI và quy trình nhóm đã dựa vào Poetry, tốc độ không phải vấn đề.

</details>
