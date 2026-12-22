# Quiz: Test trong Django

Trả lời mà không mở lại bài.

1. Chọn lớp test: (a) hàm tính thuế; (b) view tạo đơn; (c) kiểm tra khóa hàng giữa hai giao dịch thật.
2. `setUpTestData` khác `setUp` thế nào?
3. Vì sao gửi email trong `transaction.on_commit`?
4. Test kiểm tra email luôn thấy `mail.outbox` rỗng trong `TestCase`. Vì sao? Sửa ra sao?
5. `views.py` có `from orders.services import place_order`. Muốn thay `place_order` trong test của view, vá đường dẫn nào?
6. Sau khi `POST`, `self.tea.stock` vẫn là 5 dù cơ sở dữ liệu là 3. Thiếu gì?
7. Dịch vụ vận chuyển hỏng sau khi đã trừ kho. Điều gì bảo đảm kho được trả lại, và test nào chứng minh?
8. Hai test đạt khi chạy riêng, hỏng khi chạy cùng nhau. Cờ nào của Django giúp tìm loại lỗi này?

<details><summary>Đáp án gợi ý</summary>

1. (a) `SimpleTestCase`; (b) `TestCase`; (c) `TransactionTestCase`.
2. Chạy một lần cho cả lớp, so với trước mỗi test.
3. Để không gửi email cho một đơn bị hủy.
4. `TestCase` không chốt giao dịch thật nên `on_commit` không chạy. `with self.captureOnCommitCallbacks(execute=True)`.
5. `orders.views.place_order`.
6. `self.tea.refresh_from_db()`.
7. `@transaction.atomic`. Test cho dịch vụ ném lỗi rồi kiểm tra kho, đơn và email.
8. `--shuffle`.

</details>
