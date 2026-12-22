---
title: "Class-based view: danh sách, chi tiết, tạo, sửa, xóa"
track: python/django
level: L2
prereqs:
  - tracks/python/django/L2-mid/010-forms
  - tracks/python/core/L1-junior/028-inheritance
status: verified
scene3d: null
sources:
  - https://docs.djangoproject.com/en/5.2/topics/class-based-views/
  - https://docs.djangoproject.com/en/6.1/topics/class-based-views/generic-editing/
  - https://ccbv.co.uk/
video:
  youtube: null
  tiktok: null
---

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

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

### Bên dưới là gì?

`compare.py` viết một view từ lớp gốc `View`:

```python
import setup_demo  # noqa: F401
from django.http import HttpRequest, HttpResponse
from django.test import RequestFactory
from django.views import View


class Hello(View):
    greeting = "Chào"

    def get(self, request: HttpRequest, name: str) -> HttpResponse:
        return HttpResponse(f"{self.greeting} {name}")


factory = RequestFactory()
print(Hello.as_view()(factory.get("/"), name="Lan").content.decode())
print(Hello.as_view(greeting="Xin chào")(factory.get("/"), name="Lan").content.decode())
response = Hello.as_view()(factory.post("/"), name="Lan")
print(response.status_code, response.headers["Allow"])
```

```
Chào Lan
Xin chào Lan
405 GET, HEAD, OPTIONS
```

`as_view()` tạo ra một hàm. Mỗi request có một đối tượng **mới**, nên lưu dữ liệu vào `self` là an toàn. Phương thức HTTP không có hàm tương ứng thì tự trả về 405.

### Công thức nấu ăn

`recipes/views.py`:

```python
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import QuerySet
from django.forms import ModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from recipes.models import Recipe


class RecipeList(ListView):
    model = Recipe
    paginate_by = 2

    def get_queryset(self) -> QuerySet[Recipe]:
        recipes = super().get_queryset().select_related("author").order_by("title", "pk")
        minutes = self.request.GET.get("max", "")
        return recipes.filter(minutes__lte=int(minutes)) if minutes.isdecimal() else recipes


class RecipeDetail(DetailView):
    model = Recipe


class OwnRecipesMixin(LoginRequiredMixin):
    """Limit a view to the recipes of the signed-in user; others get 404."""

    def get_queryset(self) -> QuerySet[Recipe]:
        return super().get_queryset().filter(author=self.request.user)


class RecipeCreate(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Recipe
    fields = ["title", "minutes"]
    success_message = "Đã lưu %(title)s."

    def form_valid(self, form: ModelForm) -> HttpResponse:
        form.instance.author = self.request.user
        return super().form_valid(form)


class RecipeUpdate(OwnRecipesMixin, UpdateView):
    model = Recipe
    fields = ["title", "minutes"]


class RecipeDelete(OwnRecipesMixin, DeleteView):
    model = Recipe
    success_url = reverse_lazy("recipe-list")
```

- `RecipeList` sắp theo `title` **rồi `pk`**, để phân trang ổn định; `select_related` để không bị N+1.
- `form_valid` gắn tác giả là người đang đăng nhập. `author` không có trong `fields`, nên gửi kèm cũng vô ích.
- `CreateView` tự chuyển hướng tới `get_absolute_url()` của model.
- `OwnRecipesMixin` thu hẹp truy vấn. Công thức của người khác nằm ngoài tập đó, nên thành 404.

### Thứ tự kế thừa

`order.py` in thứ tự Python tìm phương thức:

```
RecipeUpdate -> OwnRecipesMixin -> LoginRequiredMixin -> AccessMixin -> UpdateView -> SingleObjectTemplateResponseMixin -> TemplateResponseMixin -> BaseUpdateView
```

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

```python
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from recipes.models import Recipe


class RecipeViewsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh = (User.objects.create_user(name) for name in ("lan", "minh"))
        for title, minutes in (("Phở", 180), ("Bún", 60), ("Cơm", 30)):
            Recipe.objects.create(author=cls.lan, title=title, minutes=minutes)
        cls.pho = Recipe.objects.get(title="Phở")

    def titles(self, url):
        return [recipe.title for recipe in self.client.get(url).context["recipe_list"]]

    def test_list_pages_and_filter(self):
        self.assertEqual(self.titles("/"), ["Bún", "Cơm"])
        self.assertEqual(self.titles("/?page=2"), ["Phở"])
        self.assertEqual(self.titles("/?max=60"), ["Bún", "Cơm"])
        self.assertEqual(self.titles("/?max=abc"), ["Bún", "Cơm"])
        self.assertContains(self.client.get("/?max=200"), "max=200&amp;page=2")

    def test_list_uses_a_fixed_number_of_queries(self):
        with self.assertNumQueries(2):
            self.client.get("/")

    def test_author_is_the_signed_in_user(self):
        self.client.force_login(self.minh)
        response = self.client.post("/new/", {"title": "Chè", "minutes": 20, "author": self.lan.pk}, follow=True)
        self.assertEqual(Recipe.objects.get(title="Chè").author, self.minh)
        self.assertContains(response, "Đã lưu Chè.")

    def test_strangers_and_other_users_cannot_change_a_recipe(self):
        for name in ("recipe-update", "recipe-delete"):
            url = reverse(name, args=[self.pho.pk])
            self.client.logout()
            self.assertRedirects(self.client.post(url), f"/login/?next={url}", fetch_redirect_response=False)
            self.client.force_login(self.minh)
            self.assertEqual(self.client.post(url, {"title": "x", "minutes": 1}).status_code, 404)
        self.pho.refresh_from_db()
        self.assertEqual(self.pho.title, "Phở")

    def test_owner_updates_and_deletes(self):
        self.client.force_login(self.lan)
        response = self.client.post(f"/{self.pho.pk}/edit/", {"title": "Phở bò", "minutes": 200})
        self.assertRedirects(response, self.pho.get_absolute_url())
        self.assertRedirects(self.client.post(f"/{self.pho.pk}/delete/"), "/")
        self.assertFalse(Recipe.objects.filter(pk=self.pho.pk).exists())
```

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
