title: async def hay def: đừng chặn vòng lặp sự kiện
+ https://fastapi.tiangolo.com/tutorial/background-tasks/

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn `async def` hay `def` cho từng endpoint, và giải thích lựa chọn.
2. Nhận ra endpoint chặn cả máy chủ bằng cách đo.
3. Gọi nhiều dịch vụ cùng lúc trong một request, có giới hạn thời gian.
4. Gọi một hàm chặn từ bên trong `async def` một cách an toàn.

# Giải thích

`python/core#049` cho thấy một hàm chặn làm đứng mọi coroutine. Trong máy chủ web, "mọi coroutine" là **mọi khách hàng**.

FastAPI xử lý hai loại endpoint khác nhau:

- **`async def`**: chạy thẳng trên vòng lặp sự kiện. Rất nhẹ, nhưng bên trong không được có gì chặn.
- **`def`**: chạy trong một **nhóm luồng** riêng. Chặn cũng không sao, vì chỉ luồng đó đứng. Nhóm có số luồng giới hạn (mặc định 40).

## Quy tắc chọn

| Bên trong endpoint | Viết |
|---|---|
| gọi thư viện có `await` (`httpx.AsyncClient`, `asyncpg`) | `async def` |
| gọi thư viện thường (`requests`, SQLAlchemy đồng bộ, đọc file lớn) | `def` |
| không chờ gì, tính rất nhanh | cách nào cũng được |
| tính toán nặng vài giây | không làm trong request; đưa vào hàng đợi |

**Không chắc thì viết `def`.** Sai theo hướng đó chỉ chậm hơn chút; sai theo hướng kia thì sập cả máy chủ.

# Ví dụ

## Ví dụ mẫu (I Do): đo bốn endpoint

`app.py`, mỗi endpoint chờ 0,2 giây:

@@code app.py

`demo.py` gửi 5 request **cùng lúc** tới từng endpoint:

@@code demo.py

@@out demo.py

`/async-bad` xếp hàng: 5 × 0,2 = 1 giây. Với 100 khách là 20 giây. Code trông hiện đại nhất lại chậm nhất, vì `time.sleep` chiếm vòng lặp. Trong thực tế, `time.sleep` thường là `requests.get` hoặc một câu truy vấn đồng bộ.

`/async-with-thread` là lối thoát khi bạn buộc phải ở trong `async def`: `asyncio.to_thread` đẩy phần chặn sang luồng khác.

## Cùng làm (We Do): trang tổng quan

Trang cần thời tiết, tin tức và chứng khoán. Một dịch vụ hỏng thì phần đó là `null`, không làm hỏng cả trang:

```python
async def with_fallback(call, seconds):
    try:
        async with asyncio.____(seconds):
            return ____ call
    except (TimeoutError, ConnectionError):
        return ____


values = await asyncio.____(*(with_fallback(fetch(name), 0.1) for name in names))
```

Gợi ý: ba lời gọi độc lập. Tổng thời gian nên gần bằng cái nào?

Đáp án (`dashboard.py`): `timeout`, `await`, `None`, `gather`.

@@code dashboard.py

## Tự làm (You Do)

1. Viết test chứng minh ba lời gọi chạy cùng lúc, và test cho dịch vụ chậm hoặc hỏng.
2. Thay `fetch_from_network` bằng `httpx.AsyncClient`. Tạo client ở đâu để dùng lại kết nối: trong endpoint hay trong `lifespan`?
3. Gửi email xác nhận **sau khi** đã trả lời khách, bằng `BackgroundTasks`. Máy chủ tắt giữa chừng thì email đó ra sao?

Lời giải bài 1 (`test_dashboard.py`):

@@code test_dashboard.py

Bài 2: trong `lifespan`; tạo mới mỗi request là mở kết nối lại từ đầu. Bài 3: mất, vì nó chỉ nằm trong bộ nhớ. Việc không được phép mất thì dùng hàng đợi (`queue/core`).

# Lỗi hay gặp

1. **`async def` với thư viện đồng bộ.** Lỗi hay gặp nhất và không có cảnh báo nào. Test một người dùng vẫn thấy bình thường.
2. **Đổi mọi endpoint sang `async def` "cho nhanh".** Không có `await` bên trong thì không nhanh hơn chút nào.
3. **Dependency cũng theo quy tắc này.** `async def get_db()` mà bên trong mở kết nối đồng bộ thì cũng chặn.
4. **Quên `await`.** Endpoint trả về lỗi 500, vì FastAPI không biến được coroutine thành JSON.
5. **Hết luồng.** 40 endpoint `def` đang chờ một dịch vụ treo thì người thứ 41 phải đợi. Luôn đặt thời gian chờ cho lời gọi ra ngoài.

# Tóm tắt

- `async def` khi có `await` thật; còn lại dùng `def`.
- Một dòng chặn trong `async def` làm đứng mọi khách.
- `asyncio.to_thread` cho phần chặn nằm trong code bất đồng bộ.
- Lời gọi độc lập thì `gather`, luôn có giới hạn thời gian.
- Đo bằng nhiều request cùng lúc.

Bài tiếp theo: `015-settings`, đọc cấu hình và bí mật từ môi trường.
=====QUIZ
# Quiz: Endpoint bất đồng bộ

Trả lời mà không mở lại bài.

1. FastAPI chạy endpoint `def` và `async def` ở đâu?
2. Chọn `def` hay `async def`: (a) `requests.get`; (b) `await client.get`; (c) SQLAlchemy đồng bộ; (d) trả về một hằng số.
3. Endpoint `async def` gọi `time.sleep(1)`. 10 người vào cùng lúc thì người cuối chờ bao lâu?
4. Vì sao test với một request không phát hiện được lỗi ở câu 3?
5. Bạn đang ở trong `async def` và phải gọi một thư viện chặn. Viết thế nào?
6. Vì sao phải đặt giới hạn thời gian cho lời gọi ra ngoài, kể cả trong endpoint `def`?
7. `BackgroundTasks` hợp với việc nào: ghi thống kê lượt xem, hay trừ tiền?
8. Nén ảnh mất 5 giây CPU. Đặt trong `async def` hay `def` có giải quyết được không?

<details><summary>Đáp án gợi ý</summary>

1. `def` trong nhóm luồng; `async def` trên vòng lặp sự kiện.
2. (a) `def`; (b) `async def`; (c) `def`; (d) cách nào cũng được.
3. Khoảng 10 giây.
4. Không có ai khác để bị chặn.
5. `await asyncio.to_thread(ham, tham_so)`.
6. Luồng có hạn; dịch vụ treo sẽ chiếm hết chúng.
7. Ghi thống kê. Trừ tiền không được phép mất.
8. Không hẳn: `def` không chặn vòng lặp nhưng vẫn tranh CPU với mọi request. Đưa sang tiến trình khác qua hàng đợi.

</details>
