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
