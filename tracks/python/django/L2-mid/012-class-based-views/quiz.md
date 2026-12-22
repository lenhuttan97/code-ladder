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
