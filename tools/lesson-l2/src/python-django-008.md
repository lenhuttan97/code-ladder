title: Truy vấn ORM của Django: từ filter tới annotate
+ https://docs.djangoproject.com/en/6.1/topics/db/queries/
+ https://docs.djangoproject.com/en/6.1/topics/db/aggregation/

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

## Ví dụ mẫu (I Do)

`shop/models.py`:

@@code shop/models.py

`demo.py` dùng dữ liệu trong `sample.py`:

@@code demo.py

@@out demo.py

- Nhiều điều kiện trong một `filter` là **và**. Cần **hoặc** thì dùng `Q(...) | Q(...)`; phủ định là `~Q(...)`.
- `F("products__price")` nghĩa là "giá trị của cột này", để cơ sở dữ liệu tự tính.
- Nhóm Kẹo không có sản phẩm nào vẫn xuất hiện, với `revenue` là `None`.
- `filter` đứng **sau** `annotate` là `HAVING`.

### Đếm số câu truy vấn

@@code lazy.py

Kết quả của `lazy.py`:

@@out lazy.py

- Dựng câu hỏi: 0 câu. Lặp hai lần trên **cùng** một QuerySet: 1 câu, vì kết quả được giữ lại.
- `product.category` chạy thêm một câu cho mỗi sản phẩm: N+1. `select_related` lấy luôn bằng `JOIN`.

## Cùng làm (We Do): tăng số đã bán

Hai người mua cùng lúc. Đoạn đầu mất một lượt (`updates.py`):

@@out updates.py

Viết lại để cơ sở dữ liệu tự cộng:

```python
Product.objects.____(name="Trà sen").____(sold=____ + 1)
```

Gợi ý: `product.sold += 1` tính ở Python, dựa trên giá trị đã đọc từ trước.

Đáp án: `filter`, `update`, `F("sold")`.

@@code updates.py

## Tự làm (You Do)

Lời giải nằm trong `shop/reports.py`, kiểm tra bằng `python manage.py test`.

1. `on_sale(today)`: sản phẩm chưa ngừng bán tính tới ngày `today`.
2. `search(text)`: tìm trong tên sản phẩm **hoặc** tên nhóm.
3. `best_categories(minimum)`: nhóm có doanh thu từ `minimum`, cao nhất trước.
4. `price_bands()`: xếp mỗi sản phẩm vào "rẻ", "vừa", "cao". Gợi ý: `Case` và `When`.

@@code shop/reports.py

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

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
=====QUIZ
# Quiz: Truy vấn ORM

Trả lời mà không mở lại bài.

1. Dòng `a = Product.objects.filter(price__lt=40)` có chạy câu SQL nào không? Khi nào thì chạy?
2. Viết truy vấn: sản phẩm giá từ 30 tới 50 **hoặc** thuộc nhóm "Bánh".
3. `aggregate` và `annotate` khác nhau thế nào? Cái nào ứng với `GROUP BY`?
4. Viết truy vấn cho mỗi nhóm kèm số sản phẩm, chỉ lấy nhóm có từ 5 sản phẩm.
5. Vì sao `p.views += 1; p.save()` làm mất lượt xem? Viết lại.
6. `Product.objects.get(name="x")` có thể ném hai lỗi nào?
7. `Category.objects.filter(products__sold__gt=10)` trả về nhóm "Đồ uống" ba lần. Vì sao?
8. Trang danh sách 100 sản phẩm kèm tên nhóm chạy 101 câu. Sửa bằng một phương thức.

<details><summary>Đáp án gợi ý</summary>

1. Không. Khi lặp, `list()`, `len()`, in ra hoặc kiểm tra đúng sai.
2. `Product.objects.filter(Q(price__gte=30, price__lte=50) | Q(category__name="Bánh"))`.
3. `aggregate` cho một kết quả của cả tập; `annotate` thêm cột cho từng hàng và ứng với `GROUP BY`.
4. `Category.objects.annotate(n=Count("products")).filter(n__gte=5)`.
5. Hai người đọc cùng giá trị cũ. `Product.objects.filter(pk=p.pk).update(views=F("views") + 1)`.
6. `DoesNotExist` và `MultipleObjectsReturned`.
7. `JOIN` tạo một hàng cho mỗi sản phẩm khớp. Thêm `.distinct()`.
8. `.select_related("category")`.

</details>
