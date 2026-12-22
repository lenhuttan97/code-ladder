---
title: "async def hay def: đừng chặn vòng lặp sự kiện"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L2-mid/009-dependency-injection
  - tracks/python/core/L2-mid/049-asyncio-basics
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/async/
  - https://fastapi.tiangolo.com/tutorial/background-tasks/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn `async def` hay `def` cho từng endpoint, và giải thích lựa chọn.
2. Nhận ra endpoint chặn cả máy chủ bằng cách đo.
3. Gọi nhiều dịch vụ cùng lúc trong một request, có giới hạn thời gian.
4. Gọi một hàm chặn từ bên trong `async def` một cách an toàn.

# Giải thích

`python/core#049` cho thấy một hàm chặn làm đứng mọi coroutine. Trong máy chủ web, "mọi coroutine" là **mọi khách hàng**.

FastAPI xử lý hai loại endpoint khác nhau:

- **`async def`**: chạy thẳng trên vòng lặp sự kiện. Rất nhẹ, nhưng bên trong không được có gì chặn.
- **`def`**: chạy trong một **nhóm luồng** riêng. Chặn cũng không sao, vì chỉ luồng đó đứng. Nhóm có số luồng giới hạn (mặc định 40).

## Quy tắc chọn

| Bên trong endpoint | Viết |
|---|---|
| gọi thư viện có `await` (`httpx.AsyncClient`, `asyncpg`) | `async def` |
| gọi thư viện thường (`requests`, SQLAlchemy đồng bộ, đọc file lớn) | `def` |
| không chờ gì, tính rất nhanh | cách nào cũng được |
| tính toán nặng vài giây | không làm trong request; đưa vào hàng đợi |

**Không chắc thì viết `def`.** Sai theo hướng đó chỉ chậm hơn chút; sai theo hướng kia thì sập cả máy chủ.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): đo bốn endpoint

`app.py`, mỗi endpoint chờ 0,2 giây:

```python
# module: three ways to wait
import asyncio
import time

from fastapi import FastAPI

app = FastAPI()
WAIT = 0.2


@app.get("/async-good")
async def async_good() -> str:
    await asyncio.sleep(WAIT)
    return "ok"


@app.get("/async-bad")
async def async_bad() -> str:
    time.sleep(WAIT)
    return "ok"


@app.get("/plain-def")
def plain_def() -> str:
    time.sleep(WAIT)
    return "ok"


@app.get("/async-with-thread")
async def async_with_thread() -> str:
    return await asyncio.to_thread(plain_def)
```

`demo.py` gửi 5 request **cùng lúc** tới từng endpoint:

```python
import asyncio
import time

import httpx

from app import app


async def main():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client:
        for path in ("/async-good", "/async-bad", "/plain-def", "/async-with-thread"):
            start = time.perf_counter()
            await asyncio.gather(*(client.get(path) for _ in range(5)))
            print(f"{path:20} 5 requests, 0.2s each: about {time.perf_counter() - start:.1f}s")


asyncio.run(main())
```

```
/async-good          5 requests, 0.2s each: about 0.2s
/async-bad           5 requests, 0.2s each: about 1.0s
/plain-def           5 requests, 0.2s each: about 0.2s
/async-with-thread   5 requests, 0.2s each: about 0.2s
```

`/async-bad` xếp hàng: 5 × 0,2 = 1 giây. Với 100 khách là 20 giây. Code trông hiện đại nhất lại chậm nhất, vì `time.sleep` chiếm vòng lặp. Trong thực tế, `time.sleep` thường là `requests.get` hoặc một câu truy vấn đồng bộ.

`/async-with-thread` là lối thoát khi bạn buộc phải ở trong `async def`: `asyncio.to_thread` đẩy phần chặn sang luồng khác.

## Cùng làm (We Do): trang tổng quan

Trang cần thời tiết, tin tức và chứng khoán. Một dịch vụ hỏng thì phần đó là `null`, không làm hỏng cả trang:

```python
async def with_fallback(call, seconds):
    try:
        async with asyncio.____(seconds):
            return ____ call
    except (TimeoutError, ConnectionError):
        return ____


values = await asyncio.____(*(with_fallback(fetch(name), 0.1) for name in names))
```

Gợi ý: ba lời gọi độc lập. Tổng thời gian nên gần bằng cái nào?

Đáp án (`dashboard.py`): `timeout`, `await`, `None`, `gather`.

```python
# module: call several services at once
import asyncio
from collections.abc import Awaitable, Callable
from typing import Annotated

from fastapi import Depends, FastAPI

Fetch = Callable[[str], Awaitable[str]]
app = FastAPI()


async def fetch_from_network(name: str) -> str:
    raise NotImplementedError("replace with httpx.AsyncClient in a real app")


def get_fetch() -> Fetch:
    return fetch_from_network


async def with_fallback(call: Awaitable[str], seconds: float) -> str | None:
    try:
        async with asyncio.timeout(seconds):
            return await call
    except (TimeoutError, ConnectionError):
        return None


@app.get("/dashboard")
async def dashboard(fetch: Annotated[Fetch, Depends(get_fetch)]) -> dict[str, str | None]:
    names = ("weather", "news", "stocks")
    values = await asyncio.gather(*(with_fallback(fetch(name), 0.1) for name in names))
    return dict(zip(names, values, strict=True))
```

## Tự làm (You Do)

1. Viết test chứng minh ba lời gọi chạy cùng lúc, và test cho dịch vụ chậm hoặc hỏng.
2. Thay `fetch_from_network` bằng `httpx.AsyncClient`. Tạo client ở đâu để dùng lại kết nối: trong endpoint hay trong `lifespan`?
3. Gửi email xác nhận **sau khi** đã trả lời khách, bằng `BackgroundTasks`. Máy chủ tắt giữa chừng thì email đó ra sao?

Lời giải bài 1 (`test_dashboard.py`):

```python
import asyncio
import time

import pytest
from fastapi.testclient import TestClient

from dashboard import app, get_fetch


@pytest.fixture
def client():
    yield TestClient(app)
    app.dependency_overrides.clear()


def use(fetch):
    app.dependency_overrides[get_fetch] = lambda: fetch


def test_calls_run_together(client):
    async def fetch(name):
        await asyncio.sleep(0.05)
        return name.upper()

    use(fetch)
    start = time.perf_counter()
    assert client.get("/dashboard").json() == {"weather": "WEATHER", "news": "NEWS", "stocks": "STOCKS"}
    assert time.perf_counter() - start < 0.14


def test_a_broken_or_slow_service_becomes_null(client):
    async def fetch(name):
        if name == "news":
            raise ConnectionError
        await asyncio.sleep(5 if name == "stocks" else 0)
        return "ok"

    use(fetch)
    assert client.get("/dashboard").json() == {"weather": "ok", "news": None, "stocks": None}
```

Bài 2: trong `lifespan`; tạo mới mỗi request là mở kết nối lại từ đầu. Bài 3: mất, vì nó chỉ nằm trong bộ nhớ. Việc không được phép mất thì dùng hàng đợi (`queue/core`).

# Lỗi hay gặp

1. **`async def` với thư viện đồng bộ.** Lỗi hay gặp nhất và không có cảnh báo nào. Test một người dùng vẫn thấy bình thường.
2. **Đổi mọi endpoint sang `async def` "cho nhanh".** Không có `await` bên trong thì không nhanh hơn chút nào.
3. **Dependency cũng theo quy tắc này.** `async def get_db()` mà bên trong mở kết nối đồng bộ thì cũng chặn.
4. **Quên `await`.** Endpoint trả về lỗi 500, vì FastAPI không biến được coroutine thành JSON.
5. **Hết luồng.** 40 endpoint `def` đang chờ một dịch vụ treo thì người thứ 41 phải đợi. Luôn đặt thời gian chờ cho lời gọi ra ngoài.

# Tóm tắt

- `async def` khi có `await` thật; còn lại dùng `def`.
- Một dòng chặn trong `async def` làm đứng mọi khách.
- `asyncio.to_thread` cho phần chặn nằm trong code bất đồng bộ.
- Lời gọi độc lập thì `gather`, luôn có giới hạn thời gian.
- Đo bằng nhiều request cùng lúc.

Bài tiếp theo: `015-settings`, đọc cấu hình và bí mật từ môi trường.
