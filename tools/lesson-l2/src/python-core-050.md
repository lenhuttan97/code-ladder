title: Mini-project: gọi 20 tác vụ song song, có giới hạn và thử lại
+ https://docs.python.org/3/library/asyncio-sync.html#semaphore

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy nhiều tác vụ chờ I/O cùng lúc và đo thời gian so với chạy lần lượt.
2. Giới hạn số tác vụ đồng thời bằng `Semaphore`.
3. Ghép giới hạn thời gian và thử lại, mà không để một lỗi làm mất mọi kết quả.
4. Test code bất đồng bộ bằng một API giả, không cần mạng.

# Giải thích

Bài 049 có `gather`, `timeout` và `retry` riêng lẻ. Dự án này ghép chúng thành một công cụ dùng được.

Yêu cầu:

1. Lấy dữ liệu từ 20 trang; mỗi lời gọi chủ yếu là chờ.
2. Không quá `limit` lời gọi cùng lúc.
3. Trang nào quá chậm hoặc lỗi mạng thì thử lại vài lần, chờ lâu dần.
4. Trang hỏng hẳn thì ghi nhận lỗi; các trang khác vẫn có kết quả.

## Vì sao phải giới hạn?

`gather` với 10 000 lời gọi sẽ mở 10 000 kết nối gần như cùng lúc. Máy bạn hết cổng hoặc bộ nhớ, còn máy chủ bên kia sẽ chặn bạn. **Semaphore** giống bãi xe có `limit` chỗ: vào thì lấy một vé, hết vé thì đợi, ra thì
trả vé.

## Lỗi nào nên thử lại?

Chỉ thử lại lỗi **tạm thời**: mất kết nối, quá thời gian. Lỗi lập trình (`AttributeError`, `TypeError`) thử lại bao nhiêu lần cũng vậy, nên phải để nó nổi lên ngay. Với API thật còn một điều nữa: chỉ thử lại thao tác gọi hai lần không
gây hại. Gửi lại lệnh "trừ tiền" có thể trừ hai lần.

# Ví dụ

## Ví dụ mẫu (I Do)

### API giả

`fake_api.py` thay cho mạng thật. Nó chờ, cố tình lỗi ở vài trang, và **đếm** số lời gọi đang chạy:

@@code fake_api.py

Nhờ con số `busiest`, test chứng minh được giới hạn có tác dụng, thay vì chỉ tin là có.

### Công cụ chính

`fetcher.py`:

@@code fetcher.py

Lý do của từng quyết định:

- Hàm gọi mạng (`call`) được **đưa vào** qua constructor. Chương trình thật đưa hàm dùng `httpx`, test đưa API giả.
- `Result` chứa giá trị **hoặc** lỗi, nên một trang hỏng không ném lỗi ra khỏi `gather`.
- `async with self._slots, asyncio.timeout(...)`: chờ vé trước, bấm giờ sau. Đảo thứ tự thì thời gian xếp hàng cũng bị tính, và tác vụ cuối hàng hết giờ dù API không chậm.
- Lúc chờ để thử lại, vé đã được trả, nên tác vụ khác dùng được chỗ đó.
- Chờ tăng gấp đôi (`delay`, `2·delay`, `4·delay`) cho máy chủ thời gian hồi phục.

### Đo

@@code demo.py

Kết quả của `demo.py` (thời gian có thể lệch chút ít tùy máy):

@@out demo.py

20 trang, mỗi trang 0,1 giây: lần lượt mất khoảng 2 giây, cùng lúc chỉ khoảng 0,1 giây. Trang `page-3` hỏng cả ba lần và được báo riêng; `page-7` lỗi một lần rồi thành công.

## Cùng làm (We Do): test giới hạn

```python
async def test_never_exceeds_the_limit(self):
    api = FakeApi(seconds=0.005)
    await Fetcher(api.get, ____).fetch_all([str(n) for n in range(12)])
    self.assertEqual(____, 3)
```

Gợi ý: con số nào của API giả ghi lại lúc đông nhất? Vì sao kiểm tra **bằng** 3 tốt hơn kiểm tra **không quá** 3?

Đáp án nằm trong `test_fetcher.py`. Kiểm tra "không quá 3" vẫn qua khi code chạy lần lượt từng cái, tức là không bắt được lỗi mất song song.

@@code test_fetcher.py

## Tự làm (You Do)

1. Dự đoán thời gian của 20 trang với `limit=5`, mỗi trang 0,1 giây. Sửa `demo.py` để kiểm tra.
2. In tiến độ `7/20` mỗi khi có một trang xong. Gợi ý: `asyncio.as_completed`, hoặc một hàm `on_done` truyền vào.
3. Thêm một chút ngẫu nhiên vào thời gian chờ thử lại (jitter). Nó giúp gì khi 1000 máy cùng mất kết nối một lúc?
4. Thay API giả bằng `httpx.AsyncClient` và gọi một API công khai. Phần nào của `Fetcher` phải sửa?

Gợi ý đáp án: (1) 20 trang chia 5 thành 4 lượt, khoảng 0,4 giây. (3) Không có jitter thì cả 1000 máy thử lại đúng cùng lúc và làm sập máy chủ lần nữa. (4) Không phải sửa gì, miễn là hàm đưa vào đổi lỗi mạng của `httpx` thành
`ConnectionError`, hoặc danh sách lỗi được thử lại cũng được truyền vào.

# Lỗi hay gặp

1. **`gather` không giới hạn.** Chạy tốt với 20 trang, sập với 20 000. `busiest` khi đó bằng số trang.
2. **Bắt `Exception` để thử lại.** Lỗi gõ nhầm tên thuộc tính bị thử lại ba lần rồi biến thành "trang hỏng". `test_bugs_are_not_hidden` chặn việc này.
3. **Bấm giờ trước khi có vé.** Tải càng nhiều thì càng nhiều tác vụ hết giờ trong lúc xếp hàng.
4. **Tăng tốc bài toán tính toán bằng `asyncio`.** Nếu `call` tính toán thay vì chờ, `gather` không nhanh hơn chút nào (bài 049).

# Tóm tắt

- Chạy cùng lúc thì tổng thời gian gần bằng tác vụ chậm nhất chia theo lượt, không phải tổng tất cả.
- `Semaphore` giới hạn số tác vụ đồng thời.
- Chỉ thử lại lỗi tạm thời, chờ lâu dần, và có số lần tối đa.
- Trả về kết quả hoặc lỗi cho từng tác vụ, để một lỗi không làm mất phần còn lại.
- API giả có bộ đếm giúp test được cả tính song song.

Bài tiếp theo: `051-project-layout` (bậc L3), sắp xếp một project lớn thành `src/`, `tests/` và cấu hình.
=====QUIZ
# Quiz: Gọi song song

Trả lời mà không mở lại bài.

1. 30 lời gọi, mỗi lời 0,1 giây, `limit=10`. Ước lượng tổng thời gian.
2. Semaphore làm gì khi mọi vé đã được lấy?
3. Vì sao phải lấy vé **trước** khi bấm giờ?
4. Lỗi nào nên thử lại: `TimeoutError`, `KeyError`, `ConnectionError`? Vì sao?
5. "Trừ 100 000 đồng của khách" bị quá thời gian. Có nên tự động gọi lại không?
6. `_fetch` trả về `Result` có lỗi thay vì ném lỗi. Điều này giúp gì cho `gather`?
7. Test chỉ kiểm tra `busiest <= 3`. Nó bỏ sót lỗi nào?
8. Vì sao thời gian chờ giữa các lần thử nên tăng dần?

<details><summary>Đáp án gợi ý</summary>

1. 3 lượt, khoảng 0,3 giây.
2. Bắt tác vụ mới đợi tới khi có tác vụ trả vé; event loop vẫn chạy việc khác.
3. Nếu không, thời gian xếp hàng bị tính vào giới hạn, và tác vụ hết giờ dù API không chậm.
4. `TimeoutError` và `ConnectionError`: tạm thời. `KeyError` là lỗi trong code, thử lại vẫn vậy.
5. Không, trừ khi thao tác có mã chống trùng: lần đầu có thể đã trừ rồi.
6. Một trang hỏng không làm mất kết quả của các trang khác.
7. Code vô tình chạy lần lượt (`busiest` bằng 1) vẫn qua test.
8. Cho máy chủ thời gian hồi phục, tránh dồn thêm tải lúc nó đang yếu.

</details>
