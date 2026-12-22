---
title: "Đa tiến trình: dùng nhiều nhân CPU và trả phí chuyển dữ liệu"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L3-senior/054-threading
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/multiprocessing.html
  - https://docs.python.org/3/library/pickle.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia một việc nặng CPU cho nhiều tiến trình bằng `Pool`.
2. Giải thích vì sao sửa biến trong tiến trình con không đổi biến ở tiến trình chính.
3. Chọn kích thước phần việc để phí chuyển dữ liệu không nuốt hết phần lợi.
4. Sửa hai lỗi khởi động hay gặp: thiếu `if __name__ == "__main__"` và hàm không pickle được.

# Giải thích

Bài 054 cho thấy thread không giúp việc tính toán, vì GIL. **Tiến trình** (process) là một chương trình riêng, có Python riêng và GIL riêng, nên nhiều tiến trình chạy trên nhiều nhân cùng lúc.

## Không có gì dùng chung

Mỗi tiến trình có bộ nhớ riêng. Muốn đưa dữ liệu sang, Python phải **pickle** nó: đổi đối tượng thành dãy byte, gửi đi, rồi dựng lại ở bên kia. Kết quả quay về cũng vậy.

Vì thế có một phép cân: phần tính toán phải **lớn hơn nhiều** so với phí đóng gói và gửi.

## Tiến trình con khởi động thế nào

Có ba cách: `fork`, `spawn` và `forkserver`. Từ Python 3.14, Linux mặc định dùng `forkserver`; Windows và macOS dùng `spawn`. Với cả hai cách này, tiến trình con phải **nạp lại module chính** để tìm hàm của bạn. Code viết ngoài mọi hàm
sẽ chạy lại, nên phần khởi động phải nằm trong `if __name__ == "__main__":`.

# Ví dụ

## Ví dụ mẫu (I Do): đếm số nguyên tố

`primes.py` chứa phần tính toán:

```python
def count_primes(limits):
    """Count primes in [low, high). Pure CPU work."""
    low, high = limits
    return sum(n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(low, high))


def split(high, parts):
    """Cut [0, high) into many small ranges, so that no worker waits for a big one."""
    size = high // parts
    return [(i * size, high if i == parts - 1 else (i + 1) * size) for i in range(parts)]
```

`split` cắt thành nhiều phần nhỏ. Số lớn kiểm tra lâu hơn số nhỏ, nên chia đúng 4 phần cho 4 tiến trình thì tiến trình giữ phần cuối làm lâu nhất, còn ba tiến trình kia ngồi chờ.

`demo.py`:

```python
import multiprocessing
import os

from primes import count_primes, split


def work(limits):
    return os.getpid(), count_primes(limits)


if __name__ == "__main__":
    with multiprocessing.Pool(processes=4) as pool:
        answers = pool.map(work, split(20_000, 8))
    print("primes below 20000:", sum(count for _, count in answers))
    print("work ran in the main process:", os.getpid() in {pid for pid, _ in answers})
```

```
primes below 20000: 2262
work ran in the main process: False
```

`pool.map` trả kết quả đúng thứ tự đầu vào. Chỉ có hai con số đi qua ranh giới cho mỗi phần việc, nên phí gửi rất nhỏ.

### Đo lợi và phí

`measure_cost.py` so cả hai loại việc. Một lần chạy trên máy viết bài, 16 nhân logic:

```
primes, 1 process             1.597s
primes, 4 threads             1.512s
primes, 4 processes           0.429s
n + 1, 1 process              0.002s
n + 1, 4 processes, chunk 1   0.482s
n + 1, 4 processes, chunk 500 0.012s
```

- Số nguyên tố: 4 thread không nhanh hơn, 4 tiến trình nhanh gần 4 lần.
- `n + 1`: mỗi phép cộng quá rẻ. Gửi từng số một (`chunksize=1`) chậm hơn hàng trăm lần so với tự làm. Gộp 500 số mỗi lần gửi thì đỡ nhiều, nhưng vẫn không có lợi.

## Cùng làm (We Do): đếm từ

Mỗi tiến trình đếm một phần, tiến trình chính gộp lại. Điền chỗ trống:

```python
def word_count(lines, processes=2, chunk=1000):
    chunks = [lines[i:i + ____] for i in range(0, len(lines), ____)]
    total = Counter()
    with multiprocessing.Pool(processes) as pool:
        for part in pool.imap_unordered(____, chunks):
            total += ____
    return total
```

Gợi ý: gửi gì qua, nhận gì về, để thứ quay về nhỏ hơn thứ gửi đi?

Đáp án (`you_do.py`):

```python
def count_words(lines):
    return Counter(word.lower() for line in lines for word in line.split())


def word_count(lines, processes=2, chunk=1000):
    """Exercise 1: count in the workers, merge the small results in the main process."""
    chunks = [lines[i:i + chunk] for i in range(0, len(lines), chunk)]
    total = Counter()
    with multiprocessing.Pool(processes) as pool:
        for part in pool.imap_unordered(count_words, chunks):
            total += part
    return total
```

`imap_unordered` trả phần nào xong trước, hợp với phép cộng vì thứ tự không quan trọng. Nếu dữ liệu nằm trong file lớn, hãy gửi **đường dẫn và vị trí** để tiến trình con tự đọc, thay vì gửi nội dung.

## Tự làm (You Do)

1. Đoán trước rồi chạy: đổi `split(20_000, 8)` trong `demo.py` thành `split(20_000, 1)`. Còn lợi gì từ 4 tiến trình không?
2. `shared_counter(processes, times)`: các tiến trình cùng tăng một `multiprocessing.Value`. Có cần khóa không?
3. Bạn có 200 bức ảnh, mỗi ảnh 5 MB, cần đọc rồi thu nhỏ. Nên gửi cho tiến trình con nội dung ảnh hay đường dẫn?

Lời giải bài 1: không, vì chỉ có một phần việc thì một tiến trình làm hết.

Lời giải bài 2, kiểm tra bằng `test_processes.py`:

```python
def _add(counter, times):
    for _ in range(times):
        with counter.get_lock():
            counter.value += 1


def shared_counter(processes=2, times=500):
    """Exercise 2: Value lives in shared memory, and still needs its lock."""
    counter = multiprocessing.Value("i", 0)
    workers = [multiprocessing.Process(target=_add, args=(counter, times)) for _ in range(processes)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    return counter.value
```

`Value` nằm trong bộ nhớ dùng chung thật, nên `counter.value += 1` lại có race condition của bài 054.

Lời giải bài 3: đường dẫn. Bài 057 làm đúng việc này.

# Lỗi hay gặp

## 1. Sửa biến toàn cục trong tiến trình con

```python
import multiprocessing

results = []


def work(n):
    results.append(n * n)
    return len(results)


if __name__ == "__main__":
    process = multiprocessing.Process(target=work, args=(5,))
    process.start()
    process.join()
    print("exit code:", process.exitcode, "| list in the main process:", results)
```

```
exit code: 0 | list in the main process: []
```

Vì sao: tiến trình con thêm vào **danh sách của nó**. Mã thoát 0 nên không ai báo lỗi.

Sửa: trả kết quả về bằng `return` qua `Pool`, hoặc gửi qua `multiprocessing.Queue`.

## 2. Thiếu `if __name__ == "__main__"`

`samples/no_guard.py` tạo `Pool` ngay ở cấp module. Chạy qua `broken_no_guard.sh`:

```python
import multiprocessing


def work(n):
    return n * 2


with multiprocessing.Pool(2) as pool:
    print(pool.map(work, [1, 2]))
```

```
An attempt has been made to start a new process before the
current process has finished its bootstrapping phase.
```

Vì sao: tiến trình con nạp lại file này, gặp lại dòng tạo `Pool`, và lại định sinh thêm tiến trình.

Sửa: đưa phần khởi động vào `if __name__ == "__main__":`.

## 3. Truyền `lambda` hoặc hàm lồng nhau

```python
import multiprocessing

if __name__ == "__main__":
    with multiprocessing.Pool(2) as pool:
        try:
            pool.map(lambda n: n * 2, [1, 2])
        except Exception as error:
            print(type(error).__name__ + ":", str(error).split(" at 0x")[0])
```

```
PicklingError: Can't pickle <function <lambda>
```

Vì sao: pickle chỉ gửi **tên** hàm, bên kia tự import. `lambda` không có tên để tìm.

Sửa: viết hàm ở cấp module. Cần thêm tham số thì dùng `functools.partial`.

# Tóm tắt

- Mỗi tiến trình có Python và bộ nhớ riêng, nên dùng được nhiều nhân.
- Dữ liệu qua lại phải pickle; phần việc phải đủ lớn để bù phí.
- Chia thành nhiều phần hơn số tiến trình để không ai phải ngồi chờ.
- Hàm nằm ở cấp module, khởi động nằm trong `if __name__ == "__main__"`.
- Trả kết quả bằng `return`, không bằng biến toàn cục.

Bài tiếp theo: `056-concurrent-futures`, một cách dùng chung cho cả thread lẫn tiến trình.
