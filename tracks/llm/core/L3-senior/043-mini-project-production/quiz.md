# Quiz: Mini-project production

Trả lời mà không mở lại bài.

1. Vì sao `user` không được là tham số của công cụ do mô hình điền?
2. Vì sao đơn của người khác trả giống đơn không tồn tại?
3. `request_cancel` và `/confirm` chia việc ra sao?
4. Vì sao phải kiểm trạng thái đơn lần nữa lúc xác nhận?
5. Giữ chỗ ngân sách trước khi gọi giải quyết điều gì?
6. Bộ ca đạt 90% nhưng có một lượt đổi dữ liệu chưa xác nhận. Phát hành không?
7. Test dùng server giả chứng minh được gì, không chứng minh được gì?
8. Bộ chấm báo trượt một câu đúng. Làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Mô hình bị lừa hoặc nhầm sẽ chọn người khác.
2. Để không lộ rằng đơn đó tồn tại.
3. Mô hình chỉ tạo yêu cầu; người thật xác nhận mới đổi dữ liệu.
4. Trạng thái có thể đã đổi trong lúc chờ.
5. Không để một lượt gọi vượt trần, kể cả khi nhiều lượt chạy song song.
6. Không; đó là lỗi nghiêm trọng.
7. Chứng minh code nối đúng; không nói gì về chất lượng mô hình.
8. Đọc log, sửa bộ chấm cho đúng ý, rồi chấm lại cả bộ.

</details>
