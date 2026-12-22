# module: rows used by every example
from datetime import date

from shop.models import Category, Product


def load() -> None:
    drink, cake = (Category.objects.create(name=name) for name in ("Đồ uống", "Bánh"))
    Category.objects.create(name="Kẹo")
    Product.objects.bulk_create([
        Product(category=drink, name="Trà sen", price=30, sold=120),
        Product(category=drink, name="Trà đào", price=45, sold=80),
        Product(category=drink, name="Cà phê", price=35, sold=200),
        Product(category=cake, name="Bánh mì", price=25, sold=150),
        Product(category=cake, name="Bánh kem", price=250, sold=3, discontinued_on=date(2026, 1, 1)),
    ])
