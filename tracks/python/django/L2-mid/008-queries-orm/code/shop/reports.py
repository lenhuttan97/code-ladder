from datetime import date

from django.db.models import Case, F, Q, QuerySet, Sum, Value, When

from shop.models import Category, Product


def on_sale(today: date) -> QuerySet[Product]:
    return Product.objects.filter(Q(discontinued_on=None) | Q(discontinued_on__gt=today))


def search(text: str) -> QuerySet[Product]:
    return Product.objects.filter(Q(name__icontains=text) | Q(category__name__icontains=text)).order_by("name")


def best_categories(minimum: int) -> list[tuple[str, int]]:
    revenue = Sum(F("products__price") * F("products__sold"))
    rows = Category.objects.annotate(revenue=revenue).filter(revenue__gte=minimum).order_by("-revenue")
    return list(rows.values_list("name", "revenue"))


def price_bands() -> dict[str, str]:
    band = Case(When(price__lt=30, then=Value("rẻ")), When(price__lt=100, then=Value("vừa")), default=Value("cao"))
    return dict(Product.objects.annotate(band=band).values_list("name", "band"))
