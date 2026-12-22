---
title: ""Công cụ profile: hỏi chương trình xem nó tốn thời gian ở đâu""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L4-master/060-object-model-and-gc
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/profile.html
  - https://docs.python.org/3/whatsnew/3.15.html
  - https://docs.python.org/3/library/timeit.html
  - https://docs.python.org/3/library/tracemalloc.html
  - https://docs.python.org/3/library/profiling.sampling.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng công cụ: `timeit`, `cProfile`, `tracemalloc` hay bộ lấy mẫu.
2. Đọc bảng của `cProfile`: số lần gọi, thời gian riêng, thời gian gộp.
3. Tìm dòng code giữ nhiều bộ nhớ nhất.
4. Giải thích hai cách profile, ghi mọi lần gọi và lấy mẫu, khác nhau ở đâu.

# Giải thích

Bài 062 đo cả chương trình bằng đồng hồ. Con số đó cho biết **bao lâu**, chưa cho biết **ở đâu**. Đoán chỗ chậm rất hay sai, kể cả với người nhiều kinh nghiệm.

## Bốn câu hỏi, bốn công cụ

| Câu hỏi | Công cụ |
|---|---|
| Đoạn nhỏ này so với đoạn kia, cái nào nhanh? | `timeit` |
| Hàm nào chiếm nhiều thời gian? | `cProfile` |
| Dòng nào giữ nhiều bộ nhớ? | `tracemalloc` |
| Tiến trình đang chạy thật đang làm gì? | bộ lấy mẫu |

## Ghi mọi lần gọi hay lấy mẫu?

`cProfile` ghi lại **từng** lần vào ra hàm. Số lần gọi chính xác, nhưng chương trình chậm đi, và các hàm nhỏ bị thổi phồng.

**Bộ lấy mẫu** (sampling profiler) nhìn stack vài trăm tới vài nghìn lần mỗi giây. Hàm nào hay có mặt thì tốn nhiều thời gian. Kết quả là ước lượng, đổi lại hầu như không làm chậm chương trình.

Python 3.15 gom cả hai vào package `profiling`: `profiling.tracing` (chính là `cProfile`; tên cũ vẫn dùng được) và `profiling.sampling`, bộ lấy mẫu có tên Tachyon. Module `profile` cũ bị bỏ dần và sẽ xóa ở 3.17.

# Ví dụ

## Ví dụ mẫu (I Do): báo cáo chậm

`slow_report.py` tính tổng tiền theo khách:

```python
# module: a report that is slow for one clear reason.
def load_orders(count=3000):
    return [{"id": n, "customer": n % 700, "total": n % 90} for n in range(count)]


def customer_ids(orders):
    found = []
    for order in orders:
        if order["customer"] not in found:
            found.append(order["customer"])
    return found


def total_for(orders, customer):
    return sum(order["total"] for order in orders if order["customer"] == customer)


def build_report(orders):
    return {customer: total_for(orders, customer) for customer in customer_ids(orders)}
```

Trước khi đo, hãy đoán: `customer_ids` hay `total_for` tốn hơn?

`use_cprofile.py`:

```python
import cProfile
import pstats

from slow_report import build_report, load_orders

orders = load_orders()
with cProfile.Profile() as profile:
    build_report(orders)

stats = pstats.Stats(profile)
rows = [(name, calls, total, cumulative) for (_, _, name), (_, calls, total, cumulative, _) in stats.stats.items()]
whole = max(cumulative for *_, cumulative in rows)
print(f"{'function':<28}{'calls':>8}{'own %':>8}{'with callees %':>16}")
for name, calls, total, cumulative in sorted(rows, key=lambda row: -row[3])[:6]:
    print(f"{name:<28}{calls:>8}{100 * total / whole:>8.0f}{100 * cumulative / whole:>16.0f}")
```

Một lần chạy (phần trăm thay đổi theo máy):

```
function                       calls   own %  with callees %
build_report                       1       0             100
total_for                        700       1              93
<built-in method builtins.sum>     700       1              92
<genexpr>                       3700      91              91
customer_ids                       1       7               7
```

Cách đọc:

1. **Thời gian gộp** (cumulative, cột cuối) tính cả các hàm được gọi bên trong. Đi từ trên xuống: `build_report` 100%, `total_for` 93%. Vậy phần chậm nằm trong `total_for`.
2. **Thời gian riêng** (own, `tottime`) không tính hàm con. `<genexpr>` chiếm 91%: chính biểu thức duyệt `orders`.
3. **Số lần gọi** cho biết vì sao: `total_for` chạy 700 lần, mỗi lần duyệt 3000 đơn. Tổng cộng 2,1 triệu lần xem.
4. `customer_ids` viết vụng (`not in` trên list), nhưng chỉ chiếm 7%. Sửa nó trước là phí công.

Dùng nhanh từ dòng lệnh: `python -m cProfile -s cumulative script.py`.

## So hai đoạn nhỏ bằng `timeit`

`use_timeit.py`:

```python
from timeit import repeat

setup = "numbers = list(range(1000)); wanted = set(numbers)"
for statement in ("999 in numbers", "999 in wanted"):
    best = min(repeat(statement, setup, number=10_000, repeat=5))
    print(f"{statement}: {best / 10_000 * 1e9:.0f} ns")
```

```
999 in numbers: 2324 ns
999 in wanted: 16 ns
```

Lấy `min` của nhiều lần lặp, vì các yếu tố nhiễu chỉ làm chậm thêm, không bao giờ làm nhanh hơn.

## Tìm bộ nhớ bằng `tracemalloc`

`use_tracemalloc.py`:

```python
import tracemalloc


def read_all(count):
    return sum([len(str(n)) for n in range(count)])


def read_one_by_one(count):
    return sum(len(str(n)) for n in range(count))


for function in (read_all, read_one_by_one):
    tracemalloc.start()
    result = function(200_000)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print(f"{function.__name__}: result {result}, peak {'over 1 MB' if peak > 1_000_000 else 'under 10 KB' if peak < 10_000 else peak}")

tracemalloc.start()
kept = [bytes(1000) for _ in range(2000)]
top = tracemalloc.take_snapshot().statistics("lineno")[0]
print("biggest line:", top.traceback[0].lineno, "with", top.count, "blocks")
```

```
read_all: result 1088890, peak over 1 MB
read_one_by_one: result 1088890, peak under 10 KB
biggest line: 20 with 2001 blocks
```

Hai hàm cho cùng kết quả. Một dấu ngoặc vuông làm đỉnh bộ nhớ khác nhau hàng trăm lần. Phần cuối chỉ thẳng ra dòng giữ nhiều nhất.

## Bộ lấy mẫu của Python 3.15

`run_long.py` chạy báo cáo 20 lần để có đủ mẫu:

```bash
uv run --no-project --python 3.15 python -m profiling.sampling run -l 5 run_long.py
```

```
Captured 1280 samples in 1.28 seconds
       nsamples   sample%   tottime (s)    cumul%   cumtime (s)  filename:lineno(function)
      1063/1063      83.4         1.063      83.4         1.063  slow_report.py:15(total_for.<locals>.<genexpr>)
        187/187      14.7         0.187      14.7         0.187  slow_report.py:9(customer_ids)
          14/14       1.1         0.014       1.1         0.014  ~:0(<GC>)
         9/1071       0.7         0.009      84.0         1.071  slow_report.py:15(total_for)
```

Cùng kết luận. Chú ý `customer_ids` chiếm 15%, không phải 7%: `cProfile` cộng phí cho từng lần gọi nên đã thổi phồng `<genexpr>`. Không có cột số lần gọi, vì bộ lấy mẫu không biết.

Nó còn gắn được vào tiến trình đang chạy (`attach <pid>`) và vẽ flame graph (`--flamegraph -o out.html`). Trên bản Python cũ hơn, công cụ ngoài như `py-spy` làm việc tương tự.

## Cùng làm (We Do): đọc một bảng lạ

```
   ncalls  tottime  cumtime  function
        1    0.010   12.000  main
      500    0.050   11.200  load_user
      500   11.100   11.100  {method 'execute' of 'sqlite3.Cursor'}
      500    0.700    0.700  render
```

```
Chỗ chậm nhất là:             ____
Hàm của ta gây ra nó:         ____
Con số tố cáo nguyên nhân:    ____
Tối ưu render 2 lần thì được: ____ giây
```

Đáp án: `execute`; `load_user`; 500 lần gọi, tức truy vấn trong vòng lặp (N+1); chỉ 0,35 giây trên 12. Sửa bằng một truy vấn lấy cả 500 người.

## Tự làm (You Do)

1. Đếm số lần gọi hàm của hai phiên bản báo cáo.
2. Viết `fast_report` duyệt danh sách đúng một lần.
3. Chạy `python -m cProfile -s tottime` trên một script của bạn. Ghi dự đoán trước, rồi so.

Lời giải bài 1 và 2:

`you_do.py`:

```python
import cProfile
import pstats

from slow_report import load_orders


def fast_report(orders):
    """Exercise 2: one pass."""
    totals = {}
    for order in orders:
        totals[order["customer"]] = totals.get(order["customer"], 0) + order["total"]
    return totals


def calls_made(function, *arguments):
    """Exercise 1: how many function calls does this make?"""
    with cProfile.Profile() as profile:
        function(*arguments)
    return pstats.Stats(profile).total_calls


if __name__ == "__main__":
    from slow_report import build_report
    orders = load_orders()
    print("same result:", fast_report(orders) == build_report(orders))
    print("calls:", calls_made(build_report, orders), "before,", calls_made(fast_report, orders), "after")
```

```
same result: True
calls: 5804 before, 3003 after
```

Số lần gọi chỉ giảm khoảng một nửa, trong khi phần duyệt giảm từ 2,1 triệu xuống 3000. Số lần gọi không phải thời gian: vòng lặp chạy bên trong một lần gọi không hiện ra ở cột đó.

# Lỗi hay gặp

## 1. Tin con số tuyệt đối của `cProfile`

`misconception_overhead.py`:

```python
import cProfile
import time


def tiny(n):
    return n + 1


def many_calls():
    for n in range(300_000):
        tiny(n)


def one_loop():
    total = 0
    for n in range(300_000):
        total += n + 1


def seconds(function):
    start = time.perf_counter()
    function()
    return time.perf_counter() - start


for function in (many_calls, one_loop):
    plain = min(seconds(function) for _ in range(3))
    with cProfile.Profile():
        profiled = seconds(function)
    print(f"{function.__name__}: {'much slower' if profiled > 2 * plain else 'about the same'} under cProfile")
```

```
many_calls: much slower under cProfile
one_loop: about the same under cProfile
```

Vì sao: chi phí ghi cộng vào mỗi lần gọi, nên hàm nhỏ gọi nhiều bị nặng nhất. Sửa: dùng `cProfile` để **tìm** chỗ chậm, dùng đồng hồ ngoài để **đo** mức cải thiện.

## 2. Lẫn thời gian đồng hồ với thời gian CPU

`misconception_wall_time.py`:

```python
import time

start_wall, start_cpu = time.perf_counter(), time.process_time()
time.sleep(0.3)
wall, cpu = time.perf_counter() - start_wall, time.process_time() - start_cpu
print("waiting shows up in wall time:", wall >= 0.29)
print("waiting shows up in CPU time: ", cpu >= 0.1)
```

```
waiting shows up in wall time: True
waiting shows up in CPU time:  False
```

Vì sao: lúc chờ mạng, CPU rảnh. Đo bằng CPU thì phần chờ biến mất, bạn kết luận chương trình nhanh trong khi người dùng đợi 3 giây. Sửa: xem cả hai. Thời gian đồng hồ lớn hơn CPU nhiều nghĩa là đang chờ.

## 3. Profile với dữ liệu thử vài dòng

Với 10 đơn hàng, `total_for` tốn gần bằng 0 và phần khởi động đứng đầu bảng. Sửa: dùng dữ liệu có kích thước giống thật.

## 4. Đo một lần rồi kết luận

Lần đầu còn phải nạp module, làm nóng bộ đệm. Sửa: lặp lại, lấy giá trị nhỏ nhất hoặc trung vị, và ghi lại phiên bản Python.

# Tóm tắt

- `timeit` so đoạn nhỏ, `cProfile` tìm hàm, `tracemalloc` tìm bộ nhớ, bộ lấy mẫu cho tiến trình thật.
- Đi theo thời gian gộp để tới đúng nhánh, rồi nhìn thời gian riêng.
- Số lần gọi thường tiết lộ nguyên nhân.
- Công cụ đo cũng làm sai lệch: tìm bằng profiler, chứng minh bằng đồng hồ.

Bài tiếp theo: `064-profiling-case-study`, dùng các công cụ này để tối ưu trọn một chương trình.
