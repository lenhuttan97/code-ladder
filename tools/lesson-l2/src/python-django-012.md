title: Class-based view: danh sách, chi tiết, tạo, sửa, xóa
+ https://docs.djangoproject.com/en/6.1/topics/class-based-views/generic-editing/
+ https://ccbv.co.uk/

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng `ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`.
2. Ghi đè đúng phương thức để đổi truy vấn hoặc thêm dữ liệu trước khi lưu.
3. Viết mixin để dùng chung một quy tắc, và đặt nó đúng thứ tự.
4. Quyết định khi nào view dạng hàm rõ ràng hơn.

# Giải thích

Bài 010 và 011 viết view bằng hàm. Sau vài màn hình bạn thấy cùng một khuôn: lấy danh sách rồi hiện; lấy một cái hoặc 404; hiện form, kiểm tra, lưu, chuyển hướng.

**Class-based view** gói mỗi khuôn vào một lớp. Bạn khai báo phần khác biệt (`model`, `fields`), và ghi đè một phương thức khi cần làm khác.

| Lớp | Việc | Template mặc định |
|---|---|---|
| `ListView` | danh sách, có phân trang | `recipe_list.html` |
| `DetailView` | một đối tượng hoặc 404 | `recipe_detail.html` |
| `CreateView`, `UpdateView` | form | `recipe_form.html` |
| `DeleteView` | hỏi lại rồi xóa | `recipe_confirm_delete.html` |

## Ghi đè chỗ nào?

- `get_queryset()`: đổi **những hàng nào** được nhìn thấy.
- `form_valid(form)`: thêm dữ liệu ngay trước khi lưu.
- `get_context_data()`: đưa thêm biến cho template.

Luôn gọi `super()` để giữ phần việc có sẵn.

# Ví dụ

## Ví dụ mẫu (I Do)

### Bên dưới là gì?

`compare.py` viết một view từ lớp gốc `View`:

@@code compare.py

@@out compare.py

`as_view()` tạo ra một hàm. Mỗi request có một đối tượng **mới**, nên lưu dữ liệu vào `self` là an toàn. Phương thức HTTP không có hàm tương ứng thì tự trả về 405.

### Công thức nấu ăn

`recipes/views.py`:

@@code recipes/views.py

- `RecipeList` sắp theo `title` **rồi `pk`**, để phân trang ổn định; `select_related` để không bị N+1.
- `form_valid` gắn tác giả là người đang đăng nhập. `author` không có trong `fields`, nên gửi kèm cũng vô ích.
- `CreateView` tự chuyển hướng tới `get_absolute_url()` của model.
- `OwnRecipesMixin` thu hẹp truy vấn. Công thức của người khác nằm ngoài tập đó, nên thành 404.

### Thứ tự kế thừa

`order.py` in thứ tự Python tìm phương thức:

@@out order.py

Mixin đứng **bên trái** nên được hỏi trước. `super().get_queryset()` trong mixin gọi tiếp tới `UpdateView`. Viết `class RecipeUpdate(UpdateView, OwnRecipesMixin)` thì `UpdateView` trả lời trước, và việc kiểm tra bị bỏ qua hoàn toàn mà không có lỗi nào.

## Cùng làm (We Do): trang "Công thức của tôi"

```python
class MyRecipes(____, ListView):
    model = Recipe
    template_name = "recipes/recipe_list.html"
    paginate_by = 20

    def ____(self):
        return super().get_queryset().order_by("title", "pk")
```

Gợi ý: đã có sẵn thứ lọc theo người đăng nhập. Dùng lại nó.

Đáp án: `OwnRecipesMixin`, `get_queryset`.

## Tự làm (You Do)

1. Viết test: Minh gửi `author=<id của Lan>` khi tạo công thức; tác giả vẫn phải là Minh.
2. Viết test: đảo thứ tự kế thừa của `RecipeUpdate` thì test nào hỏng?
3. Đưa thêm tổng số công thức vào template của `RecipeList`.
4. Viết lại `RecipeUpdate` bằng một view dạng hàm. So hai bản: cái nào bạn thấy dễ đọc hơn sau một tuần?

Lời giải bài 1 (`recipes/tests.py`):

@@code recipes/tests.py

## Hàm hay lớp?

- Việc đúng khuôn có sẵn: dùng lớp.
- Luồng riêng nhiều bước, nhiều form trên một trang: viết hàm.
- Phải ghi đè từ ba phương thức trở lên mới ra ý mình muốn: viết hàm.

Trang https://ccbv.co.uk liệt kê mọi phương thức của từng lớp, rất tiện khi cần biết ghi đè chỗ nào.

# Lỗi hay gặp

1. **Mixin đặt bên phải.** Không có lỗi, chỉ có lỗ hổng. Luôn có test cho người không có quyền.
2. **Quên `.as_view()` trong `urls.py`.** Báo lỗi ngay khi khởi động.
3. **`success_url = reverse("recipe-list")`.** Lúc lớp được tạo, danh sách đường dẫn chưa nạp xong. Dùng `reverse_lazy`.
4. **Gán `queryset = Recipe.objects.filter(created__lte=timezone.now())` ở mức lớp.** `now()` chỉ chạy một lần khi khởi động. Đưa vào `get_queryset`.
5. **Phân trang làm mất bộ lọc.** Liên kết `?page=2` bỏ mất `max=60`. Thẻ `{% querystring %}` giữ lại các tham số đang có.

# Tóm tắt

- Mỗi khuôn quen thuộc có một lớp; khai báo phần khác biệt.
- `get_queryset` quyết định ai thấy gì, `form_valid` thêm dữ liệu trước khi lưu.
- Mixin đứng bên trái.
- Phải vặn quá nhiều thì viết hàm.

Bài tiếp theo: `013-project-blog`, ghép mọi thứ thành một trang blog.
=====QUIZ
# Quiz: Class-based view

Trả lời mà không mở lại bài.

1. Chọn lớp cho: trang giỏ hàng nhiều bước; danh sách sản phẩm; trang một sản phẩm; form sửa hồ sơ.
2. `form_valid` chạy lúc nào? Dùng nó để làm gì trong ví dụ này?
3. `class A(UpdateView, OwnRecipesMixin)` sai ở đâu? Có báo lỗi không?
4. Vì sao `success_url` cần `reverse_lazy`?
5. Lưu dữ liệu tạm vào `self` trong một view có bị lẫn giữa hai người dùng không?
6. Danh sách phân trang có một công thức xuất hiện ở cả trang 1 và 2. Thiếu gì?
7. `ListView` cho 50 công thức chạy 52 câu truy vấn. Sửa ở phương thức nào?
8. Khi nào nên viết view dạng hàm?

<details><summary>Đáp án gợi ý</summary>

1. View dạng hàm; `ListView`; `DetailView`; `UpdateView`.
2. Sau khi form hợp lệ, trước khi lưu. Gắn tác giả là người đang đăng nhập.
3. `UpdateView.get_queryset` được dùng trước, việc lọc theo chủ bị bỏ qua. Không báo lỗi.
4. Đường dẫn chưa sẵn sàng khi lớp được định nghĩa.
5. Không: mỗi request có một đối tượng view mới.
6. Thứ tự sắp xếp không duy nhất; thêm `pk`.
7. `get_queryset`, thêm `select_related("author")`.
8. Khi luồng không theo khuôn có sẵn hoặc phải ghi đè quá nhiều.

</details>
