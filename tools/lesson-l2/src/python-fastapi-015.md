title: Cấu hình có kiểu với pydantic-settings
+ https://docs.pydantic.dev/latest/concepts/pydantic_settings/
+ https://12factor.net/config

# Mục tiêu

Sau bài này, người học làm được:

1. Gom mọi cấu hình vào một lớp có kiểu, đọc từ biến môi trường và `.env`.
2. Làm chương trình dừng ngay lúc khởi động khi cấu hình thiếu hoặc sai.
3. Giữ khóa bí mật không lọt vào log.
4. Thay cấu hình trong test mà không đụng máy của mình.

# Giải thích

Địa chỉ cơ sở dữ liệu trên máy bạn khác với trên máy chủ. Viết thẳng vào code thì mỗi lần triển khai phải sửa code, và khóa bí mật nằm trong Git mãi mãi. Cách làm chung: **code giống nhau ở mọi nơi, cấu hình đến từ môi trường**.

`os.environ` chỉ cho **chuỗi**. `os.environ["PAGE_SIZE"] * 2` ra `"2020"`. Gõ sai tên biến thì chỉ biết khi chạy tới dòng đó, có thể là lúc khách thanh toán.

**pydantic-settings** dùng đúng model của bài 008, nhưng lấy dữ liệu từ môi trường. Thứ tự ưu tiên, cao tới thấp:

1. Tham số truyền thẳng: `Settings(page_size=5)`, dùng trong test.
2. Biến môi trường.
3. File `.env`.
4. Giá trị mặc định.

## Mặc định hay bắt buộc?

- Có giá trị an toàn cho mọi nơi (`page_size = 20`): đặt mặc định.
- Khóa bí mật, địa chỉ dịch vụ thật: **không** đặt mặc định. Thiếu thì chương trình phải từ chối khởi động.

# Ví dụ

## Ví dụ mẫu (I Do)

`settings.py`:

@@code settings.py

- `env_prefix="SHOP_"`: trường `page_size` đọc từ `SHOP_PAGE_SIZE`, không đụng biến của chương trình khác.
- `SecretStr` hiện thành `**********` khi in. Lấy giá trị thật phải gọi `get_secret_value()`, dễ tìm khi review.
- `model_validator` chặn một cấu hình nguy hiểm: chạy thật mà quên đặt cơ sở dữ liệu.
- `lru_cache`: đọc một lần, dùng chung.

`demo.py`:

@@code demo.py

@@out demo.py

Mọi lỗi được báo cùng lúc, có tên trường. So với một `KeyError` vào nửa đêm thì dễ chịu hơn nhiều.

### File mẫu

`.env` chứa giá trị thật nên không vào Git. Để đồng nghiệp biết cần những gì, đưa vào Git một file mẫu, thường tên `.env.example` (trong `code/` nó tên `env.example`):

@@code env.example

### Dùng trong endpoint

@@code app.py

Endpoint xin `Settings` như mọi dependency khác (`app.py`). Chỉ trả ra những trường được chọn, không bao giờ trả cả object.

## Cùng làm (We Do): thêm gửi email

```python
class Settings(BaseSettings):
    ...
    smtp_host: str = ____
    smtp_port: Annotated[int, Field(ge=1, le=65535)] = ____
    smtp_password: ____
```

1. Biến môi trường của `smtp_host` tên gì?
2. `smtp_password` có nên có giá trị mặc định không?

Gợi ý: khi phát triển, email nên được gửi tới đâu?

Đáp án: `"localhost"`, `1025` (cổng thường dùng của máy chủ email giả), `SecretStr`. Biến `SHOP_SMTP_HOST`. Không đặt mặc định cho mật khẩu; nếu lúc phát triển không cần thì khai báo `SecretStr | None = None` và bắt buộc nó khi `environment` là `production`.

## Tự làm (You Do)

1. Viết test cho: thiếu biến bắt buộc, quy tắc production, khóa không lộ khi in.
2. Đọc bí mật từ file, như Docker secrets: tùy chọn `secrets_dir`.
3. Tìm mọi chỗ dùng `os.environ` trong một dự án của bạn và gom về một lớp.

Lời giải bài 1 (`test_settings.py`):

@@code test_settings.py

Fixture `autouse` dọn biến môi trường và chuyển sang thư mục trống, để `.env` thật của bạn không ảnh hưởng tới test.

# Lỗi hay gặp

1. **Đưa `.env` vào Git.** Thêm vào `.gitignore` trước khi tạo nó. Đã lỡ đẩy lên thì phải **thu hồi khóa**; xóa file ở commit sau không có tác dụng gì.
2. **`settings = Settings()` ở ngoài cùng của module.** Chỉ `import` thôi cũng cần đủ biến, nên test và công cụ khác hỏng theo. Dùng hàm `get_settings`.
3. **`SHOP_ALLOWED_ORIGINS=https://a.com,https://b.com`.** Trường kiểu `list` cần JSON: `["https://a.com","https://b.com"]`.
4. **`SHOP_DEBUG=False` đọc bằng `os.environ`.** Chuỗi `"False"` là đúng (truthy). Với trường `bool`, Pydantic hiểu đúng.
5. **Đặt mặc định cho khóa bí mật: `payment_key = "changeme"`.** Quên cấu hình thì máy chủ thật chạy với khóa mà ai cũng biết.

# Tóm tắt

- Một lớp `Settings` có kiểu, đọc từ môi trường, có tiền tố riêng.
- Thiếu hoặc sai thì dừng ngay lúc khởi động.
- `SecretStr` cho bí mật; `.env` ngoài Git, file mẫu trong Git.
- Endpoint nhận cấu hình qua `Depends`, test thì override.

Bài tiếp theo: `016-testing-testclient`, viết bộ test cho cả API.
=====QUIZ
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
