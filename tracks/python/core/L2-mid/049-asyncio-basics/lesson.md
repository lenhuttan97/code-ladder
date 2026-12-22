---
title: "async/await cơ bản: làm việc khác trong lúc chờ"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/031-iterators-generators
  - tracks/python/core/L2-mid/033-context-managers
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/asyncio-task.html
  - https://docs.python.org/3/library/asyncio-dev.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao chương trình chờ mạng có thể làm nhiều việc với chỉ một luồng.
2. Viết coroutine, chạy bằng `asyncio.run`, và chạy nhiều việc cùng lúc bằng `gather`.
3. Đặt giới hạn thời gian và xử lý khi một trong nhiều việc bị lỗi.
4. Nhận ra code chặn (blocking) và chọn giữa `asyncio`, thread và process.

# Giải thích

Bài 031 cho thấy một hàm có thể **dừng giữa chừng** tại `yield` rồi chạy tiếp. Coroutine dùng đúng ý tưởng đó để chờ.

## Chờ không phải là làm

Hãy tưởng tượng một người pha hai ấm trà. Cách dở: đun ấm A, đứng nhìn tới khi sôi, rồi mới đun ấm B. Cách tốt: bật cả hai bếp, rồi ngồi chờ một lần. Vẫn chỉ một người, nhưng tổng thời gian còn một nửa, vì
phần lớn thời gian là **chờ**.

Gọi API, đọc cơ sở dữ liệu, tải file đều là chờ. CPU gần như rảnh trong lúc đó.

## Từ vựng

- **Coroutine**: hàm khai báo bằng `async def`. Gọi nó chỉ tạo ra một đối tượng; thân hàm chưa chạy.
- **`await`**: "chờ việc này; trong lúc đó, việc khác cứ chạy".
- **Event loop**: người điều phối. Nó giữ các việc đang chờ và cho việc nào sẵn sàng chạy tiếp. `asyncio.run` tạo ra nó.

Việc chuyển qua lại **chỉ** xảy ra tại `await`. Giữa hai `await`, không ai chen vào được.

## Chọn công cụ

| Việc | Dùng |
|---|---|
| nhiều việc **chờ** mạng, thư viện có hỗ trợ `async` | `asyncio` |
| chờ, nhưng thư viện chỉ có hàm thường | thread (`asyncio.to_thread`, `ThreadPoolExecutor`) |
| tính toán nặng | process (`ProcessPoolExecutor`) |

# Ví dụ

## Ví dụ mẫu (I Do)

### Lần lượt và cùng lúc

```python
import asyncio
import time


async def make_tea(name, seconds):
    print(f"{name}: start")
    await asyncio.sleep(seconds)
    print(f"{name}: done")
    return f"{name} ready"


async def one_by_one():
    return [await make_tea("A", 0.1), await make_tea("B", 0.1)]


async def together():
    return await asyncio.gather(make_tea("A", 0.1), make_tea("B", 0.1))


for plan in (one_by_one, together):
    start = time.perf_counter()
    result = asyncio.run(plan())
    print(f"{plan.__name__}: {result} in about {time.perf_counter() - start:.1f}s\n")
```

Kết quả của `demo.py`:

```
A: start
A: done
B: start
B: done
one_by_one: ['A ready', 'B ready'] in about 0.2s

A: start
B: start
A: done
B: done
together: ['A ready', 'B ready'] in about 0.1s
```

Nhìn thứ tự `start` và `done`: trong `together`, B bắt đầu trước khi A xong. Kết quả của `gather` luôn theo **thứ tự truyền vào**, không theo thứ tự hoàn thành.

### Gọi coroutine chưa chạy gì cả

```python
import asyncio


async def add(a, b):
    return a + b


coroutine = add(2, 3)
print(type(coroutine).__name__)
print(asyncio.run(coroutine))
```

Kết quả của `coroutine_object.py`:

```
coroutine
5
```

### Lỗi và giới hạn thời gian

```python
import asyncio


async def fetch(name, seconds, fail=False):
    await asyncio.sleep(seconds)
    if fail:
        raise ConnectionError(name)
    return name


async def main():
    results = await asyncio.gather(fetch("a", 0.01), fetch("b", 0.01, fail=True), return_exceptions=True)
    print("collected:", results)

    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(fetch("slow", 5))
            group.create_task(fetch("bad", 0.01, fail=True))
    except* ConnectionError as errors:
        print("group failed:", errors.exceptions)

    try:
        async with asyncio.timeout(0.05):
            await fetch("too slow", 5)
    except TimeoutError:
        print("timed out")


asyncio.run(main())
```

Kết quả của `errors.py`:

```
collected: ['a', ConnectionError('b')]
group failed: (ConnectionError('bad'),)
timed out
```

- `gather(..., return_exceptions=True)`: lấy hết kết quả, lỗi nằm lẫn trong danh sách. Dùng khi các việc **độc lập** với nhau.
- `TaskGroup` (từ Python 3.11): một việc lỗi thì **hủy** các việc còn lại. Dùng khi thiếu một việc là cả nhóm vô nghĩa. Việc `slow` 5 giây bị hủy ngay. Nhiều lỗi có thể xảy ra cùng lúc, nên bắt bằng `except*`.
- `asyncio.timeout`: mọi lời gọi mạng thật đều cần giới hạn thời gian.

## Cùng làm (We Do): hỏi giá ba cửa hàng

```python
async def cheapest():
    offers = ____ asyncio.____(
        price_from("Shop A", 120, 0.03),
        price_from("Shop B", 90, 0.01),
        price_from("Shop C", 100, 0.02),
    )
    return min(offers, key=____)

print(____(cheapest()))
```

Gợi ý: `cheapest()` viết ở dòng cuối đã chạy chưa? Tổng thời gian chờ gần bằng số nào?

Đáp án (`we_do.py`):

```python
import asyncio


async def price_from(shop, price, seconds):
    await asyncio.sleep(seconds)
    return shop, price


async def cheapest():
    offers = await asyncio.gather(
        price_from("Shop A", 120, 0.03),
        price_from("Shop B", 90, 0.01),
        price_from("Shop C", 100, 0.02),
    )
    print(offers)
    return min(offers, key=lambda offer: offer[1])


print(asyncio.run(cheapest()))
```

```
[('Shop A', 120), ('Shop B', 90), ('Shop C', 100)]
('Shop B', 90)
```

Tổng thời gian gần bằng cửa hàng **chậm nhất**, 0,03 giây, không phải tổng ba số.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `with_default(awaitable, seconds, default)`: trả về `default` nếu chờ quá lâu.
2. `retry(make_call, times)`: thử lại khi `ConnectionError`, mỗi lần chờ lâu gấp đôi. Vì sao phải nhận một **hàm** thay vì một coroutine?
3. `run_blocking(function, *args)`: gọi một hàm chặn mà không làm đứng event loop.

```python
"""Solutions for the exercises."""
import asyncio


async def with_default(awaitable, seconds, default):
    try:
        async with asyncio.timeout(seconds):
            return await awaitable
    except TimeoutError:
        return default


async def retry(make_call, times, delay=0.01):
    for attempt in range(1, times + 1):
        try:
            return await make_call()
        except ConnectionError:
            if attempt == times:
                raise
            await asyncio.sleep(delay * 2 ** (attempt - 1))


async def run_blocking(function, *args):
    """Run a blocking function without stopping the event loop."""
    return await asyncio.to_thread(function, *args)
```

Bài 2: một đối tượng coroutine chỉ chạy được **một lần**, nên mỗi lần thử phải tạo cái mới. `IsolatedAsyncioTestCase` của `unittest` cho phép viết test bằng `async def`.

# Lỗi hay gặp

```python
import asyncio
import time
import warnings


async def save():
    return "saved"


async def forgot_await():
    result = save()
    print("without await:", type(result).__name__)
    result.close()


asyncio.run(forgot_await())


async def blocking(seconds):
    time.sleep(seconds)


async def main():
    start = time.perf_counter()
    await asyncio.gather(blocking(0.1), blocking(0.1), blocking(0.1))
    print(f"time.sleep blocks everyone: about {time.perf_counter() - start:.1f}s")

    start = time.perf_counter()
    for task in [asyncio.sleep(0.1), asyncio.sleep(0.1), asyncio.sleep(0.1)]:
        await task
    print(f"await in a loop is still one by one: about {time.perf_counter() - start:.1f}s")

    try:
        asyncio.run(save())
    except RuntimeError as error:
        print("RuntimeError:", error)


warnings.simplefilter("ignore")
asyncio.run(main())
```

Kết quả của `misconceptions.py`:

```
without await: coroutine
time.sleep blocks everyone: about 0.3s
await in a loop is still one by one: about 0.3s
RuntimeError: asyncio.run() cannot be called from a running event loop
```

1. **Quên `await`.** Nhận về một đối tượng coroutine, và việc cần làm không hề xảy ra. Python cảnh báo `coroutine ... was never awaited`.
2. **Gọi hàm chặn trong coroutine.** `time.sleep`, `requests.get`, tính toán lâu đều giữ chặt luồng duy nhất, nên mọi việc khác đứng im. Dùng `asyncio.sleep`, thư viện `async`, hoặc `asyncio.to_thread`.
3. **`await` từng cái trong vòng lặp.** Vẫn là lần lượt. Đưa vào `gather` hoặc `TaskGroup`.
4. **Gọi `asyncio.run` khi đang ở trong event loop.** Chỉ gọi nó một lần, ở ngoài cùng. Bên trong thì dùng `await`.

# Tóm tắt

- `asyncio` có lợi khi chương trình chủ yếu **chờ**.
- `async def` tạo coroutine, `await` chờ nó, `asyncio.run` chạy từ ngoài cùng.
- `gather` cho việc độc lập; `TaskGroup` khi lỗi một là hủy hết.
- Luôn đặt giới hạn thời gian cho lời gọi mạng.
- Một hàm chặn làm đứng tất cả.

Bài tiếp theo: `050-project-async-fetcher`, chạy 20 tác vụ và đo xem nhanh hơn bao nhiêu.
