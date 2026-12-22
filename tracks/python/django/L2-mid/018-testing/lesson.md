---
title: "Test ứng dụng Django"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/013-project-blog
  - tracks/python/core/L2-mid/040-pytest-basics
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/testing/
  - https://docs.djangoproject.com/en/6.1/topics/testing/overview/
  - https://docs.djangoproject.com/en/6.1/topics/testing/tools/
video:
  youtube: null
  tiktok: null
---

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

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): mua hàng

`orders/services.py`:

```python
from datetime import date

from django.core.mail import send_mail
from django.db import transaction
from django.utils import timezone

from orders.models import Order, Product, take_stock


def discount_percent(total: int, today: date) -> int:
    if today.weekday() == 0:
        return 20
    return 10 if total >= 100 else 0


def fetch_shipping_fee(city: str) -> int:
    raise NotImplementedError("calls an outside service in a real shop")


@transaction.atomic
def place_order(product: Product, quantity: int, email: str, city: str) -> Order:
    take_stock(product, quantity)
    subtotal = product.price * quantity
    discount = subtotal * discount_percent(subtotal, timezone.localdate()) // 100
    order = Order.objects.create(
        product=product, quantity=quantity, email=email, total=subtotal - discount + fetch_shipping_fee(city)
    )
    transaction.on_commit(lambda: send_mail("Đã nhận đơn", f"Tổng: {order.total}", None, [email]))
    return order
```

`transaction.on_commit` hoãn việc gửi email tới khi giao dịch **đã chốt**. Gửi ngay trong giao dịch thì khách có thể nhận email cho một đơn sau đó bị hủy.

### Quy tắc: không cần cơ sở dữ liệu

`orders/tests/test_rules.py`:

```python
from datetime import date

from django.test import SimpleTestCase

from orders.services import discount_percent


class DiscountTest(SimpleTestCase):
    def test_table(self):
        monday, tuesday = date(2026, 3, 2), date(2026, 3, 3)
        for total, day, expected in ((99, tuesday, 0), (100, tuesday, 10), (1, monday, 20), (100, monday, 20)):
            with self.subTest(total=total, day=day):
                self.assertEqual(discount_percent(total, day), expected)
```

`discount_percent` nhận ngày làm tham số, nên test không phải giả lập gì. `subTest` báo riêng từng dòng của bảng khi hỏng.

### Cả đường đi: qua HTTP

`orders/tests/test_buy.py`:

```python
from datetime import date
from unittest.mock import patch

from django.core import mail
from django.test import TestCase, TransactionTestCase
from django.urls import reverse

from orders.models import Order, Product

FORM = {"quantity": 2, "email": "lan@example.com", "city": "Huế"}


class BuyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.tea = Product.objects.create(name="Trà", price=60, stock=5)
        cls.url = reverse("buy", args=[cls.tea.pk])

    def setUp(self):
        self.shipping = self.enterContext(patch("orders.services.fetch_shipping_fee", return_value=15))
        self.enterContext(patch("orders.services.timezone.localdate", return_value=date(2026, 3, 3)))

    def test_success(self):
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(self.url, FORM)
        self.assertEqual((response.status_code, response.json()["total"]), (201, 120 - 12 + 15))
        self.tea.refresh_from_db()
        self.assertEqual(self.tea.stock, 3)
        self.shipping.assert_called_once_with("Huế")
        self.assertEqual([(m.to, m.body) for m in mail.outbox], [(["lan@example.com"], "Tổng: 123")])

    def test_out_of_stock_changes_nothing(self):
        self.assertEqual(self.client.post(self.url, FORM | {"quantity": 6}).status_code, 409)
        self.assertUntouched()

    def test_shipping_failure_returns_the_stock(self):
        self.shipping.side_effect = ConnectionError
        with self.assertRaises(ConnectionError), self.captureOnCommitCallbacks(execute=True):
            self.client.post(self.url, FORM)
        self.assertUntouched()

    def test_bad_input(self):
        for change in ({"quantity": 0}, {"email": "x"}, {"city": ""}):
            with self.subTest(change):
                response = self.client.post(self.url, FORM | change)
                self.assertEqual((response.status_code, list(response.json()["errors"])), (422, list(change)))
        self.assertUntouched()

    def test_other_methods_and_unknown_products(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(self.client.post(reverse("buy", args=[999]), FORM).status_code, 404)

    def assertUntouched(self):
        self.tea.refresh_from_db()
        self.assertEqual((self.tea.stock, Order.objects.count(), mail.outbox), (5, 0, []))


class RealCommitTest(TransactionTestCase):
    @patch("orders.services.fetch_shipping_fee", return_value=0)
    def test_mail_is_sent_after_a_real_commit(self, shipping):
        tea = Product.objects.create(name="Trà", price=1, stock=5)
        self.client.post(reverse("buy", args=[tea.pk]), FORM)
        self.assertEqual(len(mail.outbox), 1)
```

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
