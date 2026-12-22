import setup_demo  # noqa: F401
from django.db.models import Avg, Count, F, Q, Sum

import sample
from shop.models import Category, Product

sample.load()


def names(products):
    return [product.name for product in products]


print("filter:  ", names(Product.objects.filter(name__startswith="Trà", price__lt=40)))
print("exclude: ", names(Product.objects.exclude(discontinued_on=None)))
print("Q or:    ", names(Product.objects.filter(Q(price__lt=30) | Q(sold__gte=200)).order_by("name")))
print("not:     ", names(Product.objects.filter(~Q(category__name="Bánh")).order_by("-price")[:2]))

print("aggregate:", Product.objects.aggregate(total=Sum("sold"), average=Avg("price")))

categories = Category.objects.annotate(product_count=Count("products"), revenue=Sum(F("products__price") * F("products__sold")))
for category in categories.order_by("-revenue"):
    print("annotate:", category.name, category.product_count, category.revenue)

print("having:   ", list(categories.filter(product_count__gte=3).values_list("name", flat=True)))
