title: DRF serializer: giữa model và JSON
+ https://www.django-rest-framework.org/api-guide/serializers/
+ https://www.django-rest-framework.org/api-guide/relations/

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

## Ví dụ mẫu (I Do): sản phẩm

`shop/models.py`:

@@code shop/models.py

`shop/serializers.py`:

@@code shop/serializers.py

`demo.py`:

@@code demo.py

@@out demo.py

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

@@code shop/tests.py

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
=====QUIZ
# Quiz: DRF serializer

Trả lời mà không mở lại bài.

1. Hai chiều làm việc của serializer là gì?
2. `cost` phải được nhân viên nhập nhưng không hiện cho khách. Nêu một cách làm.
3. Viết quy tắc "tên không được chứa chữ số" cho trường `name`.
4. `PATCH {"price": 10}` lách được quy tắc giá giảm thấp hơn giá gốc. Lỗi nằm ở đâu?
5. Muốn JSON có `"category": "Bánh"` thay vì `"category": 3`. Dùng trường nào?
6. Client nên dựa vào câu chữ hay mã của lỗi? Vì sao?
7. Tạo nhóm kèm 5 sản phẩm, sản phẩm thứ 4 bị trùng tên. Làm sao để không còn lại nhóm trống?
8. `depth = 2` tiện ở đâu, nguy hiểm ở đâu?

<details><summary>Đáp án gợi ý</summary>

1. Model thành dữ liệu để trả ra; dữ liệu nhận vào được kiểm tra rồi thành model.
2. `write_only=True`, hoặc một serializer riêng cho nhân viên.
3. `def validate_name(self, value):` kiểm tra rồi `raise serializers.ValidationError(...)`, cuối cùng `return value`.
4. `validate` chỉ nhìn `data`; phải lấy phần thiếu từ `self.instance`.
5. `SlugRelatedField(slug_field="name", ...)`.
6. Mã: câu chữ thay đổi theo ngôn ngữ và phiên bản.
7. Bọc `create` trong `transaction.atomic`.
8. Đỡ viết serializer con, nhưng lộ mọi trường của model liên quan và dễ gây N+1.

</details>
