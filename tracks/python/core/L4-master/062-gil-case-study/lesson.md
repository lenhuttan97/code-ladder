---
title: ""Case study: thread, process hay async cho ba bài toán""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L2-mid/049-asyncio-basics
  - tracks/python/core/L3-senior/055-multiprocessing
  - tracks/python/core/L4-master/061-gil-internals
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/howto/free-threading-python.html
  - https://docs.python.org/3/library/concurrent.futures.html
  - https://docs.python.org/3/library/asyncio-dev.html  # running blocking code
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân loại công việc: tính bằng Python, tính trong thư viện C, hay chờ.
2. Đo bốn cách chạy trên cùng một công việc và đọc kết quả.
3. Chọn cách chạy và nêu lý do bằng số đo.
4. Nhận ra khi nào song song làm chậm hơn.

# Giải thích

Ba bài trước dạy từng công cụ: `asyncio` (049), `threading` (054), `multiprocessing` (055). Bài 061 giải thích giới hạn của chúng. Giờ là lúc chọn.

## Hỏi một câu: chương trình đang bận hay đang chờ?

| Loại việc | Ví dụ | Bị giới hạn bởi |
|---|---|---|
| Tính bằng Python thuần | chấm điểm văn bản, phân tích log | GIL |
| Tính trong thư viện C có nhả GIL | băm, nén, NumPy | số nhân CPU |
| Chờ | gọi API, truy vấn cơ sở dữ liệu | bên kia trả lời lâu |

## Mỗi cách có cái giá riêng

- **Thread**: rẻ, dùng chung dữ liệu, phải khóa. Không tăng tốc Python thuần trên bản có GIL.
- **Process**: mỗi tiến trình có GIL riêng nên dùng được nhiều nhân. Khởi động chậm, dữ liệu phải đóng gói gửi qua lại.
- **Async**: một thread phục vụ hàng nghìn việc chờ. Mọi thư viện trên đường đi phải hỗ trợ `await`, và một đoạn tính lâu làm dừng tất cả.

# Ví dụ

## Ví dụ mẫu (I Do): ba công việc, bốn cách chạy

`workloads.py`:

```python
# module: three kinds of work and four ways to run them.
import asyncio
import hashlib
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

JOBS = 8
BLOCK = bytes(100_000_000)


def score_text(seed):
    """Pure Python CPU work, like parsing or scoring."""
    total = seed
    for number in range(8_000_000):
        total = (total * 31 + number) % 1_000_003
    return total


def hash_file(seed):
    """CPU work inside a C library that releases the GIL."""
    return hashlib.sha256(BLOCK).hexdigest()


def call_api(seed):
    """Waiting for a server."""
    time.sleep(0.1)
    return seed


async def call_api_async(seed):
    await asyncio.sleep(0.1)
    return seed


def one_by_one(work):
    return [work(seed) for seed in range(JOBS)]


def threads(work):
    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(work, range(JOBS)))


def processes(work):
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(work, range(JOBS)))


def event_loop(work):
    async def main():
        return await asyncio.gather(*(work(seed) for seed in range(JOBS)))

    return asyncio.run(main())
```

```python
import time

from workloads import (call_api, call_api_async, event_loop, hash_file, one_by_one, processes,
                       score_text, threads)


def seconds(runner, work):
    start = time.perf_counter()
    runner(work)
    return time.perf_counter() - start


if __name__ == "__main__":
    for work in (score_text, hash_file, call_api):
        times = {runner.__name__: seconds(runner, work) for runner in (one_by_one, threads, processes)}
        if work is call_api:
            times["event_loop"] = seconds(event_loop, call_api_async)
        print(f"{work.__name__:<11}", ", ".join(f"{name} {value:.2f} s" for name, value in times.items()))
```

Một lần đo (Python 3.14.4 bản thường, 16 nhân, máy đang chạy việc khác, 2026-12-22):

```
score_text  one_by_one 3.01 s, threads 2.72 s, processes 0.79 s
hash_file   one_by_one 0.44 s, threads 0.23 s, processes 0.28 s
call_api    one_by_one 0.80 s, threads 0.20 s, processes 0.22 s, event_loop 0.10 s
```

Đọc từng dòng:

1. **`score_text`**: thread gần như không giúp gì, GIL cho từng thread chạy lần lượt. Bốn tiến trình nhanh gấp gần 4. Chọn **process**.
2. **`hash_file`**: `hashlib` nhả GIL khi băm khối lớn, nên thread đã nhanh gấp đôi. Process không hơn, vì tốn công khởi động. Chọn **thread**.
3. **`call_api`**: 8 việc, mỗi việc chờ 0,1 giây. Bốn thread làm trong hai lượt. Async chờ cả 8 cùng lúc. Với 8 việc, thread đơn giản hơn và đủ nhanh. Với 5000 việc, chọn **async**.

Chạy ba lần, con số lệch nhau tới 30%. Thứ tự hơn kém thì không đổi. Hãy kết luận từ thứ tự và tỷ lệ lớn, đừng từ vài phần trăm.

## Cùng làm (We Do): dịch vụ tạo ảnh thu nhỏ

Mỗi yêu cầu: tải ảnh từ kho (chờ 200 ms), thu nhỏ (tính 300 ms trong thư viện C có nhả GIL), ghi lại (chờ 50 ms). Máy có 4 nhân, 20 yêu cầu cùng lúc.

```
Tổng thời gian chờ mỗi yêu cầu:   ____ ms
Tổng thời gian tính mỗi yêu cầu:  ____ ms
Giới hạn trên của máy:            4 nhân ÷ 0,3 s = ____ ảnh mỗi giây
Cách chạy đầu tiên nên thử:       ____   vì ____
```

Đáp án: 250; 300; khoảng 13 ảnh mỗi giây; thread pool, vì phần chờ lẫn phần tính đều nhả GIL. Dù chọn cách nào, 13 ảnh mỗi giây vẫn là trần. Muốn hơn phải thêm nhân hoặc giảm việc. Phép chia này mất mười giây và tránh được một tuần viết lại bằng async.

## Tự làm (You Do)

1. Viết `choose(...)` gợi ý cách chạy từ thời gian tính, thời gian chờ và số việc. So với bảng ở trên.
2. Đổi `JOBS` thành 200 cho `call_api`. Dự đoán ba con số trước khi đo.
3. Chạy `measure.py` bằng `python3.14t` (bài 061). Dòng nào đổi nhiều nhất?

Lời giải bài 1:

`you_do.py`:

```python
def choose(cpu_seconds, wait_seconds, jobs, releases_gil=False):
    """Exercise 1: a first guess, to be confirmed by measuring."""
    if cpu_seconds < 0.001 and wait_seconds < 0.001:
        return "plain loop"
    if wait_seconds > 10 * cpu_seconds:
        return "async" if jobs > 100 else "threads"
    return "threads" if releases_gil else "processes"


if __name__ == "__main__":
    print("5000 slow web pages:  ", choose(0.001, 0.5, 5000))
    print("20 slow web pages:    ", choose(0.001, 0.5, 20))
    print("parse 40 log files:   ", choose(2, 0.05, 40))
    print("compress 40 files:    ", choose(2, 0.05, 40, releases_gil=True))
    print("double 5000 numbers:  ", choose(0.0000001, 0, 5000))
```

```
5000 slow web pages:   async
20 slow web pages:     threads
parse 40 log files:    processes
compress 40 files:     threads
double 5000 numbers:   plain loop
```

Bài 3: `score_text` với thread, vì không còn GIL chặn. Bản free-threaded làm lựa chọn "process cho Python thuần" bớt cần thiết.

# Lỗi hay gặp

## 1. Gọi hàm chặn trong async

`misconception_blocking.py`:

```python
import asyncio
import time


async def heartbeat(log):
    while True:
        log.append(time.perf_counter())
        await asyncio.sleep(0.01)


async def longest_silence(work):
    log = []
    task = asyncio.create_task(heartbeat(log))
    await asyncio.sleep(0.03)
    await work()
    await asyncio.sleep(0.03)
    task.cancel()
    return max(b - a for a, b in zip(log, log[1:]))


async def blocking():
    time.sleep(0.3)


async def in_a_thread():
    await asyncio.to_thread(time.sleep, 0.3)


for work in (blocking, in_a_thread):
    silence = asyncio.run(longest_silence(work))
    print(f"{work.__name__}: other tasks stopped for {'a long time' if silence > 0.2 else 'almost no time'}")
```

```
blocking: other tasks stopped for a long time
in_a_thread: other tasks stopped for almost no time
```

Vì sao: `time.sleep`, `requests.get` hay một vòng lặp tính toán không trả quyền cho event loop, nên mọi người dùng khác cùng đứng chờ. Sửa: dùng thư viện async, hoặc đẩy sang thread bằng `asyncio.to_thread`. Việc tính Python thuần lâu thì đẩy sang process pool.

## 2. Gửi việc quá nhỏ cho process pool

`misconception_small_jobs.py`:

```python
import time
from concurrent.futures import ProcessPoolExecutor


def double(number):
    return number * 2


if __name__ == "__main__":
    numbers = range(5_000)
    start = time.perf_counter()
    plain = [double(number) for number in numbers]
    plain_time = time.perf_counter() - start

    with ProcessPoolExecutor(4) as pool:
        start = time.perf_counter()
        assert list(pool.map(double, numbers)) == plain
        pool_time = time.perf_counter() - start
    print("process pool is slower than a plain loop:", pool_time > 20 * plain_time)
```

```
process pool is slower than a plain loop: True
```

Vì sao: mỗi lần nhân hai tốn vài chục nano giây, còn đóng gói và gửi đi tốn hàng chục micro giây. Sửa: gộp việc bằng `chunksize`, hoặc để nguyên vòng lặp.

## 3. Mở số thread bằng số việc

1000 thread cùng gọi một API thì API chặn bạn, hoặc cơ sở dữ liệu hết kết nối. Sửa: giới hạn bằng `max_workers`, hoặc `asyncio.Semaphore`.

## 4. Song song hóa trước khi tối ưu

Bốn tiến trình cho nhanh nhất gấp 4. Đổi một `list` thành `set` có thể cho gấp 100. Sửa: đo và sửa thuật toán trước (bài 064).

# Tóm tắt

- Đang chờ: thread cho vài chục việc, async cho hàng nghìn.
- Đang tính bằng Python thuần: process (hoặc bản free-threaded).
- Đang tính trong thư viện C nhả GIL: thread.
- Việc nhỏ thì để nguyên.
- Tính trần của máy trước khi viết code.

Bài tiếp theo: `063-profiling-tools`, làm sao biết chương trình đang bận ở đâu.
