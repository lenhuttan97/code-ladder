# Quiz: Phân lớp và DTO

Trả lời mà không mở lại bài.

1. Xếp vào lớp: câu `SELECT`, mã trạng thái 404, "đơn trên 500 nghìn được miễn phí ship", đọc JSON.
2. Vì sao interface `UserRepository` nằm ở lớp nghiệp vụ mà không ở lớp lưu trữ?
3. Entity và DTO khác nhau ở hai điểm nào?
4. API trả `User` có trường `resetToken`. Lỗi này lọt vào bằng cách nào mà không ai sửa API?
5. Khách gửi `{"name": "A", "role": "ADMIN"}` tới API sửa hồ sơ. Thiết kế nào chặn được?
6. PATCH gửi `{"phone": null}` và PATCH không có `phone`. Có nên xử lý giống nhau không?
7. `OrderResponse` chứa `List<OrderLineEntity>`. Vấn đề gì?
8. Khi nào không cần thêm một tầng DTO nữa?

<details><summary>Đáp án gợi ý</summary>

1. Lưu trữ; giao tiếp; nghiệp vụ; giao tiếp.
2. Nghiệp vụ nói nó cần gì; phần lưu trữ thay được mà không sửa luật.
3. Entity có định danh và luật; DTO chỉ mang dữ liệu qua ranh giới.
4. Ai đó thêm trường vào entity, và thư viện JSON tự ghi ra.
5. DTO vào chỉ có `name`; `role` bị bỏ qua.
6. Không. Một bên là yêu cầu xóa, bên kia là không đổi.
7. Entity lồng bên trong vẫn lộ mọi trường.
8. Khi hình dạng giống hệt nhau và cả hai đều ở bên trong ranh giới.

</details>
