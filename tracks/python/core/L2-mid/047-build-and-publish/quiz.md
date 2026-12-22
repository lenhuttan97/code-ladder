# Quiz: Đóng gói và phát hành

Trả lời mà không mở lại bài.

1. Wheel và sdist khác nhau thế nào? `pip` ưu tiên loại nào?
2. Vì sao phải cài thử ở môi trường mới, và từ thư mục khác?
3. Kể ba thứ không nên có trong một gói phát hành.
4. Bạn đẩy `1.2.0`, phát hiện lỗi, xóa đi, sửa, rồi đẩy lại `1.2.0`. Kết quả?
5. Yank khác xóa ở điểm nào?
6. TestPyPI dùng để làm gì? Vì sao cài từ đó đôi khi không tìm thấy thư viện phụ thuộc?
7. Trusted publishing an toàn hơn token ở chỗ nào?
8. Gói đọc `open("stopwords.txt")` chạy tốt trên máy bạn nhưng lỗi trên máy người dùng. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Wheel chép vào là xong; sdist phải build. `pip` ưu tiên wheel.
2. Để phát hiện file bị quên; thư mục dự án che mất lỗi này.
3. Khóa bí mật và `.env`; dữ liệu cá nhân; file sinh ra hoặc dữ liệu test nặng.
4. Bị từ chối: phiên bản đã dùng không dùng lại được.
5. Bản bị yank vẫn cài được khi ghim đúng số đó, nên không làm hỏng dự án của người khác.
6. Để tập. Nó không có mọi gói của PyPI.
7. Không có bí mật dài hạn nào để lộ; chỉ workflow của đúng repo mới phát hành được.
8. Đường dẫn tương đối tính từ thư mục người dùng đang đứng. Dùng `importlib.resources`.

</details>
