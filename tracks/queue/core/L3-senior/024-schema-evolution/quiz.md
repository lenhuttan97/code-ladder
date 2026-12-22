# Quiz: Tiến hóa schema

Trả lời mà không mở lại bài.

1. Bạn triển khai producer mới trước, consumer sau một tuần. Cần tương thích chiều nào?
2. Đọc lại sự kiện từ ba năm trước bằng code hôm nay. Cần chiều nào?
3. Phân loại (ngược, xuôi, cả hai, không chiều nào): thêm trường bắt buộc; thêm trường có mặc định; đổi số thành chuỗi.
4. Kể ba bước đổi tên `phone` thành `phone_number`. Khi nào được sang bước cuối?
5. Vì sao nên cho trường tùy chọn một giá trị mặc định ngay từ đầu?
6. `price` đổi từ "chưa thuế" sang "đã gồm thuế", vẫn là số. Schema registry có báo không? Nên làm thế nào?
7. Consumer gặp trường nó không biết. Nên báo lỗi hay bỏ qua?
8. `upcast` chuyển từng bước 1→2→3. Lợi gì so với viết riêng 1→3 và 2→3?

<details><summary>Đáp án gợi ý</summary>

1. Xuôi: consumer cũ đọc tin nhắn mới.
2. Ngược.
3. Thêm bắt buộc: chỉ xuôi. Thêm có mặc định: cả hai. Đổi kiểu: không chiều nào.
4. Gửi cả hai tên; chuyển mọi consumer sang tên mới; bỏ tên cũ khi không còn consumer cũ và tin nhắn cũ.
5. Sau này bỏ được mà không làm hỏng consumer.
6. Không. Dùng tên mới như `price_with_tax` và đi qua ba bước.
7. Bỏ qua.
8. Thêm phiên bản mới chỉ cần viết một bước; mỗi bước nhỏ và test riêng được.

</details>
