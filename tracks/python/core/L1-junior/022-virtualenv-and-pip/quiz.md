# Quiz: venv và pip

1. Hai dự án cần hai phiên bản khác nhau của cùng thư viện. Môi trường ảo giải
   quyết thế nào?
2. Viết lại từ trí nhớ ba lệnh: tạo môi trường ảo, kích hoạt (trên hệ điều hành
   của bạn), thoát.
3. Kích hoạt môi trường ảo thực ra thay đổi điều gì? Mở terminal mới thì sao?
4. Vì sao nên gõ `python -m pip install` thay vì `pip install`?
5. `requirements.txt` và `.venv/`: cái nào đưa lên Git, cái nào không, vì sao?
6. Bạn chỉ cài `httpx` nhưng `pip freeze` ra nhiều dòng. Các dòng kia ở đâu ra?
7. **Đoán output** khi chạy bằng Python thường, rồi khi chạy bằng
   `.venv/bin/python`:
   ```python
   import sys

   print(sys.prefix == sys.base_prefix)
   ```
8. **Tìm lỗi.** Một bạn đã `pip install rich` thành công, nhưng `python3 app.py`
   báo `ModuleNotFoundError: No module named 'rich'`. Nêu hai bước để tìm nguyên
   nhân.
9. Đồng nghiệp chép cả thư mục dự án kèm `.venv` từ Windows sang Linux và không
   chạy được. Bạn khuyên làm gì?
10. `error: externally-managed-environment` có nghĩa gì? Cách xử lý đúng?

<details>
<summary>Đáp án gợi ý</summary>

1. Mỗi dự án có thư mục `.venv` riêng, package cài vào đó không ảnh hưởng dự án
   khác.
2. `python3 -m venv .venv` (Windows: `py -m venv .venv`);
   `source .venv/bin/activate` (Windows: `.venv\Scripts\Activate.ps1`);
   `deactivate`.
3. Trong terminal đó, `python` và `pip` trỏ vào `.venv`. Terminal mới chưa có,
   phải kích hoạt lại. Đáp án sai thường gặp: kích hoạt một lần dùng mãi.
4. Để package chắc chắn được cài cho đúng Python sẽ chạy chương trình.
5. Đưa `requirements.txt` vì nó đủ để dựng lại. Không đưa `.venv/` vì lớn, gắn
   với máy và tạo lại được.
6. Là các package mà `httpx` cần để chạy, `pip` cài kèm.
7. `True`, rồi `False`.
8. In `sys.executable` trong `app.py`; so với `python -m pip --version` xem pip
   đang cài vào Python nào. Nếu khác nhau thì kích hoạt môi trường ảo rồi chạy
   bằng `python app.py`.
9. Xóa `.venv`, tạo mới trên Linux, cài lại từ `requirements.txt`.
10. Python đó do hệ điều hành quản lý nên `pip` không được cài vào. Tạo và dùng
    môi trường ảo, không dùng `--break-system-packages`.

</details>
