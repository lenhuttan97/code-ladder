---
title: "Truy vấn ORM của Django: từ filter tới annotate"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L1-junior/004-migrations
  - tracks/database/core/L1-junior/011-group-by-aggregate
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/db/queries/
  - https://docs.djangoproject.com/en/6.1/topics/db/queries/
  - https://docs.djangoproject.com/en/6.1/topics/db/aggregation/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Lọc bằng `filter`, `exclude`, tra cứu có hai gạch dưới, và ghép điều kiện bằng `Q`.
2. Tính tổng hợp cho cả bảng bằng `aggregate`, và cho từng hàng bằng `annotate`.
3. Giải thích khi nào một `QuerySet` thật sự chạy câu SQL.
4. Cập nhật số đếm bằng `F` để không mất dữ liệu khi có nhiều người cùng lúc.

# Giải thích

Bài 003 tạo và đọc bản ghi bằng `objects.create` và `objects.all`. Màn hình thật hỏi nhiều hơn: "đồ uống dưới 40 nghìn, bán chạy nhất trước, kèm tên nhóm".

## QuerySet là câu hỏi, chưa phải câu trả lời

`Product.objects.filter(...)` trả về một **QuerySet**. Nó giữ mô tả của câu truy vấn. Bạn nối thêm `.exclude()`, `.order_by()` thoải mái; chưa có câu SQL nào chạy. Câu SQL chỉ chạy khi bạn **cần dữ liệu**: lặp, `list()`, `len()`, `bool()`, in ra.

## Đường dẫn hai gạch dưới

`truong__phep_so`, và đi xuyên qua quan hệ cũng vậy:

| Viết | SQL |
|---|---|
| `price__lt=40` | `price < 40` |
| `name__icontains="trà"` | `LIKE '%trà%'`, không phân biệt hoa thường |
| `category__name="Bánh"` | `JOIN` sang bảng nhóm rồi so tên |
| `discontinued_on=None` | `IS NULL` |

## `aggregate` và `annotate`

- `aggregate(...)`: một kết quả cho **cả** tập, dạng `dict`.
- `annotate(...)`: thêm một cột tính được vào **mỗi** hàng. Đây là `GROUP BY`.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`shop/models.py`:

```python
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=80)
    price = models.PositiveIntegerField()
    sold = models.PositiveIntegerField(default=0)
    discontinued_on = models.DateField(null=True, blank=True)

    def __str__(self) -> str:
        return self.name
```

`demo.py` dùng dữ liệu trong `sample.py`:

```python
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
```

```
filter:   ['Trà sen']
exclude:  ['Bánh kem']
Q or:     ['Bánh mì', 'Cà phê']
not:      ['Trà đào', 'Cà phê']
aggregate: {'total': 553, 'average': 77.0}
annotate: Đồ uống 3 14200
annotate: Bánh 2 4500
annotate: Kẹo 0 None
having:    ['Đồ uống']
```

- Nhiều điều kiện trong một `filter` là **và**. Cần **hoặc** thì dùng `Q(...) | Q(...)`; phủ định là `~Q(...)`.
- `F("products__price")` nghĩa là "giá trị của cột này", để cơ sở dữ liệu tự tính.
- Nhóm Kẹo không có sản phẩm nào vẫn xuất hiện, với `revenue` là `None`.
- `filter` đứng **sau** `annotate` là `HAVING`.

### Đếm số câu truy vấn

```python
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
```

Kết quả của `lazy.py`:

```
building a query: 0 queries
looping twice over one queryset: 1 queries
category of each product: 6 queries
with select_related: 1 queries
SELECT "shop_product"."name" AS "name" FROM "shop_product" WHERE "shop_product"."price" < 100
```

- Dựng câu hỏi: 0 câu. Lặp hai lần trên **cùng** một QuerySet: 1 câu, vì kết quả được giữ lại.
- `product.category` chạy thêm một câu cho mỗi sản phẩm: N+1. `select_related` lấy luôn bằng `JOIN`.

## Cùng làm (We Do): tăng số đã bán

Hai người mua cùng lúc. Đoạn đầu mất một lượt (`updates.py`):

```
read then save, two buyers: 121
update with F:              122
```

Viết lại để cơ sở dữ liệu tự cộng:

```python
Product.objects.____(name="Trà sen").____(sold=____ + 1)
```

Gợi ý: `product.sold += 1` tính ở Python, dựa trên giá trị đã đọc từ trước.

Đáp án: `filter`, `update`, `F("sold")`.

```python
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
```

## Tự làm (You Do)

Lời giải nằm trong `shop/reports.py`, kiểm tra bằng `python manage.py test`.

1. `on_sale(today)`: sản phẩm chưa ngừng bán tính tới ngày `today`.
2. `search(text)`: tìm trong tên sản phẩm **hoặc** tên nhóm.
3. `best_categories(minimum)`: nhóm có doanh thu từ `minimum`, cao nhất trước.
4. `price_bands()`: xếp mỗi sản phẩm vào "rẻ", "vừa", "cao". Gợi ý: `Case` và `When`.

```python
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
```

# Lỗi hay gặp

```python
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
```

Kết quả của `misconceptions.py`:

```
get, no match: DoesNotExist: Product matching query does not exist.
get, two matches: MultipleObjectsReturned: get() returned more than one Product -- it returned 2!
first() when empty: None
join repeats rows: 4 | distinct: 2
annotate then filter: [('Bánh', 2), ('Đồ uống', 6)] | filter then annotate: [('Bánh', 1), ('Đồ uống', 2)]
```

1. **Dùng `get` khi có thể không có.** Nó ném lỗi trong cả hai trường hợp: không có, và có nhiều hơn một. Trong view, dùng `get_object_or_404`.
2. **Lọc qua quan hệ nhiều làm hàng bị lặp.** Mỗi sản phẩm khớp cho một hàng nhóm. Thêm `.distinct()`, hoặc lọc bằng `Exists`.
3. **Thứ tự `annotate` và `filter` cho kết quả khác nhau.** Lọc trước rồi đếm thì chỉ đếm những sản phẩm khớp. Đếm trước rồi lọc qua cùng quan hệ thì Django nối bảng sản phẩm **thêm lần nữa**, nên số đếm bị nhân lên: Đồ uống có 3 sản phẩm, 2 cái khớp, và kết quả là 6. Lọc trước, hoặc đếm bằng `Count("products", distinct=True)`.
4. **`if queryset:` rồi `len(queryset)`.** Tải cả bảng chỉ để hỏi có hay không. Dùng `.exists()` và `.count()`.
5. **Ghép chuỗi vào `.raw()` hay `.extra()`.** Mở lại lỗ hổng SQL injection. Truyền tham số riêng (`database/core#024`).

# Tóm tắt

- QuerySet chỉ chạy khi cần dữ liệu, và nối được nhiều bước.
- `truong__phep_so` để lọc, `Q` để ghép hoặc và phủ định.
- `aggregate` cho cả tập, `annotate` cho từng hàng.
- `F` để cơ sở dữ liệu tự tính trên giá trị mới nhất.
- `select_related` để tránh N+1.

Bài tiếp theo: `009-model-relationships`, ba loại quan hệ và chuyện gì xảy ra khi xóa.
