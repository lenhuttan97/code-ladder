title: DRF viewset và router: cả bộ CRUD từ một lớp
+ https://www.django-rest-framework.org/api-guide/viewsets/
+ https://www.django-rest-framework.org/api-guide/filtering/
+ https://www.django-rest-framework.org/api-guide/pagination/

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

## Ví dụ mẫu (I Do)

`shop/views.py`:

@@code shop/views.py

`shop/serializers.py`:

@@code shop/serializers.py

`config/urls.py`:

@@code config/urls.py

Router sinh ra (`routes.py`):

@@out routes.py

- `average_stars` do `annotate` tính trong cơ sở dữ liệu, không phải trong Python.
- `@action(detail=True)` thêm đường dẫn cho **một** sản phẩm; `detail=False` cho cả tập.
- `CategoryViewSet` chỉ ghép hai mixin, nên chỉ có xem danh sách và xóa. Những gì không cần thì không mở.
- `basename` bắt buộc khi viewset không có thuộc tính `queryset`.

Dùng thử (`demo.py`):

@@code demo.py

@@out demo.py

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

@@code shop/tests.py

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
=====QUIZ
# Quiz: Viewset và router

Trả lời mà không mở lại bài.

1. Kể năm thao tác của `ModelViewSet` cùng phương thức HTTP.
2. Vì sao dùng hai serializer khác nhau cho danh sách và chi tiết?
3. API chỉ cho đọc sản phẩm. Kế thừa lớp nào?
4. Viết khai báo cho `POST /orders/5/cancel/`.
5. `detail=True` và `detail=False` khác nhau thế nào ở đường dẫn?
6. Danh sách 50 sản phẩm chạy 102 câu truy vấn. Kiểm tra ở đâu trước?
7. Vì sao nên liệt kê `ordering_fields`?
8. `self.get_object()` làm những gì ngoài việc lấy bản ghi?

<details><summary>Đáp án gợi ý</summary>

1. `list` GET, `create` POST, `retrieve` GET một, `update` PUT / `partial_update` PATCH, `destroy` DELETE.
2. Danh sách cần nhẹ; chi tiết cần đủ. Mỗi cái lấy trước dữ liệu khác nhau.
3. `ReadOnlyModelViewSet`.
4. `@action(detail=True, methods=["post"]) def cancel(self, request, pk): ...`
5. `True` có `{pk}` trong đường dẫn; `False` thì không.
6. `get_queryset`: thiếu `select_related` hoặc `prefetch_related` cho những gì serializer dùng.
7. Để người gọi không sắp theo trường nhạy cảm và suy ra giá trị của nó.
8. Trả 404 khi không có, áp dụng bộ lọc của viewset, kiểm tra quyền trên đối tượng.

</details>
