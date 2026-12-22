---
title: ""GIL bên trong: một chìa khóa cho cả trình thông dịch""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L3-senior/054-threading
  - tracks/python/core/L4-master/060-object-model-and-gc
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/glossary.html
  - https://docs.python.org/3/whatsnew/3.14.html
  - https://docs.python.org/3/howto/free-threading-python.html
  - https://docs.python.org/3/library/sys.html#sys.setswitchinterval
  - https://peps.python.org/pep-0779/  # criteria for supported status
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích GIL bảo vệ cái gì và không bảo vệ cái gì.
2. Nêu hai lúc GIL được nhả.
3. Đọc số đo để biết một chương trình có bị GIL giới hạn không.
4. Trình bày bản free-threaded: được gì, trả giá gì, kiểm tra thế nào.

# Giải thích

Bài 060 nói mỗi đối tượng có một số đếm tham chiếu, và nó đổi liên tục. Hai thread cùng tăng một số đếm mà không phối hợp thì số đếm sai, và đối tượng bị hủy khi vẫn còn người dùng.

## Một khóa cho tất cả

CPython bản thường giải quyết bằng một khóa duy nhất, **GIL** (global interpreter lock). Thread phải giữ GIL mới được chạy bytecode. Vì vậy tại mỗi thời điểm chỉ một thread chạy mã Python, dù máy có 16 nhân.

## GIL được nhả khi nào?

1. **Khi chờ**: đọc mạng, đọc đĩa, `sleep`. Một số thư viện C cũng nhả khi tính toán lâu, như `hashlib`, `zlib`, NumPy.
2. **Khi thread khác xin**: sau 5 mili giây, thread đang chạy phải nhường ở một điểm an toàn.

## Bản free-threaded

Từ Python 3.13 có bản dựng không có GIL, và Python 3.14 chính thức hỗ trợ nó (PEP 779). Đó là một **bản cài riêng**, tên thường có chữ `t` ở cuối, ví dụ `python3.14t`. Bản mặc định vẫn có GIL. Bỏ GIL đòi hỏi cách đếm tham chiếu mới và khóa riêng trong từng list, dict.

# Ví dụ

## Ví dụ mẫu (I Do): cùng code, hai bản Python

`measure.py` cho 1 thread rồi 4 thread, mỗi thread làm trọn một phần việc:

```python
import sys
import sysconfig
import threading
import time


def count_down(n):
    while n:
        n -= 1


def run(work, workers):
    threads = [threading.Thread(target=work) for _ in range(workers)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return time.perf_counter() - start


if __name__ == "__main__":
    build = "free-threaded" if sysconfig.get_config_var("Py_GIL_DISABLED") else "standard"
    gil = getattr(sys, "_is_gil_enabled", lambda: True)()
    print(f"Python {sys.version.split()[0]}, {build} build, GIL enabled: {gil}")
    for name, work in [("counting (CPU)", lambda: count_down(20_000_000)),
                       ("sleeping (waiting)", lambda: time.sleep(0.5))]:
        one, four = (min(run(work, workers) for _ in range(3)) for workers in (1, 4))
        print(f"{name}: 1 thread {one:.2f} s, 4 threads {four:.2f} s for 4x the work")
```

Số đo trong container Docker trên một máy 16 nhân, 2026-12-22. Máy của bạn sẽ ra số khác:

```
Python 3.14.11, standard build, GIL enabled: True
counting (CPU): 1 thread 0.22 s, 4 threads 1.28 s for 4x the work
sleeping (waiting): 1 thread 0.50 s, 4 threads 0.50 s for 4x the work
Python 3.14.11, free-threaded build, GIL enabled: False
counting (CPU): 1 thread 0.36 s, 4 threads 0.54 s for 4x the work
sleeping (waiting): 1 thread 0.50 s, 4 threads 0.50 s for 4x the work
```

Đọc từng cặp:

1. **Đếm số, bản thường**: việc gấp 4 mà thời gian gấp gần 6. Các thread xếp hàng, cộng thêm phí tranh khóa.
2. **Đếm số, không GIL**: việc gấp 4 mà thời gian chỉ gấp 1,5. Bốn nhân cùng chạy.
3. **Một thread, không GIL**: chậm hơn (0,36 so với 0,22). Tài liệu Python 3.14 nói mức chậm một thread khoảng 5–10% trên bộ đo pyperformance. Vòng lặp nhỏ này bị nặng hơn, nên hãy đo chính chương trình của bạn.
4. **Chờ**: như nhau ở cả hai bản, vì chờ thì đã nhả GIL.

Chạy lại bằng `uv`:

```bash
uv run --no-project --python 3.14 python measure.py
uv run --no-project --python 3.14t python measure.py
```

## Thread không cần tự nguyện nhường

`switching.py`:

```python
import sys
import threading

print("switch interval:", sys.getswitchinterval(), "s")

done = threading.Event()
ticks = 0


def busy():
    while not done.is_set():
        pass


threading.Thread(target=busy).start()
for _ in range(20):
    ticks += 1
    threading.Event().wait(0.001)
done.set()
print("the waiting thread still ran", ticks, "times")
```

```
switch interval: 0.005 s
the waiting thread still ran 20 times
```

Thread `busy` lặp vô tận mà không nhả gì, nhưng thread chính vẫn chạy đủ 20 lần, nhờ cơ chế xin nhường sau mỗi 5 ms.

## Cùng làm (We Do): GIL có bảo vệ kho hàng không?

Còn một món hàng, hai người mua. `misconception_counter.py`:

```python
import threading


class Stock:
    def __init__(self):
        self.left = 1
        self.sold = 0


def sell(stock, both_checked):
    if stock.left > 0:
        both_checked.wait()
        stock.left -= 1
        stock.sold += 1


def sell_safely(stock, lock):
    with lock:
        if stock.left > 0:
            stock.left -= 1
            stock.sold += 1


def run(target, stock, helper):
    threads = [threading.Thread(target=target, args=(stock, helper)) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return stock


unsafe = run(sell, Stock(), threading.Barrier(2))
print("without a lock: sold", unsafe.sold, "of 1, left", unsafe.left)
safe = run(sell_safely, Stock(), threading.Lock())
print("with a lock:    sold", safe.sold, "of 1, left", safe.left)
```

`Barrier` buộc cả hai thread dừng giữa lúc kiểm tra và lúc trừ, để lỗi hiếm gặp xảy ra mọi lần. Điền dự đoán:

```
Không khóa: bán ____ món, còn ____
Có khóa:    bán ____ món, còn ____
Bản có GIL vẫn sai vì: ____
```

```
without a lock: sold 2 of 1, left -1
with a lock:    sold 1 of 1, left 0
```

Đáp án: GIL giữ cho **từng thao tác nội bộ** không hỏng. Chuỗi "kiểm tra rồi trừ" gồm nhiều lệnh, và GIL có thể đổi chủ ở giữa. Bảo vệ quy tắc nghiệp vụ là việc của `Lock` do bạn đặt.

## Tự làm (You Do)

1. Chạy `measure.py` trên máy bạn, thêm trường hợp 2 và 8 thread. Vẽ thời gian theo số thread.
2. Viết `Cache.get(key)` sao cho 20 thread cùng hỏi một khóa thì `load` chỉ chạy một lần.
3. Với một thư viện C bạn đang dùng, tìm xem nó đã hỗ trợ free-threaded chưa. Nếu chưa, điều gì xảy ra khi import?

Lời giải bài 2:

`you_do.py`:

```python
import threading


class Cache:
    """Exercise 2: compute each key once, even when many threads ask together."""

    def __init__(self, load):
        self._load, self._lock, self._values = load, threading.Lock(), {}

    def get(self, key):
        with self._lock:
            if key not in self._values:
                self._values[key] = self._load(key)
            return self._values[key]


if __name__ == "__main__":
    calls = []
    cache = Cache(lambda key: calls.append(key) or key.upper())
    threads = [threading.Thread(target=cache.get, args=("tea",)) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(cache.get("tea"), "loaded", len(calls), "time")
```

```
TEA loaded 1 time
```

Khóa này còn thô: hai khóa khác nhau cũng phải chờ nhau trong lúc `load`. Chấp nhận được khi `load` nhanh. Bài 3: Python có thể **bật lại GIL** cho cả tiến trình và in cảnh báo. Kiểm tra bằng `sys._is_gil_enabled()`.

# Lỗi hay gặp

## 1. "Có GIL nên không cần Lock"

Ví dụ ở phần Cùng làm bác bỏ câu này. Code dựa vào may mắn của GIL sẽ lộ lỗi nhiều hơn khi chuyển sang bản free-threaded.

## 2. "GIL làm thread vô dụng"

Với việc chờ (mạng, đĩa, cơ sở dữ liệu), 4 thread nhanh gấp 4, như dòng `sleeping`. GIL chỉ chặn việc tính toán bằng mã Python thuần.

## 3. Cài bản free-threaded rồi chờ mọi thứ nhanh lên

Chương trình một thread sẽ chậm đi một chút và dùng nhiều bộ nhớ hơn. Chỉ có lợi khi bạn thật sự chia việc CPU ra nhiều thread, và các thư viện C bạn dùng đã hỗ trợ.

## 4. Dùng chung iterator giữa các thread

Tài liệu của bản free-threaded cảnh báo: nhiều thread cùng đọc một iterator có thể thấy phần tử lặp hoặc thiếu. Sửa: dùng `queue.Queue`, hoặc chia dữ liệu trước cho từng thread.

# Tóm tắt

- GIL bảo vệ phần bên trong của trình thông dịch, trước hết là số đếm tham chiếu.
- Nó được nhả khi chờ, và phải nhường sau khoảng 5 ms nếu có thread khác xin.
- Nhiều thread giúp việc chờ, không giúp việc tính bằng Python thuần trên bản thường.
- Bản free-threaded được hỗ trợ chính thức từ 3.14, là bản cài riêng, có giá cho code một thread.
- Quy tắc nghiệp vụ vẫn cần `Lock` ở mọi bản.

Bài tiếp theo: `062-gil-case-study`, chọn thread, process hay async cho ba bài toán.
