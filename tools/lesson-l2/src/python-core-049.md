title: async/await cơ bản: làm việc khác trong lúc chờ
+ https://docs.python.org/3/library/asyncio-dev.html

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

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

Nhìn thứ tự `start` và `done`: trong `together`, B bắt đầu trước khi A xong. Kết quả của `gather` luôn theo **thứ tự truyền vào**, không theo thứ tự hoàn thành.

### Gọi coroutine chưa chạy gì cả

@@code coroutine_object.py

Kết quả của `coroutine_object.py`:

@@out coroutine_object.py

### Lỗi và giới hạn thời gian

@@code errors.py

Kết quả của `errors.py`:

@@out errors.py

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

@@code we_do.py

@@out we_do.py

Tổng thời gian gần bằng cửa hàng **chậm nhất**, 0,03 giây, không phải tổng ba số.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `with_default(awaitable, seconds, default)`: trả về `default` nếu chờ quá lâu.
2. `retry(make_call, times)`: thử lại khi `ConnectionError`, mỗi lần chờ lâu gấp đôi. Vì sao phải nhận một **hàm** thay vì một coroutine?
3. `run_blocking(function, *args)`: gọi một hàm chặn mà không làm đứng event loop.

@@code you_do.py

Bài 2: một đối tượng coroutine chỉ chạy được **một lần**, nên mỗi lần thử phải tạo cái mới. `IsolatedAsyncioTestCase` của `unittest` cho phép viết test bằng `async def`.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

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
=====QUIZ
# Quiz: async/await

Trả lời mà không mở lại bài.

1. Vì sao một luồng duy nhất có thể chờ 100 lời gọi mạng cùng lúc?
2. Gọi `fetch()` (là `async def`) mà không `await` thì được gì? Việc tải có xảy ra không?
3. Ba việc mất 1, 2 và 3 giây. Tổng thời gian khi `await` lần lượt, và khi dùng `gather`?
4. `gather(a(), b())` với `b` xong trước. Kết quả của `b` nằm ở vị trí nào?
5. Khi một việc lỗi, `gather(return_exceptions=True)` và `TaskGroup` hành xử khác nhau thế nào?
6. Một coroutine gọi `time.sleep(5)`. Các coroutine khác ra sao trong 5 giây đó?
7. Tìm lỗi về hiệu năng:

   ```python
   results = []
   for url in urls:
       results.append(await fetch(url))
   ```

8. Chọn `asyncio`, thread hay process: (a) nén 50 video; (b) gọi 200 API bằng thư viện `async`; (c) gọi 10 API bằng thư viện chỉ có hàm thường.

<details><summary>Đáp án gợi ý</summary>

1. Phần lớn thời gian là chờ. Khi một việc `await`, event loop cho việc khác chạy.
2. Một đối tượng coroutine; không, kèm cảnh báo `never awaited`.
3. 6 giây; khoảng 3 giây.
4. Vị trí thứ hai: theo thứ tự truyền vào.
5. `gather` đợi hết và trả lỗi lẫn trong kết quả; `TaskGroup` hủy các việc còn lại rồi ném `ExceptionGroup`.
6. Đứng im, vì luồng duy nhất bị giữ.
7. Chạy lần lượt. `results = await asyncio.gather(*(fetch(url) for url in urls))`.
8. (a) process; (b) `asyncio`; (c) thread.

</details>
