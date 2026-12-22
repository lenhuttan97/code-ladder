# Quiz: Cấu trúc project

Trả lời mà không mở lại bài.

1. Vì sao một file nằm cạnh gói vẫn `import` được trên máy bạn nhưng không có trên máy khách?
2. `src` layout ngăn lỗi ở câu 1 bằng cách nào?
3. Vẽ cây thư mục cho project `weather` có một gói, một entry point và test.
4. Điền chỗ trống để gõ `weather` là gọi hàm `run` trong `weather/app.py`: `[project.scripts]` / `____ = "____"`.
5. `--editable` khác cài thường ở điểm nào?
6. Hàm tính tổng doanh thu mở file CSV bên trong. Việc test khó hơn ở đâu? Sửa thế nào?
7. Đồng nghiệp gặp `ModuleNotFoundError` khi chạy test và thêm `sys.path.append("src")`. Vì sao không nên?
8. `python -m weather` cần file nào trong gói?

<details><summary>Đáp án gợi ý</summary>

1. Thư mục hiện tại đứng đầu danh sách tìm module. Bản cài chỉ chứa gói.
2. Gói không nằm ngay thư mục gốc, nên phải cài mới import được, và test chạy trên bản đã cài.
3. `pyproject.toml`, `src/weather/__init__.py`, `src/weather/app.py`, `tests/test_....py`.
4. `weather = "weather.app:run"`. Sai thường gặp: viết `src.weather.app`.
5. Trỏ về mã nguồn, sửa là có hiệu lực. Cài thường chép file, giống máy khách hơn.
6. Test phải tạo file thật. Tách phần đọc file ra entry point, hàm nhận danh sách hàng.
7. Test sẽ chạy trên mã nguồn thay vì bản cài, nên lỗi thiếu file trong gói không lộ ra.
8. `__main__.py`.

</details>
