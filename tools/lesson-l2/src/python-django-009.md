title: Quan hệ giữa model: 1-n, n-n, 1-1 và chuyện xóa
+ https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.on_delete
+ https://docs.djangoproject.com/en/6.1/ref/models/querysets/#prefetch-related

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn `ForeignKey`, `ManyToManyField` hay `OneToOneField` từ câu hỏi "một A có mấy B?".
2. Đi theo quan hệ từ cả hai phía bằng `related_name`.
3. Chọn `on_delete` theo hậu quả mong muốn khi xóa.
4. Lưu thêm thông tin vào quan hệ n-n bằng model trung gian.

# Giải thích

`database/core#016` đã dạy đặt khóa ngoại và bảng nối. Django viết các quyết định đó thành trường:

| Quan hệ | Trường | Đặt ở |
|---|---|---|
| 1-n: một tác giả, nhiều sách | `ForeignKey` | phía "nhiều" (`Book`) |
| n-n: sách và nhãn | `ManyToManyField` | một trong hai phía; Django tự tạo bảng nối |
| 1-1: tài khoản và hồ sơ | `OneToOneField` | phía phụ thuộc (`Profile`) |

`related_name="books"` đặt tên cho đường đi ngược: `author.books.all()`. Hai khóa ngoại cùng trỏ tới một model thì bắt buộc phải có hai `related_name` khác nhau.

## `on_delete`: xóa cha thì con ra sao?

Django bắt bạn trả lời câu này cho mọi khóa ngoại:

| Giá trị | Khi xóa cha | Dùng cho |
|---|---|---|
| `PROTECT` | từ chối xóa | dữ liệu quan trọng: tác giả còn sách, khách còn đơn hàng |
| `CASCADE` | xóa luôn con | con vô nghĩa khi không có cha: bình luận của bài viết |
| `SET_NULL` | để trống, cần `null=True` | con vẫn có nghĩa: sách mất người biên tập |

Không chắc thì chọn `PROTECT`. Bị từ chối còn sửa được; bị xóa dây chuyền thì không.

# Ví dụ

## Ví dụ mẫu (I Do): thư viện

`library/models.py`:

@@code library/models.py

- `Loan` là **model trung gian** (`through`): quan hệ n-n giữa sách và người đọc, kèm ngày mượn và ngày trả.
- `UniqueConstraint` có `condition`: mỗi cuốn sách chỉ có một lượt mượn **chưa trả**. Quy tắc nằm trong cơ sở dữ liệu, nên hai người bấm cùng lúc cũng không lách được.
- Trỏ tới người dùng bằng `settings.AUTH_USER_MODEL`, không nhập `User` trực tiếp trong model.

`demo.py`:

@@code demo.py

@@out demo.py

Dòng cuối cho biết `CASCADE` đã xóa những gì: cuốn sách, lượt mượn, và các dòng trong bảng nối nhãn.

### Lấy trước quan hệ nhiều

`select_related` (bài 008) dùng `JOIN`, chỉ hợp với quan hệ tới **một** đối tượng. Với quan hệ tới **nhiều**, dùng `prefetch_related`:

@@code prefetch.py

Kết quả của `prefetch.py`:

@@out prefetch.py

Dòng thứ ba là cái bẫy: gọi `.filter()` trên quan hệ đã lấy trước sẽ tạo câu truy vấn **mới** cho từng cuốn sách. Lọc ngay trong đối tượng `Prefetch`.

## Cùng làm (We Do): chọn `on_delete`

| Quan hệ | `on_delete` |
|---|---|
| `Comment.post`: bình luận thuộc bài viết | ____ |
| `Invoice.customer`: hóa đơn của khách | ____ |
| `Task.assignee`: người được giao việc | ____ |

Gợi ý: với mỗi dòng, hỏi "xóa cha rồi, con còn ý nghĩa gì không? Có ai cần nó không, kể cả kế toán?".

Đáp án: `CASCADE`; `PROTECT`; `SET_NULL`.

## Tự làm (You Do)

Lời giải nằm trong `library/services.py`.

1. `borrow(book, reader, today)`: cho mượn, và ném `AlreadyBorrowed` khi sách đang được mượn. Đừng hỏi trước bằng `exists()`; vì sao?
2. `available_books()`: sách không có lượt mượn nào chưa trả.
3. `books_with_all_tags("easy", "new")`: sách có **đủ** mọi nhãn, không phải có một trong các nhãn.

@@code library/services.py

Bài 1: giữa `exists()` và `create()`, người khác có thể chen vào. Bài 3: `filter(tags__name="easy", tags__name="new")` là không thể, vì một nhãn không thể có hai tên; mỗi `filter` riêng tạo một `JOIN` riêng.

# Lỗi hay gặp

1. **`CASCADE` theo thói quen.** Xóa một khách hàng làm bay luôn mọi hóa đơn.
2. **`Reverse accessor ... clashes`.** Hai khóa ngoại tới cùng một model mà không có `related_name`. Đặt tên cho cả hai.
3. **Bắt `IntegrityError` mà không có `transaction.atomic()`.** Trong một giao dịch lớn hơn, như trong test, mọi truy vấn sau đó báo `TransactionManagementError`. Bọc phần có thể lỗi trong `atomic()`.
4. **`user.profile` khi chưa có hồ sơ.** Ném `RelatedObjectDoesNotExist`, không phải trả về `None`.
5. **`book.tags.add(...)` khi `book` chưa lưu.** Bảng nối cần `id`, nên phải `save()` trước.

# Tóm tắt

- 1-n là `ForeignKey` ở phía nhiều; n-n là `ManyToManyField`; 1-1 là `OneToOneField`.
- `on_delete` là quyết định nghiệp vụ; mặc định nên nghĩ tới `PROTECT`.
- Quan hệ có thêm thông tin thì dùng model trung gian.
- `select_related` cho quan hệ tới một, `prefetch_related` cho quan hệ tới nhiều.

Bài tiếp theo: `010-forms`, nhận dữ liệu từ người dùng một cách an toàn.
=====QUIZ
# Quiz: Quan hệ giữa model

Trả lời mà không mở lại bài.

1. Khóa học có nhiều học viên, học viên học nhiều khóa, cần lưu ngày ghi danh. Khai báo thế nào?
2. `related_name` để làm gì? Khi nào bắt buộc?
3. Chọn `on_delete` cho `OrderItem.order` và `OrderItem.product`. Giải thích.
4. `SET_NULL` cần thêm điều kiện gì ở trường?
5. `select_related("tags")` với `tags` là n-n báo lỗi. Dùng gì thay thế?
6. Đã `prefetch_related("tags")` mà vẫn thấy N+1. Nghi ngờ dòng code nào?
7. Bảo đảm mỗi cuốn sách chỉ có một lượt mượn đang mở, kể cả khi hai người bấm cùng lúc. Đặt quy tắc ở đâu?
8. `user.profile` ném lỗi với vài người dùng. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. `ManyToManyField(..., through="Enrollment")`, với model `Enrollment` có hai khóa ngoại và ngày.
2. Đặt tên cho đường đi ngược. Bắt buộc khi hai trường cùng trỏ tới một model.
3. `order`: `CASCADE`, vì dòng hàng vô nghĩa khi không có đơn. `product`: `PROTECT`, để không mất lịch sử bán hàng.
4. `null=True`.
5. `prefetch_related`.
6. `.filter(...)` hoặc `.order_by(...)` trên quan hệ đã lấy trước.
7. `UniqueConstraint` có điều kiện trong cơ sở dữ liệu.
8. Họ chưa có hồ sơ; quan hệ 1-1 không tự tạo bản ghi.

</details>
