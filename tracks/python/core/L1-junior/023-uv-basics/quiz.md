# Quiz: uv

1. `uv add httpx` thay cho những bước nào của bài 022?
2. Phân biệt `pyproject.toml` và `uv.lock` bằng một câu cho mỗi file.
3. Trong năm mục `pyproject.toml`, `uv.lock`, `.python-version`, `.venv/`,
   `main.py`, mục nào không đưa lên Git?
4. Vì sao `uv run main.py` không cần kích hoạt môi trường ảo?
5. **Tìm lỗi.** Đã `uv add rich` nhưng `python3 main.py` báo
   `No module named 'rich'`. Vì sao?
6. **Tìm lỗi.** Một bạn chạy `uv pip install rich` hay `pip install rich` vào
   `.venv` của dự án; máy đồng nghiệp chạy `uv sync` xong lại thiếu `rich`. Vì
   sao?
7. Dòng `httpx>=0.29.0` cho phép cài bản 0.30.0 không? Điều gì giữ cho cả nhóm
   dùng cùng một bản?
8. Bạn lỡ xóa `.venv`. Mất gì? Lấy lại thế nào?
9. `error: No pyproject.toml found...` nói lên điều gì về thư mục bạn đang đứng?
10. `--no-package` trong `uv init` dùng khi nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Tạo và kích hoạt môi trường ảo, `pip install`, ghi lại danh sách phiên bản.
2. `pyproject.toml`: dự án cần gì, do người viết quyết định. `uv.lock`: chính xác
   đang dùng bản nào, do uv ghi.
3. Chỉ `.venv/`.
4. uv tự tìm (hoặc tạo) `.venv` của dự án, cho khớp với `uv.lock`, rồi chạy bằng
   Python trong đó.
5. `python3` là Python của máy, không thấy package trong `.venv`. Dùng `uv run`.
6. Cách cài đó không ghi vào `pyproject.toml` và `uv.lock`, nên `uv sync` không
   biết. Dùng `uv add rich`.
7. Có, `>=` cho phép bản mới hơn. `uv.lock` giữ đúng một bản cho mọi người.
8. Không mất gì của bạn. `uv run` hoặc `uv sync` tạo lại. Đáp án sai thường gặp:
   phải `uv add` lại từng package.
9. Bạn đang ở ngoài dự án, hoặc chưa tạo dự án.
10. Khi viết chương trình chạy trực tiếp, không định đóng gói để người khác cài.

</details>
