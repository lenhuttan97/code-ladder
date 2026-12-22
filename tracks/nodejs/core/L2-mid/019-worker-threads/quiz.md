# Quiz: Worker threads

Trả lời mà không mở lại bài.

1. Việc nào cần worker: gọi 100 API; tạo ảnh thu nhỏ bằng JavaScript; đọc file 1 GB bằng stream; giải mã một thuật toán nén tự viết?
2. Gửi `{ user }` sang worker rồi worker sửa `user.name`. Bên gửi có thấy không?
3. Sau khi **chuyển giao** một `ArrayBuffer`, bên gửi còn dùng được không? Lợi ích là gì?
4. Vì sao `shared[0] += 1` từ nhiều luồng cho kết quả sai?
5. Nhóm có 4 worker, bạn gửi 10 việc. Chuyện gì xảy ra với 6 việc còn lại?
6. Máy có 8 lõi. Tạo 100 worker tính toán có nhanh hơn 8 không?
7. Worker ném lỗi không bắt. Nó còn nhận việc tiếp được không?
8. Vì sao không gửi tin nhắn "dừng lại" cho một worker đang chạy vòng lặp dài?

<details><summary>Đáp án gợi ý</summary>

1. Tạo ảnh và giải nén: tính toán bằng JavaScript. Hai việc kia là chờ I/O.
2. Không: worker nhận bản sao.
3. Không. Không phải sao chép, nên rất nhanh với dữ liệu lớn.
4. Đọc, cộng, ghi là ba bước; hai luồng có thể chen vào nhau. Dùng `Atomics.add`.
5. Xếp hàng, chờ worker rảnh.
6. Không: chỉ 8 luồng chạy thật cùng lúc, thêm nữa chỉ tốn bộ nhớ và chuyển ngữ cảnh.
7. Không, luồng đó kết thúc. Phải tạo cái mới.
8. Nó chỉ đọc tin nhắn khi vòng lặp sự kiện rảnh. Phải `terminate()`.

</details>
