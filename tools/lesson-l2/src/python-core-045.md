title: pyproject.toml: một file mô tả cả dự án
+ https://docs.astral.sh/uv/concepts/projects/dependencies/
+ https://packaging.python.org/en/latest/specifications/dependency-groups/

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc và viết phần `[project]`: tên, phiên bản, Python cần có, thư viện cần có.
2. Phân biệt thư viện cần khi **chạy** với công cụ chỉ cần khi **phát triển**.
3. Tạo lệnh gõ được trong terminal bằng `[project.scripts]`.
4. Gom cấu hình của các công cụ vào `[tool.*]`.

# Giải thích

Bài 023 tạo dự án bằng `uv` và nó sinh ra `pyproject.toml`. Bạn chưa cần đọc file đó. Bây giờ dự án có người khác cài, có test, có công cụ kiểm tra, nên cần hiểu nó.

Trước đây, thông tin này nằm rải ở `setup.py`, `requirements.txt`, `pytest.ini`, `setup.cfg`. `pyproject.toml` là chuẩn chung thay cho tất cả, và mọi công cụ hiện đại đều đọc nó.

## Bốn phần

| Phần | Trả lời |
|---|---|
| `[project]` | Đây là gì, phiên bản mấy, cần Python nào, cần thư viện nào? |
| `[dependency-groups]` | Người **phát triển** cần thêm gì? |
| `[build-system]` | Dùng công cụ nào để đóng gói? |
| `[tool.<tên>]` | Cấu hình riêng của từng công cụ |

## Ghi phiên bản thế nào?

- **Khoảng** trong `pyproject.toml`: `httpx>=0.27,<1`. Nó nói dự án **chấp nhận** những gì.
- **Chính xác** trong `uv.lock`: `httpx 0.28.1`. Nó nói lần cài này **đã dùng** gì.

Đưa cả hai vào Git. File đầu do bạn viết, file sau do công cụ sinh ra.

# Ví dụ

## Ví dụ mẫu (I Do): công cụ đếm từ

Dự án nằm trong `code/project/`:

```text
project/
├─ pyproject.toml
├─ README.md
├─ src/wordcount/__init__.py    hàm top_words
├─ src/wordcount/cli.py         hàm main cho dòng lệnh
└─ tests/test_wordcount.py
```

`pyproject.toml`:

@@code project/pyproject.toml

Đọc từng phần:

- `name` là tên khi **cài** (`pip install wordcount-demo`); `wordcount` là tên khi **import**. Hai tên có thể khác nhau.
- `requires-python = ">=3.12"`: máy có Python cũ hơn sẽ bị từ chối ngay lúc cài, với lý do rõ ràng.
- `wordcount = "wordcount.cli:main"`: tạo lệnh `wordcount`, chạy hàm `main` trong module `wordcount.cli`. Số mà hàm trả về là mã thoát.
- `pytest` nằm ở nhóm `dev`, nên người chỉ **dùng** công cụ không phải tải nó.
- Code nằm trong `src/`. Test vì thế chạy với bản đã **cài**, giống như người dùng thật, thay vì tình cờ nhặt được thư mục hiện tại.

Phần dòng lệnh, `src/wordcount/cli.py`:

@@code project/src/wordcount/cli.py

Cài và chạy (`demo.sh`):

@@out demo.sh

`uv sync` cài chính dự án ở chế độ *editable*: sửa code là lệnh `wordcount` đổi theo, không phải cài lại.

## Đọc file này từ Python

TOML là định dạng cấu hình; thư viện chuẩn đọc được nó:

@@code read_config.py

Kết quả của `read_config.py`:

@@out read_config.py

## Cùng làm (We Do): thêm thư viện

Dự án cần `httpx` khi chạy và `ruff` khi phát triển:

```bash
uv add ____
uv add ____ ruff
```

1. Mỗi lệnh sửa phần nào của `pyproject.toml`?
2. File nào khác cũng thay đổi?

Gợi ý: người dùng cuối có cần `ruff` không?

Đáp án: `uv add httpx` sửa `dependencies`; `uv add --dev ruff` sửa nhóm `dev`. Cả hai cập nhật `uv.lock`.

## Tự làm (You Do)

1. Chép `project/` ra ngoài, thêm tùy chọn `--min-length` cho lệnh `wordcount`, và viết test.
2. Thêm lệnh thứ hai `wordcount-lines` đếm số dòng.
3. Đổi một script cũ của bạn thành dự án có `pyproject.toml`: `uv init --package ten-du-an`.
4. Dự án chỉ chạy trên máy chủ, không ai cài nó như thư viện. Phần nào của file không cần nữa?

Bài 4: `[build-system]` và `[project.scripts]`. `uv` vẫn quản lý thư viện cho dự án không đóng gói.

# Lỗi hay gặp

`broken.sh` làm hỏng file theo ba cách rồi chạy `uv sync`:

@@out broken.sh

1. **Quên dấu nháy.** TOML bắt buộc chuỗi có nháy. Thông báo chỉ đúng dòng và cột.
2. **Phiên bản Python không khớp.** Máy bạn không có bản mà dự án đòi.
3. **Thư viện hoặc phiên bản không tồn tại.** Kiểm tra lại trên https://pypi.org.
4. **Ghim chính xác trong `dependencies` của một thư viện** (`httpx==0.28.1`). Người dùng có thư viện khác cần `0.29` sẽ không cài được cả hai. Ghi khoảng.
5. **Đưa `pytest` vào `dependencies`.** Mọi người dùng phải tải nó.
6. **Đổi `name` rồi mong `import` cũng đổi.** Tên import là tên thư mục trong `src/`.

# Tóm tắt

- `[project]` mô tả dự án; `[dependency-groups]` cho công cụ phát triển.
- Khoảng phiên bản trong `pyproject.toml`, số chính xác trong file khóa.
- `[project.scripts]` biến một hàm thành lệnh.
- `[tool.*]` gom cấu hình về một file.
- Đặt code trong `src/`.

Bài tiếp theo: `046-ruff`, công cụ đọc cấu hình từ chính file này.
=====QUIZ
# Quiz: pyproject.toml

Trả lời mà không mở lại bài.

1. Bốn phần chính của file là gì, mỗi phần trả lời câu hỏi nào?
2. `dependencies = ["httpx>=0.27,<1"]` và `uv.lock` ghi `httpx 0.28.1`. Vì sao cần cả hai?
3. Đặt vào đâu: `fastapi`, `pytest`, `ruff`, `sqlalchemy`?
4. Viết phần cấu hình tạo lệnh `backup` chạy hàm `run` trong `tools/backup.py` của gói `tools`.
5. `requires-python = ">=3.13"` có tác dụng gì với người dùng Python 3.11?
6. Vì sao thư mục `src/` giúp test đáng tin hơn?
7. Bạn cài `beautifulsoup4` nhưng viết `import bs4`. Giải thích.
8. `name = my-app` báo `TOML parse error`. Sửa.

<details><summary>Đáp án gợi ý</summary>

1. `[project]`: là gì và cần gì; `[dependency-groups]`: người phát triển cần gì; `[build-system]`: đóng gói bằng gì; `[tool.*]`: cấu hình công cụ.
2. Khoảng cho biết chấp nhận gì; file khóa giúp mọi máy cài giống hệt nhau.
3. `fastapi`, `sqlalchemy` ở `dependencies`; `pytest`, `ruff` ở nhóm `dev`.
4. `[project.scripts]` với `backup = "tools.backup:run"`.
5. Bị từ chối ngay lúc cài, thay vì lỗi khó hiểu lúc chạy.
6. Test dùng bản đã cài, nên phát hiện được file bị quên khi đóng gói.
7. Tên phân phối và tên import là hai thứ khác nhau.
8. `name = "my-app"`.

</details>
