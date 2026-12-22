import setup_demo  # noqa: F401
from django.db.models import Count

import sample
from shop.models import Category, Product

sample.load()

for label, action in (
    ("get, no match", lambda: Product.objects.get(name="Phở")),
    ("get, two matches", lambda: Product.objects.get(name__startswith="Trà")),
):
    try:
        action()
    except (Product.DoesNotExist, Product.MultipleObjectsReturned) as error:
        print(f"{label}: {type(error).__name__}: {error}")
print("first() when empty:", Product.objects.filter(name="Phở").first())

pairs = Category.objects.filter(products__price__lt=100)
print("join repeats rows:", pairs.count(), "| distinct:", pairs.distinct().count())

before = Category.objects.annotate(n=Count("products")).filter(products__price__lt=40).order_by("name")
after = Category.objects.filter(products__price__lt=40).annotate(n=Count("products")).order_by("name")
print("annotate then filter:", [(c.name, c.n) for c in before.distinct()], "| filter then annotate:", [(c.name, c.n) for c in after])
