---
title: "Cấu hình theo môi trường: cùng code, khác biến"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L2-mid/042-logging
  - tracks/python/core/L3-senior/051-project-layout
status: verified
scene3d: null
sources:
  - https://12factor.net/config
  - https://docs.python.org/3/library/os.html#os.environ
  - https://docs.docker.com/compose/how-tos/use-secrets/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt cấu hình với code bằng một câu hỏi kiểm tra.
2. Đọc biến môi trường, đổi kiểu và báo mọi lỗi ngay lúc khởi động.
3. Giữ bí mật khỏi log và khỏi Git.
4. Xếp thứ tự ưu tiên giữa giá trị mặc định, file `.env` và biến môi trường thật.

# Giải thích

Bài 051 đóng gói project để chạy ở nhiều nơi. Mỗi nơi có cơ sở dữ liệu, cổng và khóa riêng. Sửa code cho từng nơi thì mỗi nơi chạy một bản khác nhau.

## Cái gì là cấu hình?

**Cấu hình** là thứ khác nhau giữa máy của bạn, máy thử và máy thật: địa chỉ database, khóa API, cổng. Thuế suất hay danh sách tên cột thì giống nhau ở mọi nơi, nên là code.

Câu hỏi kiểm tra: nếu công khai mã nguồn ngay bây giờ, có lộ bí mật nào không?

## Biến môi trường

**Biến môi trường** là các cặp tên và giá trị mà hệ điều hành trao cho chương trình lúc khởi động. Python đọc qua `os.environ`. Hai điều hay quên:

- giá trị luôn là **chuỗi**;
- biến có thể không tồn tại.

`env_demo.sh` chạy cùng một dòng Python, không có và có biến `PORT`:

```bash
show='import os; print(repr(os.environ.get("PORT")))'
python3 -c "$show"
PORT=9000 python3 -c "$show"
```

```
None
'9000'
```

## Đọc một lần, kiểm tra hết, hỏng sớm

Nếu mỗi hàm tự gọi `os.environ["DATABASE_URL"]` khi cần, thiếu biến sẽ gây lỗi lúc khách đầu tiên bấm nút. Đọc tất cả lúc khởi động thì chương trình từ chối chạy ngay, và người triển khai thấy liền.

# Ví dụ

## Ví dụ mẫu (I Do): `Settings`

`settings.py`:

```python
"""Read the configuration once, check all of it, and fail before serving anyone."""
import os
from collections.abc import Mapping
from dataclasses import dataclass, field

TRUE, FALSE = {"1", "true", "yes"}, {"0", "false", "no", ""}


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Settings:
    environment: str
    database_url: str = field(repr=False)
    port: int = 8000
    debug: bool = False


def load(env: Mapping[str, str] = os.environ) -> Settings:
    problems = []

    environment = env.get("APP_ENV", "")
    if environment not in ("dev", "prod"):
        problems.append("APP_ENV must be dev or prod")

    database_url = env.get("DATABASE_URL", "")
    if not database_url:
        problems.append("DATABASE_URL is missing")

    port_text = env.get("PORT", "8000")
    port = int(port_text) if port_text.isdecimal() else 0
    if not 1 <= port <= 65535:
        problems.append(f"PORT must be 1-65535, got {port_text!r}")

    debug_text = env.get("DEBUG", "").lower()
    if debug_text not in TRUE | FALSE:
        problems.append(f"DEBUG must be true or false, got {debug_text!r}")
    debug = debug_text in TRUE
    if debug and environment == "prod":
        problems.append("DEBUG must be off in prod")

    if problems:
        raise ConfigError("; ".join(problems))
    return Settings(environment, database_url, port, debug)
```

Lý do của từng quyết định:

- `load(env)` nhận một từ điển, mặc định là `os.environ`. Test truyền từ điển riêng, không phải sửa môi trường thật.
- Lỗi được gom vào `problems`, nên người triển khai sửa một lần là xong, không phải chạy lại bốn lần.
- `field(repr=False)` giấu `database_url` khi in đối tượng, vì địa chỉ này thường chứa mật khẩu.
- `frozen=True`: cấu hình không đổi giữa chừng.
- `DATABASE_URL` không có giá trị mặc định. Mặc định trỏ về máy cá nhân có thể khiến máy thật âm thầm dùng nhầm database.

```python
from settings import ConfigError, load

good = {"APP_ENV": "dev", "DATABASE_URL": "postgresql://app:s3cret@localhost/shop", "DEBUG": "true"}
print(load(good))

try:
    load({"APP_ENV": "prod", "PORT": "80a", "DEBUG": "true"})
except ConfigError as error:
    print("ConfigError:", error)
```

```
Settings(environment='dev', port=8000, debug=True)
ConfigError: DATABASE_URL is missing; PORT must be 1-65535, got '80a'; DEBUG must be off in prod
```

Dòng đầu không có `database_url`. Dòng sau báo cả ba lỗi cùng lúc.

## Cùng làm (We Do): đọc file `.env`

Khi phát triển, gõ lại các biến mỗi lần rất phiền, nên người ta ghi chúng vào file `.env`, mỗi dòng `KEY=value`. Điền chỗ trống:

```python
for number, line in enumerate(text.splitlines(), 1):
    line = line.strip()
    if not line or line.startswith("____"):
        continue
    key, separator, value = line.____("=")
    if not ____:
        raise ConfigError(f"line {number}: expected KEY=value")
    values[key.strip()] = value.strip().strip("'\"")
```

Gợi ý: giá trị có thể chứa dấu `=`, như `URL=postgresql://x?a=b`. Cách tách nào chỉ cắt ở dấu đầu tiên?

Đáp án (`you_do.py`):

```python
def parse_env_file(text: str) -> dict[str, str]:
    """Exercise 1: KEY=value lines; blank lines and comments are ignored."""
    values = {}
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition("=")
        if not separator:
            raise ConfigError(f"line {number}: expected KEY=value")
        values[key.strip()] = value.strip().strip("'\"")
    return values
```

Trong project thật có thể dùng thư viện như `python-dotenv` hoặc `pydantic-settings`. Hiểu bản nhỏ này thì dùng chúng không còn bí ẩn.

## Tự làm (You Do)

1. `merged(env_file, env)`: gộp file `.env` với biến môi trường thật. Bên nào thắng?
2. `read_secret(env, name)`: nếu có `NAME_FILE` thì đọc bí mật từ file đó, không thì lấy `NAME`. Docker và nhiều nền tảng đưa bí mật vào dưới dạng file.
3. Thêm biến `LOG_LEVEL` vào `Settings`, chỉ nhận `DEBUG`, `INFO`, `WARNING`, `ERROR`.

Lời giải bài 1 và 2:

```python
def merged(env_file: Mapping[str, str], env: Mapping[str, str]) -> dict[str, str]:
    """Exercise 2: a real environment variable wins over the file."""
    return {**env_file, **env}


def read_secret(env: Mapping[str, str], name: str) -> str:
    """Exercise 3: NAME_FILE points to a file that holds the secret."""
    if path := env.get(f"{name}_FILE"):
        return Path(path).read_text(encoding="utf-8").strip()
    if value := env.get(name):
        return value
    raise ConfigError(f"{name} or {name}_FILE is missing")
```

Biến thật thắng: người vận hành phải ghi đè được mà không sửa file. `test_settings.py` kiểm tra các hàm này.

# Lỗi hay gặp

## 1. `bool("False")` là `True`

```python
env = {"DEBUG": "False"}
print("bool:", bool(env["DEBUG"]))
print("compared:", env["DEBUG"].lower() in {"1", "true", "yes"})
```

```
bool: True
compared: False
```

Vì sao: chuỗi khác rỗng luôn là `True`. Hậu quả hay gặp là đặt `DEBUG=False` mà chế độ debug vẫn bật trên máy thật.

Sửa: so với danh sách từ cho phép, và báo lỗi khi gặp từ lạ, như `load`.

## 2. In cấu hình ra log

```python
from dataclasses import dataclass


@dataclass
class Settings:
    environment: str
    database_url: str


print("starting with", Settings("prod", "postgresql://app:s3cret@db/shop"))
```

```
starting with Settings(environment='prod', database_url='postgresql://app:s3cret@db/shop')
```

Vì sao: `dataclass` in mọi trường. Mật khẩu giờ nằm trong hệ thống log, nơi nhiều người đọc được.

Sửa: `field(repr=False)` cho trường nhạy cảm. Không in cả `os.environ`.

## 3. Đưa `.env` lên Git

Xóa file ở commit sau không giúp được, vì lịch sử vẫn còn.

Sửa: thêm `.env` vào `.gitignore` ngay từ đầu, và commit `.env.example` chỉ có tên biến. Lỡ đẩy lên rồi thì **đổi bí mật đó trước**, dọn lịch sử sau.

## 4. Rải `if environment == "prod"` khắp code

Mỗi chỗ như vậy là một nhánh không được chạy thử trên máy phát triển.

Sửa: đặt biến cho từng hành vi, như `DEBUG` hay `EMAIL_BACKEND`, và để môi trường chọn giá trị.

# Tóm tắt

- Thứ gì khác nhau giữa các nơi chạy thì là cấu hình.
- Biến môi trường luôn là chuỗi; phải đổi kiểu và kiểm tra.
- Đọc một lần lúc khởi động, báo mọi lỗi, từ chối chạy khi sai.
- Bí mật không vào Git, không vào log.
- Thứ tự ưu tiên: biến thật, rồi `.env`, rồi mặc định.

Bài tiếp theo: `054-threading`, làm nhiều việc chờ đợi cùng lúc.
