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
