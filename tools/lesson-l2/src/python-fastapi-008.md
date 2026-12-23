title: Validate với Pydantic: chặn dữ liệu sai ngay ở cửa
+ https://docs.pydantic.dev/latest/concepts/fields/
+ https://fastapi.tiangolo.com/tutorial/body-nested-models/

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

## Ví dụ mẫu (I Do): đặt lịch

`models.py`:

@@code models.py

- `Annotated[str, Field(...)]` đặt tên cho một kiểu có giới hạn, dùng lại được (`Name`).
- `field_validator` nhận giá trị **sau khi** đã đúng kiểu. Nó phải **trả về** giá trị, nên cũng dùng để chuẩn hóa được.
- `model_validator(mode="after")` chạy khi mọi trường đã hợp lệ, nên so hai ngày được.
- `extra="forbid"` từ chối trường lạ. Mặc định Pydantic lặng lẽ bỏ chúng đi.

Thử model mà không cần API (`demo.py`):

@@code demo.py

@@out demo.py

Mọi lỗi được báo **cùng lúc**, mỗi lỗi có đường dẫn tới đúng chỗ, như `items.0.sku`. Giao diện dựa vào đó để tô đỏ đúng ô.

`app.py`:

@@code app.py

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

@@code test_app.py

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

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
=====QUIZ
# Quiz: Validate với Pydantic

Trả lời mà không mở lại bài.

1. Ba tầng kiểm tra là gì? "Tuổi từ 18 tới 120" thuộc tầng nào?
2. Khi nào dùng `model_validator` thay vì `field_validator`?
3. Validator của bạn làm trường thành `None`. Nguyên nhân có khả năng nhất?
4. `loc` là `["body", "items", 2, "sku"]`. Lỗi nằm ở đâu?
5. `note: str | None` và `note: str | None = None` khác nhau thế nào?
6. Vì sao không dùng một model `User` cho cả đăng ký lẫn trả về thông tin?
7. Client gửi `{"quantity": "7"}`. Có bị từ chối không? Muốn từ chối thì làm gì?
8. "Mã giảm giá đã hết hạn" nên trả về 422 từ validator hay lỗi khác từ tầng dịch vụ?

<details><summary>Đáp án gợi ý</summary>

1. Kiểu, giới hạn, quy tắc. Tầng giới hạn: `Field(ge=18, le=120)`.
2. Khi quy tắc cần từ hai trường trở lên.
3. Quên `return value`.
4. Trường `sku` của phần tử thứ ba (chỉ số 2) trong `items`.
5. Cái đầu bắt buộc gửi, được phép `null`; cái sau có thể không gửi.
6. Mật khẩu hoặc trường nội bộ dễ bị trả ra ngoài, và `id` lại có thể bị gửi vào.
7. Không, được đổi thành 7. Bật `strict`.
8. Tầng dịch vụ: nó phụ thuộc dữ liệu và thời gian, không phải hình dạng của đầu vào.

</details>
