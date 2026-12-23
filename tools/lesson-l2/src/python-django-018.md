title: Test ứng dụng Django
+ https://docs.djangoproject.com/en/6.1/topics/testing/overview/
+ https://docs.djangoproject.com/en/6.1/topics/testing/tools/

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn giữa `SimpleTestCase`, `TestCase` và `TransactionTestCase`.
2. Chuẩn bị dữ liệu nhanh bằng `setUpTestData`.
3. Kiểm tra email, truy vấn, và việc chạy **sau khi** giao dịch chốt.
4. Thay dịch vụ ngoài và ngày giờ bằng bản giả ở đúng chỗ.

# Giải thích

Các bài trước đã có test. Bài này gom lại thành cách làm, và bổ sung những phần khó: giao dịch, email, dịch vụ ngoài.

## Ba lớp test

| Lớp | Cơ sở dữ liệu | Dùng khi |
|---|---|---|
| `SimpleTestCase` | cấm dùng | quy tắc tính toán, hàm thuần; nhanh nhất |
| `TestCase` | mỗi test nằm trong một giao dịch, cuối cùng bị hủy | gần như mọi trường hợp |
| `TransactionTestCase` | giao dịch thật, xóa bảng sau mỗi test | cần `COMMIT` thật; chậm |

API của DRF có `APITestCase`, chính là `TestCase` với `APIClient` thay cho client thường.

`setUpTestData` tạo dữ liệu **một lần** cho cả lớp; `setUp` chạy trước **mỗi** test. Dữ liệu dùng chung nằm ở cái đầu thì nhanh hơn nhiều.

## Chia test theo tầng

- **Nhiều** test nhanh cho quy tắc (giảm giá theo ngày, theo tổng).
- **Vừa đủ** test qua HTTP cho từng đường dẫn: thành công, sai dữ liệu, không được phép, hết hàng.
- **Rất ít** test cần giao dịch thật.

# Ví dụ

## Ví dụ mẫu (I Do): mua hàng

`orders/services.py`:

@@code orders/services.py

`transaction.on_commit` hoãn việc gửi email tới khi giao dịch **đã chốt**. Gửi ngay trong giao dịch thì khách có thể nhận email cho một đơn sau đó bị hủy.

### Quy tắc: không cần cơ sở dữ liệu

`orders/tests/test_rules.py`:

@@code orders/tests/test_rules.py

`discount_percent` nhận ngày làm tham số, nên test không phải giả lập gì. `subTest` báo riêng từng dòng của bảng khi hỏng.

### Cả đường đi: qua HTTP

`orders/tests/test_buy.py`:

@@code orders/tests/test_buy.py

- **`patch("orders.services.fetch_shipping_fee")`**: thay tên ở nơi **dùng** nó, không phải ở nơi định nghĩa.
- **`mail.outbox`**: khi test, Django giữ email lại trong bộ nhớ, không gửi đi.
- **`captureOnCommitCallbacks(execute=True)`**: `TestCase` không bao giờ chốt thật, nên các việc trong `on_commit` phải được chạy bằng tay.
- **`test_shipping_failure_returns_the_stock`**: kho đã trừ, rồi dịch vụ ngoài hỏng. Giao dịch phải trả lại hàng. Đây là test giá trị nhất ở đây.

## Cùng làm (We Do): sản phẩm ngừng bán

Thêm quy tắc: sản phẩm có `is_active=False` thì trả về 404. Viết test trước:

```python
def test_inactive_product_is_missing(self):
    Product.objects.filter(pk=self.tea.pk).update(____)
    self.assertEqual(self.client.post(self.url, FORM).status_code, ____)
    self.____()
```

Gợi ý: có sẵn hàm nào kiểm tra "không có gì thay đổi"?

Đáp án: `is_active=False`, `404`, `assertUntouched`. Chạy, thấy nó hỏng, rồi thêm trường, migration và điều kiện trong view.

## Tự làm (You Do)

1. Xóa `@transaction.atomic` khỏi `place_order`. Test nào hỏng? Có đủ để bạn yên tâm không?
2. Đổi `gte` thành `gt` trong `take_stock`. Nếu mọi test vẫn đạt thì còn thiếu test gì?
3. Chạy `python manage.py test --parallel` và `--shuffle`. Mỗi cờ giúp phát hiện điều gì?
4. Dùng `pytest-django`: viết lại `test_rules.py` bằng `parametrize`.

Gợi ý bài 2: test mua **đúng** số hàng còn lại (5). Bài 3: `--parallel` chạy nhanh hơn và lộ ra test dùng chung file hay cổng; `--shuffle` lộ ra test phụ thuộc thứ tự.

# Lỗi hay gặp

1. **`patch("shipping.client.fetch_fee")` nhưng dịch vụ vẫn được gọi thật.** Module kia đã `import` hàm về dưới tên của nó. Vá ở nơi dùng.
2. **Email không có trong `mail.outbox`.** Việc trong `on_commit` chưa chạy. Dùng `captureOnCommitCallbacks`.
3. **Kiểm tra `self.tea.stock` mà quên `refresh_from_db()`.** Đối tượng trong bộ nhớ không biết cơ sở dữ liệu đã đổi.
4. **Tạo dữ liệu trong `setUp` cho 200 test.** Bộ test chậm dần. Chuyển sang `setUpTestData`.
5. **File fixture JSON dùng chung cho mọi test.** Thêm một trường là phải sửa cả file, và không ai biết test nào cần dòng nào. Tạo dữ liệu ngay trong lớp test.
6. **`assertContains(response, "5")`.** Số 5 có thể nằm ở bất kỳ đâu trong HTML. Kiểm tra `response.context` hoặc một câu đầy đủ.

# Tóm tắt

- `SimpleTestCase` cho quy tắc, `TestCase` cho phần lớn, `TransactionTestCase` khi cần chốt thật.
- `setUpTestData` cho dữ liệu dùng chung.
- Vá ở nơi dùng; `mail.outbox` cho email; `captureOnCommitCallbacks` cho `on_commit`.
- Test "không có gì thay đổi" sau mỗi thất bại.

Bài tiếp theo: `019-orm-performance` (bậc L3), đọc câu SQL mà ORM sinh ra và làm nó nhanh hơn.
=====QUIZ
# Quiz: Test trong Django

Trả lời mà không mở lại bài.

1. Chọn lớp test: (a) hàm tính thuế; (b) view tạo đơn; (c) kiểm tra khóa hàng giữa hai giao dịch thật.
2. `setUpTestData` khác `setUp` thế nào?
3. Vì sao gửi email trong `transaction.on_commit`?
4. Test kiểm tra email luôn thấy `mail.outbox` rỗng trong `TestCase`. Vì sao? Sửa ra sao?
5. `views.py` có `from orders.services import place_order`. Muốn thay `place_order` trong test của view, vá đường dẫn nào?
6. Sau khi `POST`, `self.tea.stock` vẫn là 5 dù cơ sở dữ liệu là 3. Thiếu gì?
7. Dịch vụ vận chuyển hỏng sau khi đã trừ kho. Điều gì bảo đảm kho được trả lại, và test nào chứng minh?
8. Hai test đạt khi chạy riêng, hỏng khi chạy cùng nhau. Cờ nào của Django giúp tìm loại lỗi này?

<details><summary>Đáp án gợi ý</summary>

1. (a) `SimpleTestCase`; (b) `TestCase`; (c) `TransactionTestCase`.
2. Chạy một lần cho cả lớp, so với trước mỗi test.
3. Để không gửi email cho một đơn bị hủy.
4. `TestCase` không chốt giao dịch thật nên `on_commit` không chạy. `with self.captureOnCommitCallbacks(execute=True)`.
5. `orders.views.place_order`.
6. `self.tea.refresh_from_db()`.
7. `@transaction.atomic`. Test cho dịch vụ ném lỗi rồi kiểm tra kho, đơn và email.
8. `--shuffle`.

</details>
