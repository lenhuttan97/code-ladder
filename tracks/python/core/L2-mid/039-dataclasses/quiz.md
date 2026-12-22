# Quiz: Dataclass

Trả lời mà không mở lại bài.

1. `@dataclass` tự viết những phương thức nào?
2. Vì sao `tags: list = []` bị từ chối? Viết lại cho đúng.
3. Đoán kết quả: `Money(5) == Money(5)` khi `Money` là dataclass, và khi là lớp thường không có `__eq__`.
4. Bạn cần dùng tọa độ `(x, y)` làm khóa `dict`. Cần tùy chọn nào? Vì sao mặc định không được?
5. Đặt việc kiểm tra "giá phải dương" ở đâu để không thể tạo ra đối tượng sai?
6. `User(name=123)` với `name: str` có báo lỗi khi chạy không? Công cụ nào phát hiện?
7. Tìm lỗi:

   ```python
   @dataclass
   class Item:
       price: int = 0
       name: str
   ```

8. `frozen=True` với trường `tags: list`. `item.tags.append("x")` có chạy không? Muốn chặn thì làm gì?

<details><summary>Đáp án gợi ý</summary>

1. `__init__`, `__repr__`, `__eq__`; thêm so sánh khi `order=True`.
2. Mọi đối tượng sẽ dùng chung danh sách đó. `tags: list = field(default_factory=list)`.
3. `True`; `False` (lớp thường so theo danh tính).
4. `frozen=True`. Có `__eq__` mà không `frozen` thì Python tắt hash.
5. Trong `__post_init__`.
6. Không. mypy hoặc công cụ kiểm tra kiểu tương tự.
7. Trường bắt buộc đứng sau trường có mặc định: `TypeError`. Đưa `name` lên trước.
8. Chạy được: chỉ việc gán lại trường bị chặn. Dùng `tuple`.

</details>
