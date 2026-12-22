# Quiz: Trade-off kiến trúc

Trả lời mà không mở lại bài.

1. Monolith chia module khác microservice ở điểm nào, giống ở điểm nào?
2. Vòng lặp lấy giá 50 sản phẩm chạy tốt trong monolith. Sau khi tách dịch vụ giá, điều gì xảy ra? Sửa thế nào?
3. Yêu cầu đi qua 10 dịch vụ, mỗi cái 99,9%. Ước lượng độ sẵn sàng.
4. Bên gọi không nhận được câu trả lời. Nó biết chắc điều gì về việc đã làm hay chưa?
5. Vì sao danh sách mã đơn đã xử lý không nên nằm trong bộ nhớ?
6. Năm dịch vụ dùng chung một cơ sở dữ liệu. Vấn đề là gì?
7. "Code rối quá, tách microservice đi." Phản biện.
8. Nêu hai lý do chính đáng để tách một phần thành dịch vụ riêng.

<details><summary>Đáp án gợi ý</summary>

1. Giống: ranh giới rõ, nói chuyện qua interface, dữ liệu riêng. Khác: một tiến trình và một lần triển khai, so với nhiều tiến trình qua mạng.
2. 50 lời gọi mạng nối tiếp, độ trễ cộng dồn. Đổi API để hỏi nhiều sản phẩm trong một lần.
3. 0,999¹⁰ ≈ 99,0%, khoảng 7 giờ mỗi tháng.
4. Không biết gì chắc: có thể đã làm, có thể chưa. Vì vậy cần thử lại an toàn.
5. Khởi động lại là mất, và nhiều bản chạy song song không thấy nhau. Phải lưu cùng giao dịch với thay đổi.
6. Các dịch vụ dính nhau qua lược đồ, phải thay đổi và triển khai cùng nhau.
7. Ranh giới chưa rõ thì tách ra vẫn dính, và có thêm lỗi mạng. Chia module trước.
8. Hai nhóm chặn nhau khi phát hành; một phần cần tài nguyên khác hẳn; một phần phải sống độc lập; yêu cầu cô lập dữ liệu (hai ý bất kỳ).

</details>
