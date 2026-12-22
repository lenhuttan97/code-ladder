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
