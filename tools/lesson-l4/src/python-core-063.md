title: "Công cụ profile: hỏi chương trình xem nó tốn thời gian ở đâu"
+ https://docs.python.org/3/library/timeit.html
+ https://docs.python.org/3/library/tracemalloc.html
+ https://docs.python.org/3/library/profiling.sampling.html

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

@@code slow_report.py

Trước khi đo, hãy đoán: `customer_ids` hay `total_for` tốn hơn?

@@code use_cprofile.py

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

@@code use_timeit.py

```
999 in numbers: 2324 ns
999 in wanted: 16 ns
```

Lấy `min` của nhiều lần lặp, vì các yếu tố nhiễu chỉ làm chậm thêm, không bao giờ làm nhanh hơn.

## Tìm bộ nhớ bằng `tracemalloc`

@@code use_tracemalloc.py

@@out use_tracemalloc.py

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

@@code you_do.py

@@out you_do.py

Số lần gọi chỉ giảm khoảng một nửa, trong khi phần duyệt giảm từ 2,1 triệu xuống 3000. Số lần gọi không phải thời gian: vòng lặp chạy bên trong một lần gọi không hiện ra ở cột đó.

# Lỗi hay gặp

## 1. Tin con số tuyệt đối của `cProfile`

@@code misconception_overhead.py

@@out misconception_overhead.py

Vì sao: chi phí ghi cộng vào mỗi lần gọi, nên hàm nhỏ gọi nhiều bị nặng nhất. Sửa: dùng `cProfile` để **tìm** chỗ chậm, dùng đồng hồ ngoài để **đo** mức cải thiện.

## 2. Lẫn thời gian đồng hồ với thời gian CPU

@@code misconception_wall_time.py

@@out misconception_wall_time.py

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
=====QUIZ
# Quiz: Công cụ profile

Trả lời mà không mở lại bài.

1. Ghép công cụ với câu hỏi: "dòng nào giữ nhiều bộ nhớ", "hàm nào chậm", "hai cách viết này cái nào nhanh", "tiến trình đang chạy ở máy chủ kẹt ở đâu".
2. `tottime` khác `cumtime` thế nào? Hàm `main` thường có cột nào lớn, cột nào nhỏ?
3. Hàm được gọi 10 000 lần, mỗi lần chạy một truy vấn SQL. Profile gợi ý lỗi gì?
4. Vì sao `cProfile` làm hàm nhỏ trông chậm hơn thực tế?
5. Bộ lấy mẫu không cho biết điều gì mà `cProfile` cho biết? Đổi lại được gì?
6. Thời gian đồng hồ 3 s, thời gian CPU 0,1 s. Chương trình đang làm gì? Bạn tìm ở đâu?
7. Vì sao lấy giá trị nhỏ nhất khi dùng `timeit`?
8. Hàm chiếm 5% thời gian. Làm nó nhanh gấp 100 lần thì chương trình nhanh hơn khoảng bao nhiêu?

<details><summary>Đáp án gợi ý</summary>

1. `tracemalloc`; `cProfile`; `timeit`; bộ lấy mẫu (`profiling.sampling` từ 3.15, hoặc `py-spy`).
2. `tottime` chỉ tính trong hàm đó, `cumtime` gồm cả hàm con. `main`: `cumtime` lớn, `tottime` nhỏ.
3. Truy vấn trong vòng lặp (N+1). Gộp thành một truy vấn.
4. Chi phí ghi được cộng vào mỗi lần gọi, chiếm tỷ lệ lớn khi bản thân hàm rất ngắn.
5. Số lần gọi chính xác. Đổi lại gần như không làm chậm và gắn được vào tiến trình thật.
6. Đang chờ: mạng, đĩa, cơ sở dữ liệu, khóa. Sai thường gặp: đi tối ưu phần tính toán.
7. Nhiễu chỉ làm chậm thêm, nên giá trị nhỏ nhất gần chi phí thật nhất.
8. Khoảng 5%.

</details>
