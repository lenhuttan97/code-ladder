# Quiz: Săn rò rỉ bộ nhớ

Trả lời mà không mở lại bài.

1. Dịch vụ sập sau hai ngày. Làm sao tái hiện trong vài giây?
2. Vì sao bỏ qua số đo của vòng đầu?
3. Số MB sau mỗi vòng: `5, 9, 9.1, 9, 9.1`. Có rò rỉ không?
4. Snapshot cho thấy `Report` bị giữ bởi `Map` và bởi closure. Sửa mỗi `Map` thì chuyện gì xảy ra?
5. Bộ nhớ đệm dùng cả URL có `?visit=123` làm khóa. Nêu hai vấn đề.
6. Vì sao test rò rỉ cần một ca chạy trên bản **lỗi**?
7. Gặp `setMaxListeners(0)` khi review. Bạn hỏi gì?
8. "Cứ khởi động lại mỗi đêm là xong." Phản biện.

<details><summary>Đáp án gợi ý</summary>

1. Lặp lại một việc hàng nghìn lần và đo sau mỗi vòng.
2. Bộ nhớ đệm đang đầy, V8 đang biên dịch; tăng lúc này là bình thường.
3. Không; phẳng từ vòng hai.
4. Vẫn rò rỉ vì closure còn giữ.
5. Không bao giờ trúng bộ nhớ đệm, và số mục tăng vô hạn.
6. Để chắc rằng phép đo phát hiện được rò rỉ; nếu không, test luôn xanh.
7. Vì sao cần nhiều listener? Có chỗ nào đăng ký lặp mà không gỡ?
8. Lượng khách tăng thì sập sớm hơn; nguyên nhân vẫn còn, và mỗi lần khởi động lại cắt request.

</details>
