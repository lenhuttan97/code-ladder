---
title: "concurrent.futures: một cách gọi cho thread và tiến trình"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L3-senior/054-threading
  - tracks/python/core/L3-senior/055-multiprocessing
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/concurrent.futures.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gửi việc vào pool bằng `submit`, lấy kết quả theo thứ tự hoàn thành bằng `as_completed`.
2. Không bỏ sót lỗi xảy ra trong pool.
3. Viết code dùng được với cả `ThreadPoolExecutor` và `ProcessPoolExecutor`.
4. Nói đúng `timeout` và `cancel` làm được gì, không làm được gì.

# Giải thích

Bài 054 tự viết nhóm thread với hàng đợi; bài 055 dùng `Pool`. Hai cách gọi khác nhau cho cùng một ý. Module `concurrent.futures` gộp chúng lại.

## Executor và Future

- **Executor** là nhóm thread hoặc tiến trình có sẵn, nhận việc và chia cho nhau.
- **Future** là phiếu hẹn: `submit` trả nó về **ngay**, còn kết quả sẽ có sau.

Hỏi `future.result()` thì chờ tới khi xong. Nếu việc bị lỗi, lỗi được **ném lại** đúng lúc này. Đây là điểm hơn hẳn `Thread`, nơi lỗi biến mất.

## Hai cách lấy kết quả

| Cách | Thứ tự trả về | Khi có lỗi |
|---|---|---|
| `pool.map(fn, items)` | theo đầu vào | ném lỗi khi đọc tới phần tử đó, mất các kết quả sau |
| `submit` và `as_completed` | xong trước trả trước | xử lý riêng từng việc |

# Ví dụ

## Ví dụ mẫu (I Do): ba lần tải, một lần hỏng

`demo.py`:

```python
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch(name, seconds):
    time.sleep(seconds)
    if name == "bad":
        raise ConnectionError("server refused")
    return f"{name}: ok"


jobs = {"slow": 0.3, "bad": 0.15, "fast": 0.01}

with ThreadPoolExecutor(max_workers=3) as pool:
    futures = {pool.submit(fetch, name, seconds): name for name, seconds in jobs.items()}
    for future in as_completed(futures):
        try:
            print(future.result())
        except ConnectionError as error:
            print(f"{futures[future]}: failed, {error}")
```

```
fast: ok
bad: failed, server refused
slow: ok
```

- `futures` là từ điển từ phiếu hẹn về tên việc. Không có nó thì khi lỗi, ta không biết việc nào hỏng.
- `as_completed` trả `fast` trước dù nó được gửi sau cùng.
- `try` nằm **trong** vòng lặp, nên một việc hỏng không chặn các việc khác.
- Ra khỏi `with`, pool đợi mọi việc xong rồi mới đóng.

Khi mọi việc đều phải thành công và cần đúng thứ tự thì `map` gọn hơn (`map_demo.py`):

```
[0.2, 0.01, 0.1]
```

Đầu vào là `[0.2, 0.01, 0.1]`: việc giữa xong đầu tiên nhưng kết quả vẫn theo thứ tự cũ.

## Đổi thread thành tiến trình

`fetcher.py` nhận pool từ ngoài và gom kết quả lẫn lỗi:

```python
"""Run many jobs, keep the good results, and report the failures."""
from concurrent.futures import Executor, as_completed
from dataclasses import dataclass, field


@dataclass
class Report:
    results: dict = field(default_factory=dict)
    errors: dict = field(default_factory=dict)


def run_all(pool: Executor, work, jobs) -> Report:
    report = Report()
    futures = {pool.submit(work, job): job for job in jobs}
    for future in as_completed(futures):
        job = futures[future]
        if error := future.exception():
            report.errors[job] = error
        else:
            report.results[job] = future.result()
    return report
```

`swap_pool.py` chạy cùng hàm đó với hai loại pool:

```python
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from fetcher import run_all


def reciprocal(n):
    return round(1 / n, 2)


if __name__ == "__main__":
    for pool_class in (ThreadPoolExecutor, ProcessPoolExecutor):
        with pool_class(max_workers=2) as pool:
            report = run_all(pool, reciprocal, [4, 0, 2])
        print(pool_class.__name__, sorted(report.results.items()), report.errors)
```

```
ThreadPoolExecutor [(2, 0.5), (4, 0.25)] {0: ZeroDivisionError('division by zero')}
ProcessPoolExecutor [(2, 0.5), (4, 0.25)] {0: ZeroDivisionError('division by zero')}
```

Đổi được, nhưng luật của bài 055 vẫn còn: với tiến trình, hàm phải ở cấp module và dữ liệu phải pickle được.

Chọn thế nào: việc chờ I/O thì dùng thread, việc nặng CPU thì dùng tiến trình.

## Cùng làm (We Do): lấy câu trả lời đầu tiên

Có ba máy chủ cùng dữ liệu. Hỏi cả ba, lấy câu trả lời **tốt** đầu tiên. Điền chỗ trống:

```python
waiting = {pool.submit(call) for call in calls}
errors = []
while waiting:
    done, waiting = wait(waiting, return_when=____)
    for future in done:
        if error := future.____():
            errors.append(error)
            continue
        for other in waiting:
            other.____()
        return future.result()
raise ExceptionGroup("every call failed", errors)
```

Gợi ý: máy trả lời nhanh nhất có thể trả về lỗi. Khi đó phải làm gì với hai máy còn lại?

Đáp án (`you_do.py`):

```python
def first_answer(pool, calls):
    """Exercise 1: ask several mirrors, use the first good answer."""
    waiting = {pool.submit(call) for call in calls}
    errors = []
    while waiting:
        done, waiting = wait(waiting, return_when=FIRST_COMPLETED)
        for future in done:
            if error := future.exception():
                errors.append(error)
                continue
            for other in waiting:
                other.cancel()
            return future.result()
    raise ExceptionGroup("every call failed", errors)
```

## Tự làm (You Do)

1. `all_or_nothing(pool, work, jobs)`: trả mọi kết quả theo thứ tự; một việc lỗi thì hủy những việc chưa bắt đầu rồi ném lỗi đó.
2. Trong `demo.py`, đổi `max_workers=3` thành `1`. Đoán thứ tự in ra.
3. Đoạn `[pool.submit(f, x).result() for x in items]` chạy song song hay tuần tự? Sửa lại.

Lời giải bài 1, kiểm tra bằng `test_futures.py`:

```python
def all_or_nothing(pool, work, jobs):
    """Exercise 2: stop starting new jobs as soon as one fails."""
    futures = [pool.submit(work, job) for job in jobs]
    _, waiting = wait(futures, return_when=FIRST_EXCEPTION)
    for future in waiting:
        future.cancel()
    for future in futures:
        if not future.cancelled() and (error := future.exception()):
            raise error
    return [future.result() for future in futures]
```

Lời giải bài 2: `slow`, `bad`, `fast`, đúng thứ tự gửi, vì chỉ có một người làm.

Lời giải bài 3: tuần tự, vì `.result()` chờ xong mới gửi việc kế tiếp. Gửi hết trước, rồi mới lấy kết quả.

# Lỗi hay gặp

## 1. Gửi việc mà không bao giờ hỏi kết quả

```python
from concurrent.futures import ThreadPoolExecutor


def save(n):
    return 10 // n


with ThreadPoolExecutor() as pool:
    future = pool.submit(save, 0)
print("finished, nobody noticed:", future.done())
print("the error was here:", repr(future.exception()))
```

```
finished, nobody noticed: True
the error was here: ZeroDivisionError('division by zero')
```

Vì sao: lỗi được cất trong `Future`, chờ người hỏi. Không ai hỏi thì không ai biết.

Sửa: luôn gọi `result()` hoặc `exception()` cho mọi `Future`.

## 2. Tưởng `timeout` dừng được công việc

```python
import time
from concurrent.futures import ThreadPoolExecutor

finished = []


def slow():
    time.sleep(0.3)
    finished.append("work")


start = time.perf_counter()
with ThreadPoolExecutor() as pool:
    future = pool.submit(slow)
    try:
        future.result(timeout=0.05)
    except TimeoutError:
        print("gave up waiting; cancelled:", future.cancel())
print("the pool still waited:", time.perf_counter() - start > 0.25, finished)
```

```
gave up waiting; cancelled: False
the pool still waited: True ['work']
```

Vì sao: `timeout` chỉ giới hạn thời gian **bạn chờ**. Việc đã chạy thì không hủy được, và `with` vẫn đợi nó xong.

Sửa: đặt giới hạn thời gian ngay trong công việc, như tham số `timeout` của thư viện HTTP.

## 3. Việc trong pool lại chờ một việc khác trong cùng pool

`samples/nested.py` có pool một thread:

```python
from concurrent.futures import ThreadPoolExecutor

pool = ThreadPoolExecutor(max_workers=1)


def outer():
    return pool.submit(lambda: "inner").result()


print(pool.submit(outer).result())
```

`broken_nested.sh` chạy nó và phải dừng từ bên ngoài:

```
no answer after 2 seconds, killed from outside
```

Vì sao: `outer` chiếm thread duy nhất và chờ `inner`, còn `inner` chờ thread trống. Pool lớn hơn chỉ khiến lỗi hiếm hơn.

Sửa: không gọi `.result()` bên trong một việc của cùng pool. Để nơi gửi việc nối các bước lại.

# Tóm tắt

- `submit` trả `Future` ngay; `result()` chờ và ném lại lỗi.
- `map` giữ thứ tự; `as_completed` trả việc xong trước.
- Hàm nhận pool từ ngoài thì đổi được giữa thread và tiến trình.
- `timeout` là thời gian chờ của bạn, không dừng công việc.
- Mỗi `Future` phải có người hỏi kết quả.

Bài tiếp theo: `057-project-parallel-tasks`, thu nhỏ hàng loạt ảnh và đo tăng tốc.
