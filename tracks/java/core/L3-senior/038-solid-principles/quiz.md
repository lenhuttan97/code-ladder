# Quiz: SOLID

Trả lời mà không mở lại bài.

1. Viết năm câu hỏi review ứng với năm chữ.
2. Class `Invoice` tính thuế, vẽ PDF và gửi email. Có mấy lý do để sửa? Tách thế nào?
3. Thêm loại khách hàng mới phải sửa `switch` ở bốn file. Nguyên lý nào bị vi phạm?
4. `ReadOnlyList extends ArrayList` và `add` ném lỗi. Vi phạm gì? Nơi nào sẽ hỏng?
5. `new MySqlConnection()` nằm trong constructor của `PriceCalculator`. Nêu hai hậu quả.
6. Vì sao truyền `Clock` vào thay vì gọi `LocalDate.now()`?
7. Hai class luôn phải sửa cùng nhau trong mọi yêu cầu. Nên làm gì?
8. Project có 60 interface, mỗi cái đúng một bản cài đặt. Bạn hỏi gì khi review?

<details><summary>Đáp án gợi ý</summary>

1. Mấy lý do phải sửa? Thêm loại mới có sửa code cũ? Thay bằng class con còn đúng? Có ai cài thứ họ không cần? Luật có phụ thuộc chi tiết kỹ thuật?
2. Ba. Tính thuế, trình bày, gửi đi.
3. Open/closed.
4. Liskov. Mọi hàm nhận `List` hoặc `ArrayList` rồi gọi `add`.
5. Không test được nếu không có MySQL; đổi database phải sửa luật tính giá.
6. Test đặt được giờ cố định, chạy lúc nào cũng cho cùng kết quả.
7. Cân nhắc gộp lại: chúng có cùng lý do thay đổi.
8. Interface nào nằm ở ranh giới hoặc cần thay khi test? Số còn lại có lợi ích gì?

</details>
