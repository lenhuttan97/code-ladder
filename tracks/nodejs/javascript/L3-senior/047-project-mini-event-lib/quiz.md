# Quiz: Thư viện sự kiện nhỏ

Trả lời mà không mở lại bài.

1. Event emitter giúp hàm đặt hàng điều gì so với gọi thẳng hàm gửi thư?
2. Vì sao phải chép danh sách listener trước khi gọi chúng?
3. Listener thứ nhất ném lỗi. Nêu hai cách xử lý, và cách thư viện trong bài chọn.
4. Viết interface cho hai sự kiện: `login` mang tên người dùng, `logout` không mang gì.
5. Phần nào của chữ ký khiến `emit('orderplaced', ...)` bị `tsc` báo lỗi?
6. Vì sao `on` nên trả về hàm gỡ?
7. `emit` gọi listener đồng bộ hay bất đồng bộ? Hậu quả khi một listener chậm?
8. Cần biết tổng tiền sau thuế. Phát sự kiện `calculateTax` có hợp lý không?

<details><summary>Đáp án gợi ý</summary>

1. Không cần biết ai quan tâm; thêm tính năng không phải sửa nó.
2. Listener có thể tự gỡ hoặc thêm listener khác; sửa danh sách đang duyệt làm sót phần tử.
3. Dừng ngay, hoặc chạy hết rồi báo gộp. Bài chọn cách sau, với `AggregateError`.
4. `interface AuthEvents { login: string; logout: undefined }`.
5. `K extends keyof Events`.
6. Người dùng cầm sẵn cách dọn dẹp; tránh rò rỉ bộ nhớ.
7. Đồng bộ. Nơi gọi `emit` bị chặn cho tới khi listener xong.
8. Không. Cần kết quả thì gọi hàm; sự kiện chỉ để thông báo.

</details>
