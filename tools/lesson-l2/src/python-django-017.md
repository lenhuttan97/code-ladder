title: Mini-project: API cho blog
+ https://www.django-rest-framework.org/api-guide/pagination/
+ https://www.django-rest-framework.org/api-guide/throttling/#scopedratethrottle

# Mục tiêu

Sau bài này, người học làm được:

1. Mở API cho một ứng dụng có sẵn, dùng lại quy tắc đã có trong model.
2. Thiết kế đường dẫn lồng nhau cho bình luận của một bài.
3. Đặt quyền khác nhau cho từng thao tác trên cùng tài nguyên.
4. Giới hạn kích thước trang và tần suất gửi bình luận.

# Giải thích

Blog ở bài 013 cần thêm ứng dụng di động. Yêu cầu:

| Thao tác | Ai được |
|---|---|
| đọc bài đã đăng và bình luận | mọi người |
| viết bài, bình luận | đã đăng nhập |
| sửa, đăng, xóa bài | tác giả |
| xóa bình luận | người viết nó, hoặc tác giả bài |

Quy tắc "ai thấy bài nào" đã nằm trong `PostQuerySet.visible_to` từ bài 013. API gọi lại nó. Nếu viết lại trong view, sớm muộn trang web và API sẽ cư xử khác nhau.

## Hai quyết định về đường dẫn

- Bình luận nằm dưới bài: `/api/posts/7/comments/`. Đường dẫn cho biết ngữ cảnh, nên client không phải gửi `post` trong dữ liệu.
- **Đăng bài** là một hành động riêng, `POST /api/posts/7/publish/`, thay vì cho sửa `published_at`. Người dùng không tự lùi ngày đăng được, và gọi hai lần vẫn an toàn.

# Ví dụ

## Ví dụ mẫu (I Do): `blog/api.py`

@@code blog/api.py

- `published_at` chỉ đọc trong serializer; chỉ `publish` đặt được nó.
- `_post()` dùng `visible_to`, nên bản nháp của người khác là 404 ở **mọi** đường dẫn con.
- `get_queryset` của bình luận thu hẹp lại khi xóa: bình luận mà bạn không có quyền xóa thì không tìm thấy.
- `max_page_size = 50` trong `blog/pagination.py` chặn `?page_size=1000000`.
- Giới hạn tần suất chỉ áp dụng cho việc **gửi** bình luận, không áp dụng khi đọc.

`config/urls.py`:

@@code config/urls.py

Phần `(?P<post_pk>\d+)` trong tiền tố của router cho ra đường dẫn lồng nhau mà không cần thư viện thêm.

## Cùng làm (We Do): thu hồi bài

Tác giả đưa bài đã đăng về bản nháp:

```python
@action(detail=True, methods=["post"])
def unpublish(self, request, pk):
    post = self.____()
    post.published_at = ____
    post.save(update_fields=[____])
    return Response(self.get_serializer(post).data)
```

Minh (không phải tác giả) gọi nó thì nhận mã gì, và nhờ dòng nào?

Gợi ý: `get_object` chạy những kiểm tra nào?

Đáp án: `get_object`, `None`, `"published_at"`. 403, vì `get_object` gọi `has_object_permission` của `IsAuthorOrReadOnly`.

## Tự làm (You Do)

1. Viết bảng vai trò × thao tác thành test, gồm cả bản nháp.
2. Viết test: `PATCH published_at` không có tác dụng, và gọi `publish` hai lần giữ nguyên ngày đăng.
3. Viết test: xóa bình luận của bài 8 qua đường dẫn của bài 7 thì 404.
4. Thêm lọc `?author=lan`. Đặt trong `get_queryset` hay trong permission?

Lời giải bài 1 tới 3 (`blog/tests.py`):

@@code blog/tests.py

Bài 4: trong `get_queryset`. Lọc theo mong muốn của người dùng không phải là quyền.

# Lỗi hay gặp

1. **Viết lại quy tắc hiển thị trong API.** Trang web sửa rồi, API thì quên. Dùng chung phương thức của `QuerySet`.
2. **Tìm bình luận mà không kiểm tra bài trong đường dẫn.** `Comment.objects.get(pk=pk)` cho phép chạm vào bình luận của bài bất kỳ, gồm cả bài nháp.
3. **Trả `body` trong danh sách.** 50 bài dài làm phản hồi nặng vài MB. Dùng serializer tóm tắt.
4. **Cho client gửi `author`.** Ai cũng viết bài dưới tên người khác được.
5. **Đặt lớp phân trang chung file với viewset.** Cấu hình trỏ tới `blog.api.SmallPages`, mà `blog.api` lại đang nạp DRF, và DRF cần lớp đó ngay: `Could not import 'blog.api.SmallPages'`. Để nó ở file riêng.
6. **Quên xóa bộ đệm giữa các test.** Giới hạn tần suất đếm trong cache, nên test này ảnh hưởng test kia. `cache.clear()` trong `setUp`.

# Tóm tắt

- API và trang web dùng chung quy tắc trong model.
- Đường dẫn lồng nhau, và mọi truy vấn con đi qua bài cha.
- Hành động có ý nghĩa riêng thì có đường dẫn riêng, gọi lại được mà không sao.
- Phân trang có trần, bình luận có giới hạn tần suất.

Bài tiếp theo: `018-testing`, nhìn lại cách test một ứng dụng Django.
=====QUIZ
# Quiz: API cho blog

Trả lời mà không mở lại bài.

1. Vì sao API gọi `Post.objects.visible_to(user)` thay vì tự viết `filter`?
2. Lợi ích của `POST /posts/7/publish/` so với `PATCH {"published_at": ...}`?
3. Vì sao gọi `publish` hai lần nên cho cùng kết quả?
4. Bình luận số 30 thuộc bài 8. `DELETE /posts/7/comments/30/` trả về gì?
5. Ai được xóa một bình luận? Code thể hiện điều đó ở đâu?
6. `?page_size=1000000` trả về bao nhiêu bài?
7. Vì sao danh sách không có trường `body`?
8. Người dùng gửi `{"author": 3}` khi tạo bài. Chuyện gì xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Một quy tắc cho cả trang web và API, không thể lệch nhau.
2. Máy chủ quyết định ngày đăng, quyền rõ ràng, client không cần biết cột nào phải sửa.
3. Mạng chập chờn khiến client gửi lại; kết quả không được thay đổi.
4. 404.
5. Người viết bình luận và tác giả bài. Trong `get_queryset` khi `action` là `destroy`.
6. Tối đa 50, theo `max_page_size`.
7. Để phản hồi nhẹ; nội dung lấy ở trang chi tiết.
8. Bị bỏ qua: `author` chỉ đọc và được đặt trong `perform_create`.

</details>
