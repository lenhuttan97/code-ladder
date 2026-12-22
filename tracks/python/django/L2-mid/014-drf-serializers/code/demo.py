import json

import setup_demo  # noqa: F401

from shop.models import Category, Product
from shop.serializers import ProductSerializer

drink = Category.objects.create(name="Đồ uống")
tea = Product.objects.create(category=drink, name="Trà", price=30, sale_price=25, cost=9)
tea.reviews.create(stars=5, text="ngon")

print(json.dumps(ProductSerializer(tea).data, ensure_ascii=False))

bad = ProductSerializer(data={"name": "TRÀ ĐÁ", "category": "Kẹo", "price": 0})
print(bad.is_valid())
for field, errors in bad.errors.items():
    print(f"  {field}: {errors[0]} ({errors[0].code})")

new = ProductSerializer(data={"name": "Cà phê", "category": "Đồ uống", "price": "35", "cost": 1, "id": 99})
new.is_valid(raise_exception=True)
saved = new.save()
print("saved:", saved.pk, saved.price, "cost:", saved.cost)

change = ProductSerializer(tea, data={"price": 20}, partial=True)
print("partial:", change.is_valid(), dict(change.errors))
