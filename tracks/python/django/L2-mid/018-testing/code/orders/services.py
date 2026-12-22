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
