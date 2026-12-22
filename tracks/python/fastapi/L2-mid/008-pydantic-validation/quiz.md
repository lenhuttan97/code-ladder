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
