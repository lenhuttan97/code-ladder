---
title: "Validate với Pydantic: chặn dữ liệu sai ngay ở cửa"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L1-junior/004-request-body
  - tracks/python/core/L2-mid/038-type-hints
status: verified
scene3d: null
sources:
  - https://docs.pydantic.dev/latest/concepts/validators/
  - https://docs.pydantic.dev/latest/concepts/fields/
  - https://fastapi.tiangolo.com/tutorial/body-nested-models/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo giới hạn cho từng trường bằng `Field`.
2. Viết validator cho một trường, và cho quan hệ giữa nhiều trường.
3. Lồng model vào model, và đọc vị trí lỗi trong phản hồi 422.
4. Tách model nhận vào khỏi model trả ra.

# Giải thích

Bài 004 nhận JSON bằng một model có kiểu. Kiểu chưa đủ: `quantity: int` vẫn nhận `-5`. Pydantic kiểm tra theo ba tầng, và bạn nên dùng tầng thấp nhất làm được việc:

| Tầng | Dùng cho | Công cụ |
|---|---|---|
| kiểu | đúng loại dữ liệu | `int`, `date`, `list[ItemIn]` |
| giới hạn | độ dài, khoảng, mẫu | `Field(ge=1, max_length=50)` |
| quy tắc | logic riêng | `@field_validator`, `@model_validator` |

Dữ liệu qua được cửa thì phần còn lại của chương trình **tin** được nó, không phải kiểm tra lại.

## Vào khác ra

Người dùng gửi lên không có `id`; máy chủ trả về không được có ghi chú nội bộ hay mật khẩu. Dùng chung một model cho cả hai chiều sớm muộn cũng làm lộ một trường. Vì vậy: `BookingIn` và `BookingOut`.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): đặt lịch

`models.py`:

```python
# module: request and response models
from datetime import date
from decimal import Decimal
from typing import Annotated, Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

Name = Annotated[str, Field(min_length=1, max_length=50)]


class Address(BaseModel):
    street: Name
    city: Name


class ItemIn(BaseModel):
    sku: Annotated[str, Field(pattern=r"^[A-Z]{3}-\d{3}$")]
    quantity: Annotated[int, Field(ge=1, le=100)]


class BookingIn(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    customer: Name
    address: Address
    items: Annotated[list[ItemIn], Field(min_length=1)]
    start: date
    end: date

    @field_validator("customer")
    @classmethod
    def no_digits(cls, value: str) -> str:
        if any(char.isdigit() for char in value):
            raise ValueError("tên không được chứa chữ số")
        return value.title()

    @model_validator(mode="after")
    def dates_in_order(self) -> Self:
        if self.end < self.start:
            raise ValueError("ngày kết thúc phải sau ngày bắt đầu")
        return self


class BookingOut(BaseModel):
    id: int
    customer: str
    total: Decimal
```

- `Annotated[str, Field(...)]` đặt tên cho một kiểu có giới hạn, dùng lại được (`Name`).
- `field_validator` nhận giá trị **sau khi** đã đúng kiểu. Nó phải **trả về** giá trị, nên cũng dùng để chuẩn hóa được.
- `model_validator(mode="after")` chạy khi mọi trường đã hợp lệ, nên so hai ngày được.
- `extra="forbid"` từ chối trường lạ. Mặc định Pydantic lặng lẽ bỏ chúng đi.

Thử model mà không cần API (`demo.py`):

```python
from pydantic import ValidationError

from models import BookingIn

GOOD = {
    "customer": "  lê lan ",
    "address": {"street": "12 Lê Lợi", "city": "Huế"},
    "items": [{"sku": "TEA-001", "quantity": "2"}],
    "start": "2026-03-01",
    "end": "2026-03-02",
}

booking = BookingIn.model_validate(GOOD)
print(repr(booking.customer), booking.items[0].quantity, booking.start.year)

bad = GOOD | {"customer": "Lan 2", "items": [{"sku": "tea", "quantity": 0}], "vip": True}
try:
    BookingIn.model_validate(bad)
except ValidationError as error:
    for problem in error.errors():
        print(".".join(map(str, problem["loc"])), "|", problem["type"], "|", problem["msg"])

try:
    BookingIn.model_validate(GOOD | {"end": "2026-02-01"})
except ValidationError as error:
    print(error.errors()[0]["loc"], error.errors()[0]["msg"])
```

```
'Lê Lan' 2 2026
customer | value_error | Value error, tên không được chứa chữ số
items.0.sku | string_pattern_mismatch | String should match pattern '^[A-Z]{3}-\d{3}$'
items.0.quantity | greater_than_equal | Input should be greater than or equal to 1
vip | extra_forbidden | Extra inputs are not permitted
() Value error, ngày kết thúc phải sau ngày bắt đầu
```

Mọi lỗi được báo **cùng lúc**, mỗi lỗi có đường dẫn tới đúng chỗ, như `items.0.sku`. Giao diện dựa vào đó để tô đỏ đúng ô.

`app.py`:

```python
# module: the API
from decimal import Decimal

from fastapi import FastAPI

from models import BookingIn, BookingOut

app = FastAPI()


@app.post("/bookings", status_code=201)
def create_booking(booking: BookingIn) -> BookingOut:
    row = {"id": 1, "customer": booking.customer, "total": Decimal("90.50"), "internal_note": "khách khó tính"}
    return row
```

Hàm trả về một `dict` có cả `internal_note`. FastAPI lọc theo kiểu trả về `BookingOut`, nên trường đó không ra ngoài.

## Cùng làm (We Do): đăng ký tài khoản

```python
class SignUp(BaseModel):
    email: Annotated[str, Field(pattern=____)]
    password: Annotated[str, Field(min_length=____)]
    password_again: str

    @____(mode="after")
    def passwords_match(self) -> Self:
        if ____:
            raise ValueError("hai mật khẩu không giống nhau")
        return ____
```

Gợi ý: quy tắc này cần mấy trường? Validator quên trả về thì chuyện gì xảy ra?

Đáp án: `r"^[^@\s]+@[^@\s]+$"`, `12`, `model_validator`, `self.password != self.password_again`, `self`. Kiểm tra email chặt hơn thì dùng `EmailStr`, cần cài thêm `email-validator`.

## Tự làm (You Do)

1. Viết model `ProductIn`: tên 1–80 ký tự, giá lớn hơn 0, tối đa 5 nhãn, mỗi nhãn không quá 20 ký tự.
2. Thêm quy tắc: có `discount_price` thì phải nhỏ hơn `price`.
3. Viết test cho từng quy tắc bằng `parametrize`, kiểm tra cả vị trí lỗi. Mẫu nằm trong `test_app.py`:

```python
import pytest
from fastapi.testclient import TestClient

from app import app
from demo import GOOD

client = TestClient(app)


def test_response_hides_internal_fields():
    response = client.post("/bookings", json=GOOD)
    assert response.status_code == 201
    assert response.json() == {"id": 1, "customer": "Lê Lan", "total": "90.50"}


@pytest.mark.parametrize(("change", "where"), [
    ({"customer": "   "}, ["body", "customer"]),
    ({"items": []}, ["body", "items"]),
    ({"address": {"street": "x"}}, ["body", "address", "city"]),
    ({"end": "2026-02-01"}, ["body"]),
    ({"is_admin": True}, ["body", "is_admin"]),
])
def test_bad_input_points_at_the_field(change, where):
    response = client.post("/bookings", json=GOOD | change)
    assert response.status_code == 422
    assert [problem["loc"] for problem in response.json()["detail"]] == [where]
```

# Lỗi hay gặp

```python
from pydantic import BaseModel, ConfigDict


class Loose(BaseModel):
    quantity: int
    note: str | None


class Strict(BaseModel):
    model_config = ConfigDict(strict=True)
    quantity: int


print("text becomes a number:", Loose(quantity="3", note=None).quantity)
print("extra fields are dropped:", Loose(quantity=1, note=None, is_admin=True))
for label, action in (("| None is still required", lambda: Loose(quantity=1)), ("strict refuses text", lambda: Strict(quantity="3"))):
    try:
        action()
    except ValueError as error:
        print(f"{label}:", error.errors()[0]["type"])

item = Loose(quantity=1, note=None)
item.quantity = "abc"
print("assignment is not checked:", item.quantity)
```

Kết quả của `misconceptions.py`:

```
text becomes a number: 3
extra fields are dropped: quantity=1 note=None
| None is still required: missing
strict refuses text: int_type
assignment is not checked: abc
```

1. **Tưởng `"3"` bị từ chối cho trường `int`.** Mặc định Pydantic đổi kiểu khi đổi được. Cần chặt thì `strict=True`.
2. **Trường lạ biến mất im lặng.** Người gọi gõ sai `quantiy` và không biết. Dùng `extra="forbid"` cho đầu vào.
3. **`str | None` không có nghĩa là không bắt buộc.** Nó vẫn phải có mặt, chỉ là được phép `null`. Muốn bỏ qua được thì thêm `= None`.
4. **Gán lại thuộc tính không được kiểm tra.** Bật `validate_assignment=True`, hoặc coi model là bất biến.
5. **Truy vấn cơ sở dữ liệu trong validator.** "Email đã tồn tại chưa?" là quy tắc nghiệp vụ, thuộc về tầng dịch vụ và trả về 409, không phải 422.

# Tóm tắt

- Kiểu, rồi `Field`, rồi mới tới validator.
- `field_validator` cho một trường, `model_validator` cho nhiều trường; luôn trả về giá trị.
- Lỗi 422 có `loc` chỉ đúng vị trí.
- Model vào và model ra tách riêng.

Bài tiếp theo: `009-dependency-injection`, đưa phần dùng chung vào endpoint.
