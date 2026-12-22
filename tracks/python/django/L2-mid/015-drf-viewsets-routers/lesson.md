---
title: "DRF viewset và router: cả bộ CRUD từ một lớp"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/014-drf-serializers
status: verified
scene3d: null
sources:
  - https://www.django-rest-framework.org/tutorial/6-viewsets-and-routers/
  - https://www.django-rest-framework.org/api-guide/viewsets/
  - https://www.django-rest-framework.org/api-guide/filtering/
  - https://www.django-rest-framework.org/api-guide/pagination/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng CRUD đầy đủ bằng `ModelViewSet` và `DefaultRouter`.
2. Dùng truy vấn và serializer khác nhau cho danh sách và chi tiết.
3. Thêm thao tác riêng bằng `@action`.
4. Bật phân trang, tìm kiếm, sắp xếp, và chỉ mở những thao tác cần thiết.

# Giải thích

Serializer ở bài 014 lo dữ liệu. Còn thiếu đường dẫn và phương thức HTTP. Một tài nguyên thường cần năm thao tác:

| Thao tác | HTTP | `self.action` |
|---|---|---|
| danh sách | `GET /products/` | `list` |
| tạo | `POST /products/` | `create` |
| xem một | `GET /products/3/` | `retrieve` |
| sửa | `PUT`, `PATCH /products/3/` | `update`, `partial_update` |
| xóa | `DELETE /products/3/` | `destroy` |

**ViewSet** gom cả năm vào một lớp. **Router** đọc lớp đó và sinh ra đường dẫn. Ý tưởng giống class-based view của bài 012, dành cho API.

## Danh sách khác chi tiết

Danh sách 20 sản phẩm không cần kèm mọi đánh giá; trang chi tiết thì cần. Dùng `self.action` để chọn serializer nhẹ hay đầy đủ, và lấy trước đúng dữ liệu mà serializer đó dùng.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`shop/views.py`:

```python
from django.db.models import Avg, ProtectedError, QuerySet
from rest_framework import filters, mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from shop.models import Category, Product
from shop.serializers import (
    CategorySerializer, ProductDetailSerializer, ProductListSerializer, ReviewSerializer,
)


class ProductViewSet(viewsets.ModelViewSet):
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "category__name"]
    ordering_fields = ["price", "name"]
    ordering = ["id"]

    def get_queryset(self) -> QuerySet[Product]:
        products = Product.objects.select_related("category").annotate(average_stars=Avg("reviews__stars"))
        return products.prefetch_related("reviews") if self.action == "retrieve" else products

    def get_serializer_class(self):
        return ProductDetailSerializer if self.action == "retrieve" else ProductListSerializer

    @action(detail=True, methods=["post"], serializer_class=ReviewSerializer)
    def review(self, request: Request, pk: str) -> Response:
        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(product=self.get_object())
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False)
    def cheapest(self, request: Request) -> Response:
        products = self.get_queryset().order_by("price", "id")[:3]
        return Response(ProductListSerializer(products, many=True).data)


class CategoryViewSet(mixins.ListModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = Category.objects.order_by("name")
    serializer_class = CategorySerializer

    def destroy(self, request: Request, *args: object, **kwargs: object) -> Response:
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({"detail": "nhóm còn sản phẩm"}, status=status.HTTP_409_CONFLICT)
```

`shop/serializers.py`:

```python
from rest_framework import serializers

from shop.models import Category, Product, Review


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class ReviewSerializer(serializers.ModelSerializer):
    stars = serializers.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Review
        fields = ["id", "stars", "text"]


class ProductListSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(slug_field="name", queryset=Category.objects.all())
    average_stars = serializers.FloatField(read_only=True)

    class Meta:
        model = Product
        fields = ["id", "name", "category", "price", "average_stars"]


class ProductDetailSerializer(ProductListSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta(ProductListSerializer.Meta):
        fields = [*ProductListSerializer.Meta.fields, "reviews"]
```

`config/urls.py`:

```python
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from shop import views

router = DefaultRouter()
router.register("products", views.ProductViewSet, basename="product")
router.register("categories", views.CategoryViewSet)

urlpatterns = [path("api/", include(router.urls))]
```

Router sinh ra (`routes.py`):

```
GET/POST               ^products/$
GET                    ^products/cheapest/$
GET/PUT/PATCH/DELETE   ^products/(?P<pk>[^/.]+)/$
POST                   ^products/(?P<pk>[^/.]+)/review/$
GET                    ^categories/$
DELETE                 ^categories/(?P<pk>[^/.]+)/$
```

- `average_stars` do `annotate` tính trong cơ sở dữ liệu, không phải trong Python.
- `@action(detail=True)` thêm đường dẫn cho **một** sản phẩm; `detail=False` cho cả tập.
- `CategoryViewSet` chỉ ghép hai mixin, nên chỉ có xem danh sách và xóa. Những gì không cần thì không mở.
- `basename` bắt buộc khi viewset không có thuộc tính `queryset`.

Dùng thử (`demo.py`):

```python
import setup_demo  # noqa: F401
from rest_framework.test import APIClient

from shop.models import Category

for name in ("Đồ uống", "Bánh"):
    Category.objects.create(name=name)
client = APIClient()

for name, price in (("Trà", 30), ("Cà phê", 35), ("Sữa", 25)):
    print(client.post("/api/products/", {"name": name, "price": price, "category": "Đồ uống"}).status_code, end=" ")
print()
client.post("/api/products/1/review/", {"stars": 4})
client.post("/api/products/1/review/", {"stars": 5})

page = client.get("/api/products/").json()
print(page["count"], page["next"], page["results"][0])
print([p["name"] for p in client.get("/api/products/?ordering=-price").json()["results"]])
print([p["name"] for p in client.get("/api/products/?search=phê").json()["results"]])
print(client.get("/api/products/1/").json()["reviews"])
print(client.patch("/api/products/1/", {"price": 28}).json()["price"], client.delete("/api/products/2/").status_code)
print(client.delete("/api/categories/1/").json(), client.put("/api/categories/1/", {}).status_code)
```

```
201 201 201 
3 http://testserver/api/products/?page=2 {'id': 1, 'name': 'Trà', 'category': 'Đồ uống', 'price': 30, 'average_stars': 4.5}
['Cà phê', 'Trà']
['Cà phê']
[{'id': 1, 'stars': 4, 'text': ''}, {'id': 2, 'stars': 5, 'text': ''}]
28 204
{'detail': 'nhóm còn sản phẩm'} 405
```

Phân trang, tìm kiếm và sắp xếp hoạt động chỉ nhờ khai báo. `PUT` vào nhóm trả về 405.

## Cùng làm (We Do): đánh dấu hết hàng

```python
@action(detail=____, methods=[____])
def sold_out(self, request, pk):
    product = self.____()
    product.stock = 0
    product.save(update_fields=["stock"])
    return Response(status=status.____)
```

1. Đường dẫn sinh ra là gì?
2. Vì sao dùng `self.get_object()` thay vì `Product.objects.get(pk=pk)`?

Gợi ý: phương thức đó còn làm thêm việc gì ngoài tìm bản ghi? (Bài 016 sẽ cần đến.)

Đáp án: `True`, `"post"`, `get_object`, `HTTP_204_NO_CONTENT`. Đường dẫn `products/{pk}/sold_out/`. `get_object` tự trả 404, dùng đúng `get_queryset`, và kiểm tra quyền trên đối tượng.

## Tự làm (You Do)

1. Viết test bằng `assertNumQueries`: danh sách và chi tiết đều chỉ 2 câu truy vấn.
2. Thêm lọc `?min_price=20` trong `get_queryset`. Người dùng gửi `min_price=abc` thì sao?
3. Viết test cho `?ordering=cost`. Vì sao không được cho phép sắp theo giá vốn?
4. Đổi sang `CursorPagination`. Phản hồi khác gì?

Lời giải bài 1 và 3 (`shop/tests.py`):

```python
from django.urls import reverse
from rest_framework.test import APITestCase

from shop.models import Category, Product


class ProductApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.drink = Category.objects.create(name="Đồ uống")
        cls.products = [Product.objects.create(category=cls.drink, name=f"P{n}", price=10 * n) for n in range(1, 6)]
        for product in cls.products:
            for stars in (3, 5):
                product.reviews.create(stars=stars)

    def test_list_uses_two_queries(self):
        with self.assertNumQueries(2):
            data = self.client.get(reverse("product-list")).json()
        self.assertEqual((data["count"], len(data["results"])), (5, 2))
        self.assertEqual(data["results"][0]["average_stars"], 4)
        self.assertNotIn("reviews", data["results"][0])

    def test_detail_uses_two_queries(self):
        with self.assertNumQueries(2):
            data = self.client.get(reverse("product-detail", args=[self.products[0].pk])).json()
        self.assertEqual(len(data["reviews"]), 2)

    def test_unknown_ordering_is_ignored(self):
        names = [item["name"] for item in self.client.get("/api/products/?ordering=cost").json()["results"]]
        self.assertEqual(names, ["P1", "P2"])

    def test_review(self):
        url = reverse("product-review", args=[self.products[0].pk])
        self.assertEqual(self.client.post(url, {"stars": 6}).status_code, 400)
        self.assertEqual(self.client.post(url, {"stars": 1}).status_code, 201)
        self.assertEqual(self.client.post("/api/products/999/review/", {"stars": 1}).status_code, 404)
        self.assertEqual(self.products[0].reviews.count(), 3)

    def test_category_with_products_cannot_be_deleted(self):
        url = reverse("category-detail", args=[self.drink.pk])
        self.assertEqual(self.client.delete(url).status_code, 409)
        Product.objects.all().delete()
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_cheapest(self):
        self.assertEqual([p["name"] for p in self.client.get(reverse("product-cheapest")).json()], ["P1", "P2", "P3"])
```

Bài 3: sắp theo giá vốn cho phép suy ra thứ tự giá vốn, dù con số không hiện ra. `ordering_fields` là danh sách cho phép.

# Lỗi hay gặp

1. **`queryset = Product.objects.all()` cùng serializer lồng nhau.** N+1 ngay ở trang danh sách.
2. **`ModelViewSet` cho mọi thứ.** Tự nhiên có `DELETE /users/5/`. Ghép mixin, hoặc dùng `ReadOnlyModelViewSet`.
3. **Không đặt thứ tự khi phân trang.** Django cảnh báo `UnorderedObjectListWarning`, và phần tử có thể lặp giữa các trang.
4. **Không đặt `ordering_fields`.** DRF cho sắp theo mọi trường đọc được của serializer; liệt kê rõ vẫn an toàn hơn.
5. **Quên dấu `/` cuối.** `POST /api/products` báo lỗi vì Django không chuyển hướng được `POST`. Đường dẫn của router mặc định có `/` ở cuối.
6. **Để lỗi `ProtectedError` thành 500.** Đổi nó thành 409 với lời giải thích.

# Tóm tắt

- `ModelViewSet` cho năm thao tác; router sinh đường dẫn.
- `get_queryset` và `get_serializer_class` chọn theo `self.action`.
- `@action` cho việc ngoài CRUD.
- Chỉ mở thao tác cần thiết, luôn phân trang có thứ tự.

Bài tiếp theo: `016-drf-auth-permissions`, ai được gọi những thao tác này.
