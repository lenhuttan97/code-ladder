---
title: "Mini-project: gọi 20 tác vụ song song, có giới hạn và thử lại"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/049-asyncio-basics
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/asyncio-task.html
  - https://docs.python.org/3/library/asyncio-sync.html#semaphore
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy nhiều tác vụ chờ I/O cùng lúc và đo thời gian so với chạy lần lượt.
2. Giới hạn số tác vụ đồng thời bằng `Semaphore`.
3. Ghép giới hạn thời gian và thử lại, mà không để một lỗi làm mất mọi kết quả.
4. Test code bất đồng bộ bằng một API giả, không cần mạng.

# Giải thích

Bài 049 có `gather`, `timeout` và `retry` riêng lẻ. Dự án này ghép chúng thành một công cụ dùng được.

Yêu cầu:

1. Lấy dữ liệu từ 20 trang; mỗi lời gọi chủ yếu là chờ.
2. Không quá `limit` lời gọi cùng lúc.
3. Trang nào quá chậm hoặc lỗi mạng thì thử lại vài lần, chờ lâu dần.
4. Trang hỏng hẳn thì ghi nhận lỗi; các trang khác vẫn có kết quả.

## Vì sao phải giới hạn?

`gather` với 10 000 lời gọi sẽ mở 10 000 kết nối gần như cùng lúc. Máy bạn hết cổng hoặc bộ nhớ, còn máy chủ bên kia sẽ chặn bạn. **Semaphore** giống bãi xe có `limit` chỗ: vào thì lấy một vé, hết vé thì đợi, ra thì
trả vé.

## Lỗi nào nên thử lại?

Chỉ thử lại lỗi **tạm thời**: mất kết nối, quá thời gian. Lỗi lập trình (`AttributeError`, `TypeError`) thử lại bao nhiêu lần cũng vậy, nên phải để nó nổi lên ngay. Với API thật còn một điều nữa: chỉ thử lại thao tác gọi hai lần không
gây hại. Gửi lại lệnh "trừ tiền" có thể trừ hai lần.

# Ví dụ

## Ví dụ mẫu (I Do)

### API giả

`fake_api.py` thay cho mạng thật. Nó chờ, cố tình lỗi ở vài trang, và **đếm** số lời gọi đang chạy:

```python
# module used by demo.py and the tests
"""A pretend network: every call waits, some calls fail, and it counts the traffic."""
import asyncio


class FakeApi:
    def __init__(self, seconds=0.1, broken=(), flaky=()):
        self._seconds = seconds
        self._broken = set(broken)
        self._fails_once = set(flaky)
        self.active = self.busiest = self.calls = 0

    async def get(self, name):
        self.calls += 1
        self.active += 1
        self.busiest = max(self.busiest, self.active)
        try:
            await asyncio.sleep(self._seconds)
            if name in self._broken:
                raise ConnectionError(name)
            if name in self._fails_once:
                self._fails_once.remove(name)
                raise ConnectionError(name)
            return len(name)
        finally:
            self.active -= 1
```

Nhờ con số `busiest`, test chứng minh được giới hạn có tác dụng, thay vì chỉ tin là có.

### Công cụ chính

`fetcher.py`:

```python
# module used by demo.py and the tests
"""Run many slow calls at once, with a limit, a timeout and retries."""
import asyncio
from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    name: str
    value: object = None
    error: str | None = None
    attempts: int = 1


class Fetcher:
    def __init__(self, call, limit=5, timeout=1.0, retries=2, delay=0.01):
        self._call = call
        self._slots = asyncio.Semaphore(limit)
        self._timeout = timeout
        self._retries = retries
        self._delay = delay

    async def fetch_all(self, names):
        return await asyncio.gather(*(self._fetch(name) for name in names))

    async def _fetch(self, name):
        attempts = self._retries + 1
        for attempt in range(1, attempts + 1):
            try:
                async with self._slots, asyncio.timeout(self._timeout):
                    return Result(name, await self._call(name), attempts=attempt)
            except (ConnectionError, TimeoutError) as error:
                failure = Result(name, error=type(error).__name__, attempts=attempt)
            if attempt < attempts:
                await asyncio.sleep(self._delay * 2 ** (attempt - 1))
        return failure
```

Lý do của từng quyết định:

- Hàm gọi mạng (`call`) được **đưa vào** qua constructor. Chương trình thật đưa hàm dùng `httpx`, test đưa API giả.
- `Result` chứa giá trị **hoặc** lỗi, nên một trang hỏng không ném lỗi ra khỏi `gather`.
- `async with self._slots, asyncio.timeout(...)`: chờ vé trước, bấm giờ sau. Đảo thứ tự thì thời gian xếp hàng cũng bị tính, và tác vụ cuối hàng hết giờ dù API không chậm.
- Lúc chờ để thử lại, vé đã được trả, nên tác vụ khác dùng được chỗ đó.
- Chờ tăng gấp đôi (`delay`, `2·delay`, `4·delay`) cho máy chủ thời gian hồi phục.

### Đo

```python
import asyncio
import time

from fake_api import FakeApi
from fetcher import Fetcher

NAMES = [f"page-{number}" for number in range(20)]


async def timed(label, awaitable):
    start = time.perf_counter()
    result = await awaitable
    print(f"{label}: about {time.perf_counter() - start:.1f}s")
    return result


async def one_by_one(api):
    return [await api.get(name) for name in NAMES]


async def main():
    await timed("one by one      ", one_by_one(FakeApi()))
    await timed("limit 20        ", Fetcher(FakeApi().get, limit=20).fetch_all(NAMES))

    api = FakeApi(broken={"page-3"}, flaky={"page-7"})
    results = await Fetcher(api.get, limit=5).fetch_all(NAMES)
    print("busiest moment:", api.busiest, "calls at once")
    print("failed:", [result for result in results if result.error])
    print("needed a retry:", [result.name for result in results if result.attempts > 1 and not result.error])


asyncio.run(main())
```

Kết quả của `demo.py` (thời gian có thể lệch chút ít tùy máy):

```
one by one      : about 2.0s
limit 20        : about 0.1s
busiest moment: 5 calls at once
failed: [Result(name='page-3', value=None, error='ConnectionError', attempts=3)]
needed a retry: ['page-7']
```

20 trang, mỗi trang 0,1 giây: lần lượt mất khoảng 2 giây, cùng lúc chỉ khoảng 0,1 giây. Trang `page-3` hỏng cả ba lần và được báo riêng; `page-7` lỗi một lần rồi thành công.

## Cùng làm (We Do): test giới hạn

```python
async def test_never_exceeds_the_limit(self):
    api = FakeApi(seconds=0.005)
    await Fetcher(api.get, ____).fetch_all([str(n) for n in range(12)])
    self.assertEqual(____, 3)
```

Gợi ý: con số nào của API giả ghi lại lúc đông nhất? Vì sao kiểm tra **bằng** 3 tốt hơn kiểm tra **không quá** 3?

Đáp án nằm trong `test_fetcher.py`. Kiểm tra "không quá 3" vẫn qua khi code chạy lần lượt từng cái, tức là không bắt được lỗi mất song song.

```python
import asyncio
import unittest

from fake_api import FakeApi
from fetcher import Fetcher


class FetcherTest(unittest.IsolatedAsyncioTestCase):
    async def test_keeps_input_order(self):
        async def call(name):
            await asyncio.sleep(0.03 if name == "slow" else 0)
            return name.upper()

        results = await Fetcher(call).fetch_all(["slow", "fast"])
        self.assertEqual([result.value for result in results], ["SLOW", "FAST"])

    async def test_never_exceeds_the_limit(self):
        api = FakeApi(seconds=0.005)
        await Fetcher(api.get, limit=3).fetch_all([str(n) for n in range(12)])
        self.assertEqual(api.busiest, 3)

    async def test_retries_then_reports(self):
        api = FakeApi(seconds=0, broken={"bad"}, flaky={"flaky"})
        good, flaky, bad = await Fetcher(api.get, retries=2, delay=0).fetch_all(["good", "flaky", "bad"])
        self.assertEqual((good.attempts, flaky.attempts, flaky.value), (1, 2, 5))
        self.assertEqual((bad.attempts, bad.error, bad.value), (3, "ConnectionError", None))
        self.assertEqual(api.calls, 6)

    async def test_timeout(self):
        [result] = await Fetcher(FakeApi(seconds=5).get, timeout=0.01, retries=0).fetch_all(["x"])
        self.assertEqual(result.error, "TimeoutError")

    async def test_bugs_are_not_hidden(self):
        async def buggy(name):
            return name.missing

        with self.assertRaises(AttributeError):
            await Fetcher(buggy).fetch_all(["x"])


if __name__ == "__main__":
    unittest.main()
```

## Tự làm (You Do)

1. Dự đoán thời gian của 20 trang với `limit=5`, mỗi trang 0,1 giây. Sửa `demo.py` để kiểm tra.
2. In tiến độ `7/20` mỗi khi có một trang xong. Gợi ý: `asyncio.as_completed`, hoặc một hàm `on_done` truyền vào.
3. Thêm một chút ngẫu nhiên vào thời gian chờ thử lại (jitter). Nó giúp gì khi 1000 máy cùng mất kết nối một lúc?
4. Thay API giả bằng `httpx.AsyncClient` và gọi một API công khai. Phần nào của `Fetcher` phải sửa?

Gợi ý đáp án: (1) 20 trang chia 5 thành 4 lượt, khoảng 0,4 giây. (3) Không có jitter thì cả 1000 máy thử lại đúng cùng lúc và làm sập máy chủ lần nữa. (4) Không phải sửa gì, miễn là hàm đưa vào đổi lỗi mạng của `httpx` thành
`ConnectionError`, hoặc danh sách lỗi được thử lại cũng được truyền vào.

# Lỗi hay gặp

1. **`gather` không giới hạn.** Chạy tốt với 20 trang, sập với 20 000. `busiest` khi đó bằng số trang.
2. **Bắt `Exception` để thử lại.** Lỗi gõ nhầm tên thuộc tính bị thử lại ba lần rồi biến thành "trang hỏng". `test_bugs_are_not_hidden` chặn việc này.
3. **Bấm giờ trước khi có vé.** Tải càng nhiều thì càng nhiều tác vụ hết giờ trong lúc xếp hàng.
4. **Tăng tốc bài toán tính toán bằng `asyncio`.** Nếu `call` tính toán thay vì chờ, `gather` không nhanh hơn chút nào (bài 049).

# Tóm tắt

- Chạy cùng lúc thì tổng thời gian gần bằng tác vụ chậm nhất chia theo lượt, không phải tổng tất cả.
- `Semaphore` giới hạn số tác vụ đồng thời.
- Chỉ thử lại lỗi tạm thời, chờ lâu dần, và có số lần tối đa.
- Trả về kết quả hoặc lỗi cho từng tác vụ, để một lỗi không làm mất phần còn lại.
- API giả có bộ đếm giúp test được cả tính song song.

Bài tiếp theo: `051-project-layout` (bậc L3), sắp xếp một project lớn thành `src/`, `tests/` và cấu hình.
