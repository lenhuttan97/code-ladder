---
title: "DRF serializer: giữa model và JSON"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/009-model-relationships
status: verified
scene3d: null
sources:
  - https://www.django-rest-framework.org/tutorial/1-serialization/
  - https://www.django-rest-framework.org/api-guide/serializers/
  - https://www.django-rest-framework.org/api-guide/relations/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo `ModelSerializer` với danh sách trường rõ ràng.
2. Kiểm tra dữ liệu ở ba mức: trường, một trường có quy tắc riêng, nhiều trường.
3. Biểu diễn quan hệ bằng id, bằng tên, hoặc lồng cả đối tượng.
4. Phân biệt cập nhật toàn bộ với cập nhật một phần.

# Giải thích

Blog ở bài 013 trả về HTML cho người đọc. Ứng dụng di động và trang React cần **JSON**. Django REST Framework (DRF) thêm phần đó.

**Serializer** làm việc theo hai chiều:

```text
model  ──────>  dict  ──> JSON      serializer = S(product);      serializer.data
JSON   ──> dict ──> kiểm tra ──> model   serializer = S(data=...);  is_valid(); save()
```

Nó rất giống `ModelForm` ở bài 010: cũng `fields`, cũng `is_valid()`, cũng `validate_...`. Khác ở chỗ đầu ra là dữ liệu thay vì HTML.

## Ba mức kiểm tra

| Mức | Viết ở |
|---|---|
| kiểu, độ dài, khoảng | khai báo trường hoặc `extra_kwargs` |
| một trường | `validate_<tên>(self, value)`, trả về giá trị |
| nhiều trường | `validate(self, data)`, trả về `data` |

## Quan hệ hiện ra thế nào?

| Trường | JSON |
|---|---|
| mặc định | `"category": 3` |
| `SlugRelatedField(slug_field="name")` | `"category": "Đồ uống"` |
| serializer lồng nhau | `"reviews": [{"stars": 5}]` |

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): sản phẩm

`shop/models.py`:

```python
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=80, unique=True)
    price = models.PositiveIntegerField()
    sale_price = models.PositiveIntegerField(null=True, blank=True)
    cost = models.PositiveIntegerField(default=0)


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    stars = models.PositiveSmallIntegerField()
    text = models.CharField(max_length=200, blank=True)
```

`shop/serializers.py`:

```python
from django.db import transaction
from rest_framework import serializers

from shop.models import Category, Product, Review


class ReviewSerializer(serializers.ModelSerializer):
    stars = serializers.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Review
        fields = ["stars", "text"]


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(slug_field="name", queryset=Category.objects.all())
    reviews = ReviewSerializer(many=True, read_only=True)
    final_price = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ["id", "name", "category", "price", "sale_price", "final_price", "reviews"]
        extra_kwargs = {"price": {"min_value": 1}}

    def get_final_price(self, product: Product) -> int:
        return product.price if product.sale_price is None else product.sale_price

    def validate_name(self, value: str) -> str:
        if value.isupper():
            raise serializers.ValidationError("Đừng viết hoa cả tên.")
        return value

    def validate(self, data: dict[str, object]) -> dict[str, object]:
        price = data.get("price", getattr(self.instance, "price", None))
        sale_price = data.get("sale_price", getattr(self.instance, "sale_price", None))
        if sale_price is not None and price is not None and sale_price >= price:
            raise serializers.ValidationError({"sale_price": "Giá giảm phải thấp hơn giá gốc."})
        return data


class CategoryWithProductsSerializer(serializers.ModelSerializer):
    class NewProduct(serializers.ModelSerializer):
        class Meta:
            model = Product
            fields = ["name", "price"]

    products = NewProduct(many=True)

    class Meta:
        model = Category
        fields = ["id", "name", "products"]

    @transaction.atomic
    def create(self, validated_data: dict[str, object]) -> Category:
        products = validated_data.pop("products")
        category = Category.objects.create(**validated_data)
        Product.objects.bulk_create(Product(category=category, **product) for product in products)
        return category
```

`demo.py`:

```python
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
```

```
{"id": 1, "name": "Trà", "category": "Đồ uống", "price": 30, "sale_price": 25, "final_price": 25, "reviews": [{"stars": 5, "text": "ngon"}]}
False
  name: Đừng viết hoa cả tên. (invalid)
  category: Object with name=Kẹo does not exist. (does_not_exist)
  price: Ensure this value is greater than or equal to 1. (min_value)
saved: 2 35 cost: 0
partial: False {'sale_price': [ErrorDetail(string='Giá giảm phải thấp hơn giá gốc.', code='invalid')]}
```

- `cost` (giá vốn) không có trong `fields`, nên không lộ ra và cũng không ai gửi vào được. `id` tự động chỉ đọc, nên gửi `99` cũng bị bỏ qua.
- Mỗi lỗi có cả câu chữ lẫn **mã** (`does_not_exist`, `min_value`). Ứng dụng nên dựa vào mã, vì câu chữ thay đổi theo ngôn ngữ.
- Dòng cuối: chỉ gửi giá mới 20 nhưng vẫn bị từ chối, vì giá giảm đang là 25.

### Bẫy của cập nhật một phần

Với `partial=True`, `data` chỉ chứa những gì được gửi. So `data["sale_price"] >= data["price"]` sẽ ném `KeyError`, hoặc tệ hơn là bỏ qua quy tắc. Vì vậy `validate` lấy phần thiếu từ `self.instance`.

## Cùng làm (We Do): serializer cho đánh giá

```python
class ReviewSerializer(serializers.ModelSerializer):
    stars = serializers.IntegerField(____=1, ____=5)

    class Meta:
        model = Review
        fields = [____, ____]

    def validate(self, data):
        if data["stars"] <= 2 and not data.get("text"):
            raise serializers.ValidationError({____: "Cho biết điều bạn chưa hài lòng."})
        return ____
```

Gợi ý: trường `product` nên do client gửi trong thân request, hay lấy từ đường dẫn `/products/3/reviews/`?

Đáp án: `min_value`, `max_value`, `"stars"`, `"text"`, `"text"`, `data`. `product` lấy từ đường dẫn và truyền lúc lưu: `serializer.save(product=product)`.

## Tự làm (You Do)

1. Viết test: giá vốn không bao giờ xuất hiện trong JSON.
2. Viết `CategoryWithProductsSerializer` tạo nhóm **kèm** sản phẩm trong một request. Một sản phẩm lỗi thì không tạo gì cả.
3. Viết test cho mọi tổ hợp cập nhật một phần giữa `price` và `sale_price`.

Lời giải bài 2 nằm cuối `serializers.py`: DRF không tự ghi quan hệ lồng nhau, bạn phải viết `create`. Test (`shop/tests.py`):

```python
from django.test import TestCase

from shop.models import Category, Product
from shop.serializers import CategoryWithProductsSerializer, ProductSerializer


class SerializerTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.drink = Category.objects.create(name="Đồ uống")
        cls.tea = Product.objects.create(category=cls.drink, name="Trà", price=30, cost=9)

    def test_cost_stays_inside(self):
        self.assertEqual(set(ProductSerializer(self.tea).data),
                         {"id", "name", "category", "price", "sale_price", "final_price", "reviews"})

    def test_sale_price_rule_covers_every_kind_of_update(self):
        cases = [({"sale_price": 29}, True), ({"sale_price": 30}, False), ({"sale_price": None}, True)]
        for data, expected in cases:
            with self.subTest(data):
                self.assertIs(ProductSerializer(self.tea, data=data, partial=True).is_valid(), expected)
        self.tea.sale_price = 25
        self.assertFalse(ProductSerializer(self.tea, data={"price": 25}, partial=True).is_valid())

    def test_duplicate_name(self):
        serializer = ProductSerializer(data={"name": "Trà", "category": "Đồ uống", "price": 1})
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors["name"][0].code, "unique")

    def test_nested_create_is_all_or_nothing(self):
        serializer = CategoryWithProductsSerializer(data={"name": "Bánh", "products": [
            {"name": "Bánh mì", "price": 20}, {"name": "Bánh mì", "price": 25}]})
        serializer.is_valid(raise_exception=True)
        with self.assertRaises(Exception):
            serializer.save()
        self.assertFalse(Category.objects.filter(name="Bánh").exists())

    def test_nested_errors_point_at_the_item(self):
        serializer = CategoryWithProductsSerializer(data={"name": "Bánh", "products": [{"name": "A", "price": 1}, {"name": "B"}]})
        self.assertFalse(serializer.is_valid())
        errors = serializer.errors["products"]
        self.assertEqual(list(errors), [1])
        self.assertEqual(errors[1]["price"][0].code, "required")
```

# Lỗi hay gặp

1. **`fields = "__all__"`.** `cost` lộ ra ngay, và mọi cột thêm sau này cũng vậy.
2. **Gọi `serializer.data` hoặc `save()` trước `is_valid()`.** DRF ném lỗi. Gọi `is_valid(raise_exception=True)` trước.
3. **Quên `return` trong `validate`.** Serializer báo lỗi khó hiểu, hoặc lưu thiếu dữ liệu.
4. **`depth = 1` cho nhanh.** Nó lồng **mọi** trường của model liên quan, gồm cả những thứ bạn không muốn lộ.
5. **Serializer lồng nhau trên danh sách mà không lấy trước.** Mỗi sản phẩm thêm một câu truy vấn đánh giá. View phải dùng `prefetch_related("reviews")` (bài 015).

# Tóm tắt

- Serializer chuyển model thành JSON và kiểm tra JSON trước khi lưu.
- Luôn liệt kê `fields`.
- `validate_<trường>` cho một trường, `validate` cho nhiều trường, và nhớ trường hợp `partial`.
- Ghi quan hệ lồng nhau thì tự viết `create`, trong một giao dịch.

Bài tiếp theo: `015-drf-viewsets-routers`, biến serializer thành cả bộ API.
