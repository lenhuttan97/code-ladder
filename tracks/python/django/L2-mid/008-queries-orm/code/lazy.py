import setup_demo  # noqa: F401
from django.db import connection
from django.test.utils import CaptureQueriesContext

import sample
from shop.models import Product

sample.load()


def count(label, action):
    with CaptureQueriesContext(connection, ) as queries:
        action()
    print(f"{label}: {len(queries)} queries")


query = Product.objects.filter(price__lt=100)
count("building a query", lambda: query.order_by("name").exclude(sold=0))
count("looping twice over one queryset", lambda: [list(query), list(query)])
count("category of each product", lambda: [product.category.name for product in Product.objects.all()])
count("with select_related", lambda: [p.category.name for p in Product.objects.select_related("category")])
print(str(query.values("name").query))
