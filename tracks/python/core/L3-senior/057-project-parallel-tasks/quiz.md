# Quiz: Thu nhỏ ảnh hàng loạt

Trả lời mà không mở lại bài.

1. Vì sao gửi đường dẫn cho tiến trình con thay vì nội dung ảnh?
2. Viết ba bước để file đích không bao giờ dở dang.
3. Một trong 500 file bị hỏng. Chương trình nên làm gì, và mã thoát là gì?
4. 4 thread cho tốc độ bằng 1. Kết luận gì về phép tính bên trong? Khi nào thread lại có ích?
5. 80% công việc chia được. Có vô số nhân thì nhanh tối đa mấy lần?
6. 8 tiến trình chỉ nhanh hơn 5 lần. Kể hai lý do.
7. Vì sao hàm `resize_folder` nhận `pool` thay vì tự tạo?
8. Đồng nghiệp đo với một ảnh 10 × 10 và nói đa tiến trình vô ích. Bạn trả lời thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Tránh pickle hàng trăm nghìn byte; tiến trình con tự đọc.
2. Ghi ra file tạm cùng thư mục, ghi xong, `os.replace` sang tên thật.
3. Ghi nhận lỗi, làm tiếp các file khác, báo tên file hỏng, thoát với mã khác 0.
4. Là Python thuần, bị GIL chặn. Có ích khi việc là chờ I/O, hoặc thư viện C nhả GIL.
5. 1 / 0.2 = 5 lần.
6. Phí khởi động tiến trình, phần tuần tự, bộ nhớ và đĩa dùng chung.
7. Test đổi được sang thread, và nơi gọi quyết định số tiến trình.
8. Phí khởi động lớn hơn phép tính. Đo lại với số lượng và kích thước thật.

</details>
