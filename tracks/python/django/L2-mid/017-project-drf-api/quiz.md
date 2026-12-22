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
