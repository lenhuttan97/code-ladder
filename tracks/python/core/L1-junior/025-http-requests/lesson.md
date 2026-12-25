---
title: "Gọi API qua HTTP bằng httpx"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/016-exceptions
  - tracks/python/core/L1-junior/020-csv-and-json
  - tracks/python/core/L1-junior/023-uv-basics
status: verified
scene3d: null
sources:
  - https://www.python-httpx.org/quickstart/  # get, params, json, raise_for_status, ngoại lệ
  - https://www.python-httpx.org/advanced/timeouts/  # timeout mặc định 5 giây
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status  # nhóm mã trạng thái
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Gửi yêu cầu GET kèm tham số và đọc JSON trả về.
- Đọc mã trạng thái và nói được lỗi do phía nào.
- Đặt timeout cho mọi lời gọi.
- Tách ba tình huống hỏng: không kết nối được, máy chủ báo lỗi, trả về dữ liệu
  lạ.

# Giải thích

Bài 024 đọc dữ liệu từ file có sẵn trên máy. Tỷ giá, thời tiết, đơn hàng thì nằm
trên máy khác và thay đổi liên tục. Chương trình lấy chúng qua **API**: một địa
chỉ mà chương trình khác gọi tới và nhận dữ liệu, thường là JSON.

## 1. Yêu cầu và phản hồi

**HTTP** là cách trình duyệt và chương trình nói chuyện với máy chủ. Mỗi lần gồm
một **yêu cầu** (request) và một **phản hồi** (response).

Một địa chỉ như `http://127.0.0.1:8025/books?author=Lan` gồm: máy chủ
`127.0.0.1:8025`, đường dẫn `/books`, và **tham số** sau dấu `?`. `127.0.0.1` là
chính máy bạn.

`GET` là loại yêu cầu "cho tôi xem", không thay đổi dữ liệu. Bài này chỉ dùng GET.

## 2. Mã trạng thái

| Nhóm | Nghĩa | Ví dụ |
|---|---|---|
| 2xx | thành công | 200 |
| 4xx | yêu cầu sai, lỗi phía mình | 404 không có, 401 chưa đăng nhập |
| 5xx | máy chủ hỏng, lỗi phía họ | 500, 503 |

`httpx` **không** tự báo lỗi khi nhận 404 hay 500: nó vẫn là một phản hồi hợp lệ.
Gọi `response.raise_for_status()` để biến 4xx, 5xx thành ngoại lệ.

## 3. Timeout

**Timeout** là thời gian tối đa chịu chờ. Máy chủ treo mà không có timeout thì
chương trình của bạn cũng treo theo. `httpx` mặc định 5 giây; nên ghi rõ
`timeout=...` theo việc đang làm.

## 4. Ba loại hỏng

- **Không có phản hồi**: mất mạng, sai địa chỉ, quá giờ. Bắt bằng
  `httpx.RequestError` (gồm cả quá giờ, `httpx.TimeoutException`).
- **Có phản hồi nhưng báo lỗi**: `httpx.HTTPStatusError`, do
  `raise_for_status()` tạo ra.
- **Có phản hồi 200 nhưng nội dung không phải JSON**: `response.json()` báo
  `JSONDecodeError`, một loại `ValueError`.

## Dễ nhầm

- Tìm không ra cuốn nào thì API này trả `200` với `books` rỗng, không phải `404`: địa
  chỉ có thật, chỉ là không có gì khớp. Chỗ gọi tự kiểm list rỗng.
- Máy chủ chưa bật thì lỗi hiện gần như ngay, không chờ hết timeout: đó là
  `httpx.ConnectError`, cũng thuộc `httpx.RequestError`.

# Ví dụ

Để kết quả lần nào cũng giống nhau, ta gọi một API nhỏ chạy ngay trên máy:
`code/fake_api.py`. Bạn không cần hiểu code của nó. Chuẩn bị một dự án uv:

```bash
uv init --no-package books-client
cd books-client
uv add httpx
```

Chép `fake_api.py` vào đó, mở một terminal riêng chạy `python3 fake_api.py` và để
nguyên. `bash code/run.sh` tự bật và tắt máy chủ này (lần đầu cần mạng để tải
`httpx`).

## Ví dụ mẫu (I Do): `search_books.py`

```python
import httpx

BASE_URL = "http://127.0.0.1:8025"


def search_books(author):
    response = httpx.get(f"{BASE_URL}/books", params={"author": author}, timeout=2)
    response.raise_for_status()
    return response.json()["books"]


books = search_books("Lan")
print("Số sách:", len(books))
for book in books:
    print(f"- {book['title']} ({book['year']})")
```

Chạy `uv run search_books.py`:

```text
Số sách: 2
- Học Python (2024)
- Học SQL (2025)
```

Vì sao viết thế này?

- `params` nhận dict và tự mã hóa ký tự đặc biệt. Tự ghép
  `f"...?author={author}"` sẽ hỏng khi tên có dấu `&` hay `#`.
- `raise_for_status()` đứng **trước** `json()`: phải chắc là thành công rồi mới
  đọc nội dung.
- Hàm trả về list sách chứ không trả về `response`. Phần còn lại của chương trình
  không cần biết dữ liệu đến qua HTTP.
- `BASE_URL` để riêng vì khi chạy thật địa chỉ sẽ khác.

## Cùng làm (We Do): `we_do_safe_get.py`

Yêu cầu: viết `describe_book(book_id)` trả về một câu cho người dùng trong mọi
trường hợp: có sách, không có sách, máy chủ quá chậm.

Điền các chỗ trống. Gợi ý: xem mục 4. Loại nào chỉ xuất hiện khi có
`raise_for_status()`?

```python
import httpx

BASE_URL = "http://127.0.0.1:8025"


def describe_book(book_id):
    try:
        response = httpx.get(f"{BASE_URL}/books/{book_id}", ____)
        ____
    except httpx.____ as error:
        return f"Máy chủ báo lỗi {error.response.status_code}"
    except httpx.____:
        return "Không kết nối được, thử lại sau"
    return response.json()["title"]


for book_id in ["1", "99", "slow"]:
    print(describe_book(book_id))
```

Đáp án (`we_do_safe_get.py`):

```python
import httpx

BASE_URL = "http://127.0.0.1:8025"


def describe_book(book_id):
    try:
        response = httpx.get(f"{BASE_URL}/books/{book_id}", timeout=0.5)
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        return f"Máy chủ báo lỗi {error.response.status_code}"
    except httpx.RequestError:
        return "Không kết nối được, thử lại sau"
    return response.json()["title"]


for book_id in ["1", "99", "slow"]:
    print(describe_book(book_id))
```

Kết quả:

```text
Học Python
Máy chủ báo lỗi 404
Không kết nối được, thử lại sau
```

`/books/slow` mất 2 giây mới trả lời, vượt 0,5 giây nên bị cắt. Hai loại lỗi được
báo khác nhau vì cách xử lý khác nhau: quá giờ thì thử lại có thể được, còn 404 thì
gọi lại bao nhiêu lần vẫn không có.

## Tự làm (You Do)

1. **`you_do_1_status.py`** — in mã trạng thái của `/books/1`, `/books/99` và
   `/broken` mà không gây ngoại lệ. Kết quả: `200`, `404`, `500`.
2. **`you_do_2_newest.py`** — gọi `/books` không có tham số để lấy mọi sách, in
   tên cuốn mới nhất. Kết quả: `Học Redis`.
3. **`you_do_3_retry.py`** — viết `get_with_retry(url, attempts)` thử lại khi gặp
   lỗi 5xx, tối đa `attempts` lần; lỗi 4xx thì báo ngay, không thử lại. Gọi
   `/flaky` (hai lần đầu báo 503, lần thứ ba thành công) với 3 lần thử. In mỗi lần
   hỏng. Kết quả: `Lần 1: 503`, `Lần 2: 503`, `ok`.
4. Gọi một API thật trên Internet: `https://api.github.com/repos/python/cpython`,
   in `full_name` và `language`. Số liệu thay đổi theo thời gian nên bài này không
   có trong `run.sh`.

# Lỗi hay gặp

## 1. Đọc JSON mà không kiểm tra trạng thái

Sai (`broken_no_status_check.py`):

```python
import httpx

response = httpx.get("http://127.0.0.1:8025/books/99", timeout=2)
print(response.json()["title"])
```

Lỗi thật:

```text
KeyError: 'title'
```

Vì sao: máy chủ trả về 404 kèm `{"error": "không có sách"}`. `httpx` không coi đó
là ngoại lệ nên chương trình đi tiếp và hỏng ở dòng sau, thông báo không nhắc gì
tới 404. Cách sửa: thêm `response.raise_for_status()` ngay sau lời gọi.

## 2. Nội dung không phải JSON

Sai (`broken_not_json.py`):

```python
import httpx

response = httpx.get("http://127.0.0.1:8025/page", timeout=2)
print(response.json())
```

Lỗi thật:

```text
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Vì sao: địa chỉ này trả về một trang HTML. Hay gặp khi gõ nhầm địa chỉ trang web
thay cho địa chỉ API. Cách sửa: in `response.text` để xem thật sự nhận được gì.

## 3. Thiếu `http://` trong địa chỉ

Sai (`broken_no_protocol.py`):

```python
import httpx

httpx.get("127.0.0.1:8025/books", timeout=2)
```

Lỗi thật:

```text
httpx.UnsupportedProtocol: Request URL is missing an 'http://' or 'https://' protocol.
```

Vì sao: trình duyệt tự thêm `http://` hoặc `https://`, còn thư viện thì không.
Cách sửa: ghi đủ. Với API trên Internet luôn dùng `https://`, vì `http://` gửi dữ
liệu không mã hóa.

# Tóm tắt

- `httpx.get(url, params=..., timeout=...)`, rồi `raise_for_status()`, rồi
  `json()`.
- 4xx là yêu cầu sai, 5xx là máy chủ hỏng; `httpx` không tự báo lỗi cho cả hai.
- `RequestError`: không có phản hồi. `HTTPStatusError`: phản hồi báo lỗi.
- Chỉ thử lại với lỗi tạm thời, và luôn có giới hạn số lần.

Bài tiếp theo: `026-debugging` — lần ra nguyên nhân khi chương trình chạy sai.
