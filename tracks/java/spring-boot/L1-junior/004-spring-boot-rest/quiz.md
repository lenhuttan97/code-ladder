# Quiz: REST API

Trả lời mà không mở lại bài.

1. `@RestController` khác `@Controller` ở đâu?
2. Ba annotation lấy dữ liệu từ request?
3. Tạo mới thành công trả mã nào và header nào?
4. `ResponseEntity.of(Optional.empty())` cho gì?
5. Body JSON cụt. Ai trả 400?
6. `PUT` thiếu trường `email`. Kết quả?
7. Trả `null` khi không tìm thấy có vấn đề gì?
8. Vì sao tách `NewBook` khỏi `Book`?

<details><summary>Đáp án gợi ý</summary>

1. Giá trị trả về là body, không phải tên view.
2. `@PathVariable`, `@RequestParam`, `@RequestBody`.
3. 201 và `Location`.
4. 404.
5. Spring, trước khi gọi phương thức.
6. `email` thành `null`. Sai thường gặp: giữ giá trị cũ.
7. Trả 200 rỗng, khách không biết là không có.
8. Khách không được đặt `id` và trường do server quản.

</details>
