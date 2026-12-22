# Quiz: Mini-project blog

1. Vì sao `slug` dùng `as_cs` còn `title` dùng `ai_ci`?
2. Xóa một bài viết thì những gì bị xóa theo, những gì ở lại?
3. Vì sao lượt xem ở bảng riêng?
4. `ON DUPLICATE KEY UPDATE id = tags.id` có ý nghĩa gì?
5. `GROUP_CONCAT` làm gì?
6. **Đoán kết quả.** Nhãn đang có `SQL`. Thêm `sql`, `sqL`, `sq l`. Bảng có mấy nhãn?
7. **Tìm lỗi.** Bài không ai xem biến mất khỏi bảng xếp hạng tuần. Điều kiện ngày đặt ở đâu?
8. **Tìm lỗi.** Bình luận mồ côi vẫn ghi được dù cột có `REFERENCES posts (id)`.
9. Tìm "hue" ra "Huế". Tính năng này đến từ đâu?
10. Thêm chức năng "bài viết nháp". Thêm gì vào lược đồ, sửa những truy vấn nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Địa chỉ phải khớp chính xác; tiêu đề cần tìm được khi gõ không dấu.
2. Bình luận, liên kết nhãn, lượt xem bị xóa; nhãn ở lại.
3. Không khóa dòng bài viết ở mỗi lượt đọc, và giữ số liệu theo ngày.
4. Trùng thì giữ nguyên, nhưng vẫn báo các lỗi khác.
5. Nối các giá trị trong nhóm thành một chuỗi.
6. Hai: `SQL` và `sq l`.
7. Trong `WHERE`; phải đặt trong `ON` của `LEFT JOIN`.
8. MySQL bỏ qua khai báo tại cột; phải viết `FOREIGN KEY` riêng.
9. Collation `ai_ci` của cột `title`.
10. Cột `status` hoặc `published_at` (`NULL` là nháp); mọi truy vấn công khai phải lọc theo nó.

</details>
