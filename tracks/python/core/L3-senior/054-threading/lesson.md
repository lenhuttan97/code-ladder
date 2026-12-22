---
title: "Thread: nhiều việc chờ cùng lúc, một vùng nhớ chung"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L2-mid/049-asyncio-basics
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/threading.html
  - https://docs.python.org/3/library/queue.html
  - https://docs.python.org/3/howto/free-threading-python.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy nhiều việc chờ I/O bằng `Thread` và đợi chúng xong.
2. Tái hiện một race condition và sửa bằng `Lock`.
3. Chia việc cho nhóm thread bằng `Queue`, kể cả khi có việc bị lỗi.
4. Giải thích vì sao thread không làm vòng lặp tính toán nhanh hơn trong bản Python thường.

# Giải thích

Bài 049 dùng `asyncio`: một luồng, tự nhường lượt ở mỗi `await`. Nhưng nhiều thư viện không có bản `async`. **Thread** (luồng) cho phép chạy code thường song song về mặt chờ đợi.

## Thread

Các thread của một chương trình dùng **chung bộ nhớ**. Hệ điều hành chuyển qua lại giữa chúng, và có thể chuyển ở **bất kỳ chỗ nào**, không chỉ ở `await`. Tiện vì dễ chia sẻ dữ liệu, nguy hiểm cũng vì vậy.

## GIL

Bản CPython thông dụng có **GIL**: mỗi lúc chỉ một thread chạy mã Python. Khi một thread chờ mạng hay đĩa, nó nhả GIL cho thread khác. Vì vậy:

- việc **chờ** (tải file, gọi API): thread giúp nhiều;
- việc **tính toán**: thread gần như không giúp.

Từ Python 3.13 có thêm bản free-threaded bỏ GIL, nhưng không phải bản mặc định.

## Race condition

`stock = stock - 1` gồm ba bước: đọc, tính, ghi. Hai thread cùng đọc 10 thì cùng ghi 9, và một lần bán biến mất. Kết quả phụ thuộc ai chạy trước, nên gọi là **race condition**. Đây chính là lost update trong bài `database/core#027`, lần này xảy ra trong bộ nhớ.

GIL **không** ngăn được chuyện này, vì thread có thể bị chuyển giữa ba bước.

# Ví dụ

## Ví dụ mẫu (I Do)

### Năm lần tải cùng lúc

`demo.py` giả lập tải file bằng `time.sleep`:

```python
import threading
import time


def download(name, seconds, results):
    time.sleep(seconds)
    results[name] = f"{name} done"


results = {}
start = time.perf_counter()
threads = [threading.Thread(target=download, args=(f"file{i}", 0.2, results)) for i in range(5)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
elapsed = time.perf_counter() - start

print(sorted(results))
print("faster than one by one:", elapsed < 0.6)
```

```
['file0', 'file1', 'file2', 'file3', 'file4']
faster than one by one: True
```

Năm lần, mỗi lần 0.2 giây, xong trong khoảng 0.2 giây. `join()` đợi thread kết thúc; quên nó thì dòng `print` có thể chạy khi `results` còn thiếu.

### Bán hàng: mất dữ liệu

`broken_race.py` cho năm người mua cùng lúc. `sleep` nằm giữa đọc và ghi để lần nào chạy cũng thấy lỗi; không có nó thì lỗi vẫn còn, chỉ hiếm hơn:

```python
import threading
import time

stock = 10


def buy(quantity):
    global stock
    left = stock
    time.sleep(0.05)
    stock = left - quantity


threads = [threading.Thread(target=buy, args=(1,)) for _ in range(5)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print("stock:", stock, "expected 5")
```

```
stock: 9 expected 5
```

### Sửa bằng `Lock`

`stock.py`:

```python
import threading
import time


class Stock:
    def __init__(self, quantity):
        self._quantity = quantity
        self._lock = threading.Lock()

    def buy(self, quantity):
        with self._lock:
            if self._quantity < quantity:
                return False
            left = self._quantity
            time.sleep(0.001)
            self._quantity = left - quantity
            return True

    @property
    def quantity(self):
        with self._lock:
            return self._quantity
```

`with self._lock` chỉ cho một thread vào khối tại một thời điểm. Phép **kiểm tra** và phép **trừ** nằm trong cùng một khối: tách ra thì vẫn bán quá số hàng.

`safe_stock.py` cho năm người, mỗi người mua 3, kho có 10:

```
sold: 3 refused: 2 left: 1
```

Khóa nằm trong lớp `Stock`, nên người dùng lớp không thể quên khóa.

## Cùng làm (We Do): nhóm thread và hàng đợi

1000 việc không cần 1000 thread. Vài thread cùng lấy việc từ một `Queue`; hàng đợi này đã tự khóa bên trong. Điền chỗ trống:

```python
def worker():
    while True:
        try:
            job = waiting.____()
        except queue.ShutDown:
            ____
        try:
            results[job] = work(job)
        except Exception as error:
            errors[job] = ____
```

Gợi ý: khi hết việc, thread phải làm gì để chương trình kết thúc được? Một việc hỏng có nên làm chết cả thread không?

Đáp án (`worker_queue.py`, cần Python 3.13 trở lên vì dùng `Queue.shutdown`):

```python
def run_workers(jobs, work, worker_count=3):
    """Run work(job) for every job. Return (results, errors), each as {job: value}."""
    waiting = queue.Queue()
    results, errors = {}, {}

    def worker():
        while True:
            try:
                job = waiting.get()
            except queue.ShutDown:
                return
            try:
                results[job] = work(job)
            except Exception as error:
                errors[job] = error

    threads = [threading.Thread(target=worker) for _ in range(worker_count)]
    for thread in threads:
        thread.start()
    for job in jobs:
        waiting.put(job)
    waiting.shutdown()
    for thread in threads:
        thread.join()
    return results, errors
```

```
[('4', 4), ('9', 9)]
{'x': ValueError("invalid literal for int() with base 10: 'x'")}
```

## Tự làm (You Do)

1. `Counter` có `add(key)` và `snapshot()`, dùng được từ nhiều thread.
2. `OnceCache(compute)`: nhiều thread cùng hỏi một khóa thì `compute` vẫn chỉ chạy một lần.
3. `repeat_until_stopped(work, seconds, stop)`: lặp lại một việc cho tới khi được báo dừng, và dừng **ngay**, không ngủ hết giấc.

Lời giải (`you_do.py`, kiểm tra bằng `test_threads.py`):

```python
"""Solutions for the exercises."""
import threading


class Counter:
    """Exercise 1: a counter that many threads can use."""

    def __init__(self):
        self._counts = {}
        self._lock = threading.Lock()

    def add(self, key):
        with self._lock:
            self._counts[key] = self._counts.get(key, 0) + 1

    def snapshot(self):
        with self._lock:
            return dict(self._counts)


class OnceCache:
    """Exercise 2: compute each value once, even when many threads ask at the same time."""

    def __init__(self, compute):
        self._compute = compute
        self._values = {}
        self._lock = threading.Lock()

    def get(self, key):
        with self._lock:
            if key not in self._values:
                self._values[key] = self._compute(key)
            return self._values[key]


def repeat_until_stopped(work, seconds, stop):
    """Exercise 3: stop is a threading.Event; wait() returns True as soon as it is set."""
    while not stop.wait(seconds):
        work()
```

Ở bài 2, khóa được giữ trong lúc tính, nên các khóa khác cũng phải chờ. Chấp nhận được khi phép tính ngắn. `snapshot` trả bản sao, vì trả thẳng từ điển thì người nhận đọc nó mà không có khóa.

# Lỗi hay gặp

## 1. Dùng thread để tính cho nhanh

`measure_cpu.py` đếm hai lần, tuần tự rồi bằng hai thread. Một lần chạy trên máy viết bài:

```
one by one 0.19s, two threads 0.18s
```

Vì sao: GIL chỉ cho một thread chạy mã Python mỗi lúc.

Sửa: việc nặng tính toán dùng tiến trình, ở bài 055.

## 2. Lỗi trong thread không làm chương trình dừng

`broken_silent_error.py`:

```python
import sys
import threading


def work():
    raise ValueError("bad file")


threading.excepthook = lambda args: print("in the thread:", args.exc_type.__name__, args.exc_value)
thread = threading.Thread(target=work)
thread.start()
thread.join()
print("main program continues, exit code will be 0")
```

```
in the thread: ValueError bad file
main program continues, exit code will be 0
```

Vì sao: lỗi chỉ kết thúc thread đó. `join()` không ném lại lỗi cho thread chính.

Sửa: bắt lỗi trong thread rồi cất lại như `run_workers`, hoặc dùng `Future` ở bài 056.

## 3. Khóa chỗ ghi, quên chỗ đọc

`if stock.quantity >= 3: stock.buy(3)` vẫn có khe hở giữa hai lời gọi, dù mỗi lời gọi đều có khóa.

Sửa: gộp kiểm tra và thay đổi vào một phương thức, và xem kết quả trả về.

## 4. Khóa hai thứ ngược thứ tự

Hai thread mỗi bên giữ một `Lock` và chờ khóa kia thì đứng im mãi. Cách tránh giống bài `database/core#028`: luôn khóa theo cùng một thứ tự, hoặc chỉ dùng một khóa.

# Tóm tắt

- Thread hợp với việc chờ; không giúp tính toán trong bản Python có GIL.
- Thread dùng chung bộ nhớ và có thể bị chuyển ở bất kỳ đâu.
- `Lock` phải bao cả đọc, kiểm tra và ghi.
- `Queue` cho vài thread chia nhau nhiều việc.
- Lỗi trong thread phải được bắt và chuyển ra ngoài.

Bài tiếp theo: `055-multiprocessing`, dùng nhiều nhân CPU.
