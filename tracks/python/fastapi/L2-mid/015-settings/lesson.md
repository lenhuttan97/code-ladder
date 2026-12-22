---
title: "Cấu hình có kiểu với pydantic-settings"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L2-mid/008-pydantic-validation
  - tracks/python/core/L3-senior/053-app-config
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/advanced/settings/
  - https://docs.pydantic.dev/latest/concepts/pydantic_settings/
  - https://12factor.net/config
video:
  youtube: null
  tiktok: null
---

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

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`settings.py`:

```python
# module: typed configuration
from functools import lru_cache
from typing import Annotated, Literal, Self

from pydantic import Field, HttpUrl, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SHOP_", env_file=".env", extra="ignore")

    environment: Literal["development", "production"] = "development"
    database_url: str = "sqlite:///shop.db"
    payment_url: HttpUrl
    payment_key: SecretStr
    page_size: Annotated[int, Field(ge=1, le=100)] = 20
    allowed_origins: list[str] = []

    @model_validator(mode="after")
    def production_needs_a_real_database(self) -> Self:
        if self.environment == "production" and self.database_url.startswith("sqlite"):
            raise ValueError("production không được dùng SQLite")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
```

- `env_prefix="SHOP_"`: trường `page_size` đọc từ `SHOP_PAGE_SIZE`, không đụng biến của chương trình khác.
- `SecretStr` hiện thành `**********` khi in. Lấy giá trị thật phải gọi `get_secret_value()`, dễ tìm khi review.
- `model_validator` chặn một cấu hình nguy hiểm: chạy thật mà quên đặt cơ sở dữ liệu.
- `lru_cache`: đọc một lần, dùng chung.

`demo.py`:

```python
import os
import tempfile
from pathlib import Path

from pydantic import ValidationError

from settings import Settings

with tempfile.TemporaryDirectory() as folder:
    env_file = Path(folder) / ".env"
    env_file.write_text("SHOP_PAYMENT_URL=https://pay.example.com\nSHOP_PAYMENT_KEY=k3y\nSHOP_PAGE_SIZE=50\n")
    os.environ["SHOP_PAGE_SIZE"] = "10"
    os.environ["SHOP_ALLOWED_ORIGINS"] = '["https://shop.example.com"]'
    settings = Settings(_env_file=env_file)

print("environment beats .env:", settings.page_size, "| list:", settings.allowed_origins)
print("printed:", settings.payment_key, "| used:", settings.payment_key.get_secret_value() == "k3y")

os.environ |= {"SHOP_PAGE_SIZE": "many", "SHOP_ENVIRONMENT": "prod"}
try:
    Settings(_env_file=None)
except ValidationError as error:
    for problem in error.errors(include_input=False):
        print(".".join(map(str, problem["loc"])), "|", problem["msg"])
```

```
environment beats .env: 10 | list: ['https://shop.example.com']
printed: ********** | used: True
environment | Input should be 'development' or 'production'
payment_url | Field required
payment_key | Field required
page_size | Input should be a valid integer, unable to parse string as an integer
```

Mọi lỗi được báo cùng lúc, có tên trường. So với một `KeyError` vào nửa đêm thì dễ chịu hơn nhiều.

### File mẫu

`.env` chứa giá trị thật nên không vào Git. Để đồng nghiệp biết cần những gì, đưa vào Git một file mẫu, thường tên `.env.example` (trong `code/` nó tên `env.example`):

```text
# Copy to .env and fill in. Never commit .env.
SHOP_PAYMENT_URL=https://pay.example.com
SHOP_PAYMENT_KEY=
```

### Dùng trong endpoint

```python
# module: settings as a dependency
from typing import Annotated

from fastapi import Depends, FastAPI

from settings import Settings, get_settings

app = FastAPI()


@app.get("/config")
def public_config(settings: Annotated[Settings, Depends(get_settings)]) -> dict[str, object]:
    return {"page_size": settings.page_size, "environment": settings.environment}
```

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

```python
import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app import app
from settings import Settings, get_settings

REQUIRED = {"payment_url": "https://pay.example.com", "payment_key": "test"}


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    for name in ("ENVIRONMENT", "DATABASE_URL", "PAYMENT_URL", "PAYMENT_KEY", "PAGE_SIZE", "ALLOWED_ORIGINS"):
        monkeypatch.delenv(f"SHOP_{name}", raising=False)
    get_settings.cache_clear()


def test_reads_the_environment(monkeypatch):
    monkeypatch.setenv("SHOP_PAYMENT_URL", "https://pay.example.com")
    monkeypatch.setenv("SHOP_PAYMENT_KEY", "k")
    assert get_settings().page_size == 20
    assert get_settings() is get_settings()


def test_missing_values_fail_at_start():
    with pytest.raises(ValidationError) as caught:
        Settings()
    assert {problem["loc"][0] for problem in caught.value.errors()} == {"payment_url", "payment_key"}


def test_production_rules():
    with pytest.raises(ValidationError, match="production không được dùng SQLite"):
        Settings(**REQUIRED, environment="production")
    Settings(**REQUIRED, environment="production", database_url="postgresql://db/shop")


def test_secret_never_appears_in_text():
    settings = Settings(**REQUIRED | {"payment_key": "s3cret"})
    assert "s3cret" not in f"{settings!r} {settings.model_dump_json()}"


def test_endpoint_with_overridden_settings():
    app.dependency_overrides[get_settings] = lambda: Settings(**REQUIRED, page_size=5)
    try:
        assert TestClient(app).get("/config").json() == {"page_size": 5, "environment": "development"}
    finally:
        app.dependency_overrides.clear()
```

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
