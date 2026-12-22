import setup_demo  # noqa: F401
from django.db.models import F

import sample
from shop.models import Product

sample.load()

first = Product.objects.get(name="Trà sen")
second = Product.objects.get(name="Trà sen")
for product in (first, second):
    product.sold += 1
    product.save()
print("read then save, two buyers:", Product.objects.get(name="Trà sen").sold)

Product.objects.filter(name="Trà sen").update(sold=120)
for _ in range(2):
    Product.objects.filter(name="Trà sen").update(sold=F("sold") + 1)
print("update with F:             ", Product.objects.get(name="Trà sen").sold)
