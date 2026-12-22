---
title: "Logging: để chương trình kể lại nó đã làm gì"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/017-modules-and-stdlib
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/howto/logging.html
  - https://docs.python.org/3/library/logging.handlers.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html  # dữ liệu không được ghi vào log
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng mức log cho một sự kiện.
2. Cấu hình log ở **một chỗ** và lấy logger theo tên module ở mọi chỗ khác.
3. Ghi lỗi kèm traceback bằng `logger.exception`.
4. Gửi log tới nhiều nơi với mức khác nhau, và giữ dữ liệu nhạy cảm ở ngoài log.

# Giải thích

`print` giúp gỡ lỗi khi bạn ngồi trước máy. Khi chương trình chạy trên server lúc 3 giờ sáng, bạn cần biết **lúc nào**, **ở đâu**, **nghiêm trọng ra sao**, và cần tắt bớt chi tiết mà không sửa code.
Module `logging` làm việc đó.

## Năm mức

| Mức | Dùng khi |
|---|---|
| `DEBUG` | chi tiết để dò lỗi, thường tắt khi chạy thật |
| `INFO` | việc bình thường đã xảy ra: đơn đã đặt, đã nhập 200 dòng |
| `WARNING` | bất thường nhưng vẫn chạy tiếp: bỏ qua một dòng hỏng, sắp hết đĩa |
| `ERROR` | một việc thất bại |
| `CRITICAL` | cả chương trình không chạy tiếp được |

Đặt mức `INFO` thì mọi thứ thấp hơn (`DEBUG`) bị bỏ qua.

## Ba nhân vật

```text
logger.info(...) ──> Logger ──> Handler ──> màn hình, file, ...
                     (tên, mức)  (mức, Formatter)
```

- **Logger**: nơi code gọi. Tên dạng `shop.orders` tạo thành cây; bản ghi được chuyển dần lên logger gốc.
- **Handler**: gửi bản ghi đi đâu.
- **Formatter**: bản ghi trông thế nào.

Quy tắc quan trọng nhất: **module chỉ lấy logger và ghi; chỉ chương trình chính mới cấu hình.** Một thư viện tự gọi `basicConfig` sẽ áp đặt lựa chọn của nó lên mọi người dùng.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cấu hình đơn giản

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
logger = logging.getLogger("shop.orders")


def place_order(order_id, quantity):
    logger.debug("checking order %s", order_id)
    if quantity > 100:
        logger.warning("large order id=%s quantity=%d", order_id, quantity)
    logger.info("order placed id=%s", order_id)


place_order("A1", 3)
place_order("A2", 500)
```

Kết quả của `demo.py`:

```
INFO shop.orders: order placed id=A1
WARNING shop.orders: large order id=A2 quantity=500
INFO shop.orders: order placed id=A2
```

- Không thấy dòng `checking order` vì nó ở mức `DEBUG`. Đổi một chữ trong `basicConfig` là hiện ra.
- Trong module thật, viết `logging.getLogger(__name__)` để tên logger trùng tên module.
- Giá trị truyền **riêng** (`"id=%s", order_id`), không ghép bằng f-string. `logging` chỉ dựng chuỗi khi bản ghi thật sự được ghi.
- Ví dụ này gửi log ra `stdout` cho dễ xem. Mặc định là `stderr`.

### Ghi lỗi kèm traceback

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logger = logging.getLogger(__name__)


def parse_price(text):
    try:
        return int(text)
    except ValueError:
        logger.exception("bad price text=%r, using 0", text)
        return 0


print("result:", parse_price("12k"))
```

Kết quả của `exception_log.py`:

```
ERROR bad price text='12k', using 0
Traceback (most recent call last):
  File "exception_log.py", line 10, in parse_price
    return int(text)
ValueError: invalid literal for int() with base 10: '12k'
result: 0
```

`logger.exception` chỉ dùng trong `except`; nó ghi ở mức `ERROR` và thêm traceback. Thông điệp nói cả **hậu quả** (`using 0`), điều mà traceback không cho biết.

### Hai nơi nhận, hai mức

`app_logging.py` cho mọi thứ vào file, nhưng chỉ đưa cảnh báo trở lên ra màn hình:

```python
# module used by handlers.py and the tests
import logging
import logging.handlers
import sys


def configure(log_file, console_level=logging.WARNING):
    """Everything goes to the file; only important records reach the console."""
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(console_level)
    console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))

    file = logging.handlers.RotatingFileHandler(log_file, maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    file.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))

    root = logging.getLogger()
    root.setLevel(logging.DEBUG)
    for handler in (console, file):
        root.addHandler(handler)
    return console, file
```

Dùng trong `handlers.py`:

```python
import logging
import os
import tempfile

from app_logging import configure

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "app.log")
    configure(path)
    logger = logging.getLogger("shop")
    logger.debug("cart loaded")
    logger.error("payment failed")
    logging.shutdown()
    with open(path, encoding="utf-8") as file:
        lines = file.read().splitlines()
    print("in file:", [line.split(" ", 2)[2] for line in lines])
```

```
ERROR: payment failed
in file: ['DEBUG shop cart loaded', 'ERROR shop payment failed']
```

`RotatingFileHandler` tự đổi file khi đầy và chỉ giữ 3 file cũ, nên log không ăn hết đĩa.

## Cùng làm (We Do): nhập dữ liệu

Thay các `print` bằng mức phù hợp:

```python
except ValueError:
    logger.____("skipped row=%d value=%r", ____, ____)
    continue
...
logger.____("import finished imported=%d skipped=%d", imported, len(rows) - imported)
```

Gợi ý: một dòng hỏng có làm việc nhập thất bại không? Người trực có cần thấy dòng tổng kết không?

Đáp án (`we_do.py`):

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logger = logging.getLogger(__name__)


def import_rows(rows):
    imported = 0
    for number, row in enumerate(rows, start=1):
        try:
            int(row)
        except ValueError:
            logger.warning("skipped row=%d value=%r", number, row)
            continue
        imported += 1
    logger.info("import finished imported=%d skipped=%d", imported, len(rows) - imported)
    return imported


import_rows(["10", "x", "30"])
```

```
WARNING skipped row=2 value='x'
INFO import finished imported=2 skipped=1
```

Viết dạng `khóa=giá_trị` giúp tìm và lọc log bằng máy dễ hơn câu văn.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_logging.py`.

1. `RedactFilter`: thay giá trị sau `password=` và `token=` bằng `***`.
2. `JsonFormatter`: mỗi bản ghi thành một dòng JSON.
3. `charge(gateway, order_id, logger)`: ghi đúng **một** bản ghi cho mỗi kết quả, kèm traceback khi lỗi.

```python
"""Solutions for the exercises."""
import json
import logging
import re


class RedactFilter(logging.Filter):
    """Hide values that follow password= or token=."""

    _SECRET = re.compile(r"\b(password|token)=\S+", re.IGNORECASE)

    def filter(self, record):
        record.msg = self._SECRET.sub(r"\1=***", record.getMessage())
        record.args = ()
        return True


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"level": record.levelname, "logger": record.name, "message": record.getMessage()}
        if record.exc_info:
            data["error"] = record.exc_info[0].__name__
        return json.dumps(data, ensure_ascii=False)


def charge(gateway, order_id, logger):
    """Log a failure once, where it is handled."""
    try:
        gateway(order_id)
    except ConnectionError:
        logger.exception("charge failed order_id=%s", order_id)
        return False
    logger.info("charged order_id=%s", order_id)
    return True
```

`assertLogs` của `unittest` bắt log để test được. Bộ lọc ở bài 1 chỉ là lưới an toàn cuối; cách đúng là đừng đưa mật khẩu vào lời gọi log ngay từ đầu.

## Không ghi gì vào log?

Mật khẩu, token, khóa API, số thẻ, và dữ liệu cá nhân không cần thiết. File log thường được chép đi nhiều nơi và nhiều người đọc được. Ghi `user_id`, đừng ghi email.

# Lỗi hay gặp

```python
import logging
import sys

logger = logging.getLogger("fresh")
print("level before configuration:", logging.getLevelName(logger.getEffectiveLevel()))
logger.info("this line is lost")

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logging.basicConfig(level=logging.DEBUG, format="SECOND %(message)s")
logger.debug("still hidden: the second basicConfig did nothing")
logger.info("visible")

extra = logging.StreamHandler(sys.stdout)
logger.addHandler(extra)
logger.info("printed twice")


class Expensive:
    def __str__(self):
        print("  (building text)")
        return "report"


logger.removeHandler(extra)
logger.debug("lazy %s", Expensive())
logger.debug(f"eager {Expensive()}")
```

Kết quả của `misconceptions.py`:

```
level before configuration: WARNING
INFO visible
printed twice
INFO printed twice
  (building text)
```

1. **Chưa cấu hình mà đã ghi.** Mức mặc định là `WARNING`, nên `info` biến mất không dấu vết.
2. **Gọi `basicConfig` hai lần.** Lần sau không có tác dụng. Hay gặp khi một thư viện đã gọi trước bạn.
3. **Mỗi dòng in hai lần.** Handler gắn vào cả logger con lẫn logger gốc. Chỉ gắn handler vào gốc.
4. **Dùng f-string.** `building text` được in ở dòng cuối dù bản ghi `DEBUG` bị bỏ qua: chuỗi đã được dựng trước khi gọi. Dòng dùng `%s` thì không.
5. **Ghi rồi ném tiếp ở mọi tầng.** Một lỗi hiện năm lần với năm traceback. Ghi ở nơi **xử lý** lỗi, các tầng khác chỉ `raise`.

# Tóm tắt

- Mức cho biết độ nghiêm trọng; cấu hình quyết định hiện từ mức nào.
- Module: `logger = logging.getLogger(__name__)`. Chương trình chính: cấu hình một lần.
- `logger.exception` trong `except` để có traceback.
- Truyền giá trị bằng `%s`, không dùng f-string.
- Không ghi bí mật và dữ liệu cá nhân.

Bài tiếp theo: `043-sqlite3-from-python`, lưu dữ liệu vào cơ sở dữ liệu từ Python.
