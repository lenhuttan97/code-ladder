---
title: "Đọc ảnh và tài liệu bằng mô hình đa phương thức"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L1-junior/017-structured-output
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/vision  # khối image, định dạng, giới hạn, token theo ô 28x28, hạn chế khi đọc ảnh (xem ngày 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/pdf-support  # khối document, giới hạn trang, mỗi trang được đọc cả chữ lẫn ảnh (xem ngày 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/structured-outputs  # kết hợp ảnh với đầu ra theo schema
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gửi ảnh và PDF cho mô hình bằng khối nội dung đúng dạng.
2. Ước lượng số token của một ảnh.
3. Lấy dữ liệu từ hóa đơn thành đối tượng có kiểu.
4. Kiểm tra kết quả bằng code và biết khi nào phải cho người xem.

# Giải thích

Bài 017 lấy JSON từ một đoạn chữ. Ảnh chụp hóa đơn hay file PDF cũng làm được như vậy với mô hình **đa phương thức** (multimodal): mô hình nhận cả chữ lẫn hình.

## 1. Khối nội dung

`content` của một tin nhắn có thể là danh sách khối. Ảnh là khối `image`, PDF là khối `document`; dữ liệu đi theo dạng base64, URL, hoặc `file_id` của Files API. Tài liệu khuyên đặt ảnh **trước** câu hỏi.

## 2. Ảnh tốn token

Mô hình chia ảnh thành ô 28×28 pixel, mỗi ô là một token: `ceil(rộng/28) × ceil(cao/28)`. Ảnh quá lớn bị thu nhỏ trước khi đọc. Các mô hình từ Claude 4.7 có mức độ phân giải cao (cạnh dài tối đa 2576 px, 4784 token); các mô hình còn lại dùng mức chuẩn (1568 px, 1568 token).

Vài giới hạn của Claude API (xem lại trang tài liệu trước khi dùng): ảnh JPEG, PNG, GIF hoặc WebP; mỗi ảnh tối đa 10 MB tính sau khi mã hóa base64; tối đa 8000×8000 px.

## 3. PDF

Mỗi trang PDF được trích chữ **và** dựng thành ảnh, nên tốn cả hai loại token. PDF không được đặt mật khẩu, và có giới hạn số trang trong một request.

## 4. Đọc được không có nghĩa là đúng

Tài liệu liệt kê các hạn chế: ảnh mờ, xoay, hoặc rất nhỏ dễ bị đọc sai; đếm vật thể chỉ gần đúng. Một chữ số đọc nhầm trên hóa đơn là sai tiền. Vì vậy kết quả cần được kiểm tra.

# Ví dụ

Cài `pip install -r requirements.txt` rồi `bash run.sh`. **Mọi câu trả lời trong bài đến từ server giả** `fake_claude.py`: nó không nhìn ảnh. Bài cho thấy code gửi gì và xử lý câu trả lời ra sao, không cho thấy mô hình đọc giỏi tới đâu. Muốn thử thật, bỏ `base_url` và đặt biến môi trường `ANTHROPIC_API_KEY`; việc đó tính tiền.

Ảnh hóa đơn mẫu do `make_samples.py` tự vẽ bằng thư viện chuẩn (chữ in hoa, không dấu), nên bài không kèm file nhị phân.

## Ví dụ mẫu (I Do): hóa đơn thành dữ liệu

Khối ảnh:

`blocks.py`:

```python
def media_type(data):
    """Read the type from the first bytes; a file name can lie."""
    for start, name in IMAGE_TYPES.items():
        if data.startswith(start):
            return name
    raise ValueError("not a PNG, JPEG, GIF or WebP image")


def image_block(data):
    source = {"type": "base64", "media_type": media_type(data), "data": base64.standard_b64encode(data).decode()}
    return {"type": "image", "source": source}


def visual_tokens(width, height):
    """One token per 28x28 patch, for an image small enough not to be downscaled."""
    return math.ceil(width / 28) * math.ceil(height / 28)
```

Loại ảnh đọc từ mấy byte đầu, không từ tên file.

`demo_request.py`:

```python
from blocks import image_block, png_size, visual_tokens
from make_samples import receipt_png

image = receipt_png()
width, height = png_size(image)
block = image_block(image)
print(f"image: {width}x{height} px, about {visual_tokens(width, height)} visual tokens")
print("block:", block["type"], block["source"]["type"], block["source"]["media_type"])
print("data starts with:", block["source"]["data"][:12])
for size in ((200, 200), (1000, 1000), (1920, 1080)):
    print(f"{size[0]}x{size[1]}: {visual_tokens(*size)} tokens")
```

```
image: 360x318 px, about 156 visual tokens
block: image base64 image/png
data starts with: iVBORw0KGgoA
200x200: 64 tokens
1000x1000: 1296 tokens
1920x1080: 2691 tokens
```

Hình dạng muốn nhận, request và phần kiểm tra:

`receipt.py`:

```python
# module: the expected shape of a receipt, the request, and checks done by code
import anthropic
from pydantic import BaseModel

from blocks import image_block

MODEL = "claude-haiku-5-5"
PROMPT = "Đọc hóa đơn trong ảnh. Chỉ ghi những gì nhìn thấy; chỗ không đọc được thì để null."


class Item(BaseModel):
    name: str
    quantity: int
    amount: int | None  # line total as printed, in VND


class Receipt(BaseModel):
    shop: str | None
    items: list[Item]
    total: int | None


def read_receipt(client: anthropic.Anthropic, image: bytes) -> Receipt:
    response = client.messages.parse(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": [image_block(image), {"type": "text", "text": PROMPT}]}],
        output_format=Receipt,
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"unusable answer: {response.stop_reason}")
    return response.parsed_output


def problems(receipt: Receipt) -> list[str]:
    """Reasons to send this receipt to a person. An empty list does not prove it is right."""
    found = []
    if not receipt.items:
        found.append("no items")
    if receipt.total is None:
        found.append("total not read")
    if any(item.amount is None for item in receipt.items):
        found.append("an amount was not read")
    elif receipt.total is not None:
        added = sum(item.amount for item in receipt.items)
        if added != receipt.total:
            found.append(f"items add up to {added}, total says {receipt.total}")
    if any(item.quantity <= 0 for item in receipt.items):
        found.append("quantity must be positive")
    return found
```

Ba quyết định trong đó:

- Mọi trường có thể không đọc được đều cho phép `null`. Bắt buộc phải có số thì mô hình sẽ bịa một số.
- `stop_reason` khác `end_turn` thì không dùng kết quả.
- `problems` kiểm bằng phép cộng, thứ code làm chắc hơn mô hình.

`demo_extract.py`:

```python
import json

import anthropic

from fake_claude import FakeClaude
from make_samples import receipt_png
from receipt import problems, read_receipt

GOOD = {
    "shop": "MINI MART",
    "items": [
        {"name": "BREAD", "quantity": 2, "amount": 30000},
        {"name": "MILK", "quantity": 1, "amount": 25000},
        {"name": "APPLE", "quantity": 3, "amount": 45000},
    ],
    "total": 100000,
}
# scripted mistake: one digit of the milk line read wrongly
MISREAD = json.loads(json.dumps(GOOD).replace("25000", "28000"))

with FakeClaude([json.dumps(GOOD), json.dumps(MISREAD)]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for name in ("first", "second"):
        receipt = read_receipt(client, receipt_png())
        found = problems(receipt)
        print(f"{name}: total {receipt.total}, {'accept' if not found else 'review: ' + '; '.join(found)}")
    content = fake.requests[0]["body"]["messages"][0]["content"]
    print("content order:", [block["type"] for block in content])
```

```
first: total 100000, accept
second: total 100000, review: items add up to 103000, total says 100000
content order: ['image', 'text']
```

Câu trả lời thứ hai được viết sẵn với một chữ số sai (25000 thành 28000). Nó đúng schema, nhưng phép cộng không khớp nên bị chuyển cho người.

## Gửi PDF

`demo_pdf.py`:

```python
import anthropic

from blocks import pdf_block
from fake_claude import FakeClaude, message, text
from make_samples import invoice_pdf

with FakeClaude([message(text("Tổng cộng: "), text("100000"))]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=300,
        messages=[{"role": "user", "content": [pdf_block(invoice_pdf()), {"type": "text", "text": "Tổng cộng bao nhiêu?"}]}],
    )
    print("".join(block.text for block in response.content if block.type == "text"))
    sent = fake.requests[0]["body"]["messages"][0]["content"][0]
    print("sent:", sent["type"], sent["source"]["media_type"])
```

```
Tổng cộng: 100000
sent: document application/pdf
```

Chú ý cách lấy chữ: nối **mọi** khối `text`, không lấy `content[0]`. Ở đây câu trả lời nằm trong hai khối.

## Cùng làm (We Do): hai ảnh trong một request

So hóa đơn chụp được với đơn đặt hàng cũng chụp. Điền chỗ trống:

```python
content = [
    {"type": "text", "text": "Ảnh 1: hóa đơn"}, image_block(receipt_image),
    {"type": "text", "text": "Ảnh 2: đơn đặt hàng"}, ____(order_image),
    {"type": "text", "text": "Món nào trong đơn không có trên hóa đơn?"},
]
response = client.messages.create(model=MODEL, max_tokens=500, messages=[{"role": "____", "content": content}])
```

Gợi ý: ghi nhãn trước mỗi ảnh để câu hỏi nhắc tới được.

Đáp án: `image_block`, `user`. Câu hỏi đặt sau cùng.

## Tự làm (You Do)

1. `fits(width, height, tier)`: ảnh có được gửi nguyên cỡ không, với mức `"standard"` hoặc `"high"`.
2. `encoded_size(raw_bytes)`: độ dài chuỗi base64 của một file.
3. `route(receipt, limit)`: trả `"review"` khi có lỗi **hoặc** tổng tiền lớn hơn ngưỡng, ngược lại `"auto"`.

Lời giải (`solutions.py`, được test trong `test_receipt.py`):

```python
# module: solutions for the exercises
import math

from receipt import Receipt, problems

PATCH = 28
LIMITS = {"standard": (1568, 1568), "high": (2576, 4784)}  # (long edge in px, visual tokens)


def fits(width, height, tier):
    """True when the image is sent to the model without being downscaled."""
    long_edge, tokens = LIMITS[tier]
    return max(width, height) <= long_edge and math.ceil(width / PATCH) * math.ceil(height / PATCH) <= tokens


def encoded_size(raw_bytes):
    """Length of the base64 text for a file of this many bytes."""
    return 4 * math.ceil(raw_bytes / 3)


def route(receipt: Receipt, limit: int = 1_000_000) -> str:
    """Large amounts always go to a person, even when the arithmetic agrees."""
    if problems(receipt) or receipt.total > limit:
        return "review"
    return "auto"
```

# Lỗi hay gặp

`broken_bytes.py`:

```python
import base64

import anthropic

from fake_claude import FakeClaude
from make_samples import receipt_png

with FakeClaude(["ok"]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", max_retries=0)
    data = base64.standard_b64encode(receipt_png())  # still bytes: .decode() is missing
    block = {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": data}}
    try:
        client.messages.create(model="claude-haiku-5-5", max_tokens=100, messages=[{"role": "user", "content": [block]}])
    except TypeError as error:
        raise SystemExit(f"TypeError: {error}")
```

```
TypeError: Object of type bytes is not JSON serializable
```

`b64encode` trả `bytes`, JSON không chứa được. Thêm `.decode()`.

`misconception_checks.py`:

```python
from blocks import media_type
from make_samples import receipt_png
from receipt import Receipt, problems

print("1. two mistakes that cancel out")
receipt = Receipt(shop="MINI MART", total=100000, items=[
    {"name": "BREAD", "quantity": 2, "amount": 35000},  # printed: 30000
    {"name": "MILK", "quantity": 1, "amount": 20000},  # printed: 25000
    {"name": "APPLE", "quantity": 3, "amount": 45000},
])
print("  problems found:", problems(receipt))

print("2. trusting the file name")
print("  receipt.jpg is really:", media_type(receipt_png()))

print("3. comparing the limit with the file size")
raw = 8_000_000
encoded = 4 * ((raw + 2) // 3)
print(f"  file {raw / 1e6:.1f} MB, base64 {encoded / 1e6:.1f} MB, over 10 MB: {encoded > 10_000_000}")
```

```
1. two mistakes that cancel out
  problems found: []
2. trusting the file name
  receipt.jpg is really: image/png
3. comparing the limit with the file size
  file 8.0 MB, base64 10.7 MB, over 10 MB: True
```

1. **Phép cộng khớp nghĩa là đọc đúng.** Hai số sai bù nhau vẫn qua. Kiểm tra bằng code bắt được một phần lỗi; việc nhiều tiền vẫn cần người.
2. **Tin phần đuôi file.** `receipt.jpg` thật ra là PNG; khai sai `media_type` là gửi sai. Đọc byte đầu.
3. **So giới hạn với cỡ file.** Base64 to hơn khoảng một phần ba: file 8 MB thành 10.7 MB.
4. **Gửi ảnh thật to cho chắc.** Ảnh bị thu nhỏ mà bạn vẫn tốn thời gian tải. Cắt đúng vùng cần đọc và thu nhỏ trước; nhớ rằng chữ quá bé thì đọc sai.

Hóa đơn thật thường có tên, số điện thoại, địa chỉ. Chỉ gửi phần cần thiết, và đừng ghi ảnh vào log.

# Tóm tắt

- Ảnh là khối `image`, PDF là khối `document`; đặt trước câu hỏi.
- Token ảnh tính theo ô 28×28; ảnh lớn bị thu nhỏ.
- Dùng schema cho phép `null`, kiểm `stop_reason`.
- Kiểm số bằng code; khớp không có nghĩa là đúng.

Bài tiếp theo: `041-finetuning-lora`, khi prompt và ngữ cảnh chưa đủ.
