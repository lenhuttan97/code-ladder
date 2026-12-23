# Quiz: sự kiện ứng dụng

Trả lời mà không mở lại bài.

1. Ba phần của một luồng sự kiện?
2. `publishEvent` trả về lúc nào theo mặc định?
3. Listener đầu ném lỗi. Listener thứ hai có chạy không?
4. Muốn một listener nghe nhiều loại sự kiện thì làm sao?
5. Listener trả về một record. Chuyện gì xảy ra?
6. Sự kiện phát ra mà không thấy gì. Nguyên nhân đầu tiên cần kiểm?
7. Sự kiện Spring có tới được dịch vụ khác không?
8. Khi nào không nên dùng sự kiện?

<details><summary>Đáp án gợi ý</summary>

1. Sự kiện, nơi phát, listener.
2. Sau khi mọi listener xong.
3. Không. Sai thường gặp: có.
4. Tham số kiểu cha hoặc interface chung.
5. Nó được phát thành sự kiện mới.
6. Lớp listener đã được đăng ký hay quét chưa.
7. Không, chỉ trong một tiến trình.
8. Khi việc đó bắt buộc phải thành công cùng việc chính và cần thấy rõ trong code.

</details>
