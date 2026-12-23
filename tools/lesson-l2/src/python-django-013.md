title: Mini-project: blog có đăng nhập, bình luận và phân trang
+ https://docs.djangoproject.com/en/6.1/topics/db/managers/#calling-custom-queryset-methods-from-the-manager

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một ứng dụng hoàn chỉnh từ model, form, view, template.
2. Đặt quy tắc "ai thấy bài nào" vào **một** chỗ và dùng lại ở mọi view.
3. Giữ số câu truy vấn cố định dù có nhiều bài và bình luận.
4. Viết test cho bản nháp, bài hẹn giờ, quyền sửa và nội dung độc hại.

# Giải thích

Dự án ghép bài 008 tới 012. Yêu cầu:

1. Ai cũng đọc được bài **đã đăng**, mới nhất trước, 5 bài mỗi trang.
2. Bài có thể là bản nháp hoặc hẹn giờ. Chỉ tác giả thấy chúng.
3. Đăng nhập mới được viết bài và bình luận. Chỉ tác giả được sửa bài của mình.

## Một cột thay cho hai

Trạng thái được suy ra từ `published_at`: trống là nháp, tương lai là hẹn giờ, quá khứ là đã đăng. Nếu có thêm cột `is_published`, hai cột sẽ có lúc mâu thuẫn nhau.

## Quy tắc nằm trong QuerySet

"Đã đăng" xuất hiện ở trang danh sách, trang chi tiết, và khi gửi bình luận. Viết ba lần điều kiện thì sẽ có một chỗ quên bài hẹn giờ. Đặt nó thành phương thức của `QuerySet`, rồi gọi như `Post.objects.published()`.

# Ví dụ

## Ví dụ mẫu (I Do)

`blog/models.py`:

@@code blog/models.py

- Ba phương thức nối tiếp được: `Post.objects.published().for_list()`.
- `for_list` gom mọi thứ trang danh sách cần: tác giả, số bình luận, thứ tự.
- Tác giả `PROTECT`, bình luận `CASCADE` (bài 009).

`blog/views.py`:

@@code blog/views.py

- `PostUpdate` bắt đầu từ `request.user.posts`, nên không thể sửa bài của người khác.
- `add_comment` tìm trong `published()`: không ai bình luận được vào bản nháp, kể cả khi đoán đúng số.
- Bình luận sai thì hiện lại **cùng trang**, có lỗi và chữ đã gõ, mã 422.

Template chi tiết (`blog/post_detail.html`):

@@code blog/templates/blog/post_detail.html

`{{ comment.text }}` tự thoát ký tự HTML. Bình luận chứa `<script>` chỉ hiện thành chữ.

## Cùng làm (We Do): trang của một tác giả

`/authors/lan/` hiện bài đã đăng của Lan. Dùng lại những gì đã có:

```python
class AuthorPosts(ListView):
    template_name = "blog/post_list.html"
    paginate_by = 5

    def get_queryset(self):
        author = ____(User, username=self.kwargs["username"])
        return author.posts.____().____()
```

Gợi ý: `author.posts` cũng là một `PostQuerySet`. Tên không tồn tại thì nên trả về gì?

Đáp án: `get_object_or_404`, `published`, `for_list`. Không phải viết lại điều kiện nào.

## Tự làm (You Do)

1. Viết test trước cho từng yêu cầu ở trên. Đừng quên bài hẹn giờ.
2. Cho phép tác giả xóa bình luận dưới bài của mình, và người bình luận xóa bình luận của chính họ.
3. Thêm tìm kiếm `?q=`, và giữ nó khi sang trang (bài 012).
4. Thêm nút "Đăng ngay" cho bản nháp. Nó phải là `GET` hay `POST`?

Lời giải bài 1 (`blog/tests.py`):

@@code blog/tests.py

`assertNumQueries` canh N+1: 2 câu, dù có 1 hay 1000 bình luận. Bài 2: truy vấn là `Comment.objects.filter(Q(author=user) | Q(post__author=user))`.

Chạy thật: `python manage.py migrate`, `python manage.py createsuperuser`, `python manage.py runserver`.

# Lỗi hay gặp

1. **Chỉ lọc bản nháp ở trang danh sách.** Đoán số trong địa chỉ là đọc được. Test với cả người lạ, người dùng khác và tác giả.
2. **Quên bài hẹn giờ.** Lọc `published_at__isnull=False` cho hiện luôn bài của ngày mai.
3. **`{{ comment.text|safe }}` để hiện xuống dòng.** Mở cửa cho mã độc. Dùng `|linebreaks`, nó vẫn thoát ký tự.
4. **Hai `Count` trên hai quan hệ trong một truy vấn.** Các `JOIN` nhân số hàng lên (bài 008). Thêm `distinct=True`.
5. **Dùng `datetime.now()`.** Django làm việc với giờ có múi giờ. Dùng `timezone.now()`.

# Tóm tắt

- Quy tắc hiển thị thành phương thức của `QuerySet`.
- Trạng thái suy ra từ một cột duy nhất.
- Truy vấn bắt đầu từ người dùng khi sửa hoặc xóa.
- Test đủ ba vai: người lạ, người khác, tác giả.

Bài tiếp theo: `014-drf-serializers`, đưa dữ liệu ra dạng JSON cho ứng dụng khác dùng.
=====QUIZ
# Quiz: Blog

Trả lời mà không mở lại bài.

1. Vì sao không cần cột `is_published`?
2. Lợi ích của `Post.objects.published()` so với viết `filter(...)` ở từng view?
3. Minh mở `/posts/12/`, là bản nháp của Lan. Minh thấy gì? Lan thấy gì?
4. Vì sao `add_comment` tìm bài trong `published()` chứ không phải trong mọi bài?
5. Bình luận chứa `<script>`. Điều gì ngăn nó chạy? Điều gì sẽ làm mất lớp bảo vệ đó?
6. `with self.assertNumQueries(2)` canh lỗi gì?
7. Gửi bình luận trống thì trả về gì, và vì sao không chuyển hướng?
8. Nút "Đăng ngay" nên dùng phương thức HTTP nào?

<details><summary>Đáp án gợi ý</summary>

1. Suy ra được từ `published_at`; hai cột có thể mâu thuẫn.
2. Quy tắc viết một lần, sửa một lần, không view nào quên bài hẹn giờ.
3. Minh nhận 404; Lan thấy bài kèm chữ "(bản nháp)".
4. Để không ai bình luận vào bài chưa đăng bằng cách đoán số.
5. Template tự thoát ký tự HTML. Bộ lọc `|safe` hoặc `mark_safe`.
6. Số câu truy vấn tăng theo số bài hoặc số bình luận (N+1).
7. Trang chi tiết có lỗi, mã 422. Chuyển hướng sẽ mất lỗi và chữ đã gõ.
8. `POST`, vì nó thay đổi dữ liệu.

</details>
