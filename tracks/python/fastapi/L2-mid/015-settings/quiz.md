# Quiz: Cấu hình

Trả lời mà không mở lại bài.

1. Xếp thứ tự ưu tiên: file `.env`, giá trị mặc định, biến môi trường, tham số truyền thẳng.
2. Vì sao khóa bí mật không nên có giá trị mặc định?
3. `print(settings)` có trường `SecretStr`. In ra gì? Lấy giá trị thật bằng cách nào?
4. `os.environ["PAGE_SIZE"] + 1` lỗi gì? pydantic-settings giải quyết ra sao?
5. Bạn vừa đẩy `.env` lên GitHub rồi xóa ở commit sau. Đã an toàn chưa?
6. Vì sao bọc `Settings()` trong hàm có `lru_cache`?
7. Test chạy tốt trên máy bạn nhưng hỏng trên CI, vì test đọc `.env` của bạn. Sửa thế nào?
8. Viết biến môi trường cho trường `tags: list[str]` với hai giá trị, tiền tố `APP_`.

<details><summary>Đáp án gợi ý</summary>

1. Tham số, biến môi trường, `.env`, mặc định.
2. Quên cấu hình thì hệ thống vẫn chạy, với khóa công khai trong mã nguồn.
3. `**********`; `get_secret_value()`.
4. `TypeError`: chuỗi cộng số. Trường khai báo `int` được đổi kiểu và kiểm tra.
5. Chưa: nó còn trong lịch sử. Thu hồi khóa và tạo khóa mới.
6. Chỉ đọc khi cần, đọc một lần, và thay được trong test.
7. Chuyển sang thư mục tạm hoặc truyền `_env_file=None`, và xóa biến môi trường bằng `monkeypatch`.
8. `APP_TAGS='["a","b"]'`.

</details>
