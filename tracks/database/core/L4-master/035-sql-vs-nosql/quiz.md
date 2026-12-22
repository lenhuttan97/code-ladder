# Quiz: SQL và NoSQL

Trả lời mà không mở lại bài.

1. Mô tả ba mô hình quan hệ, document, key-value, mỗi mô hình một câu.
2. Vì sao "nên dùng SQL hay NoSQL?" là câu hỏi chưa đủ rõ?
3. Mỗi đơn là một document chứa tên sản phẩm. Câu hỏi "hiện một đơn" và "tổng bán theo sản phẩm", câu nào rẻ, câu nào đắt? Vì sao?
4. Kho key-value có khóa `order:<id>`. Làm thế nào để trả lời nhanh "các đơn của khách Lan"?
5. Khi nào chép tên và giá sản phẩm vào đơn hàng là đúng nghiệp vụ?
6. Đồng nghiệp nói: "MongoDB không có schema nên đổi cấu trúc thoải mái." Điều gì sẽ hỏng, và hỏng ở đâu?
7. Bảng sản phẩm có nhiều loại hàng với thuộc tính khác nhau. Nêu một cách làm mà không rời cơ sở dữ liệu quan hệ.
8. Vì sao không nên nhúng 50 000 bình luận vào document bài viết?
9. Nêu một lý do sai và một lý do đúng để chuyển từ PostgreSQL sang một hệ NoSQL.

<details><summary>Đáp án gợi ý</summary>

1. Quan hệ: bảng, mỗi sự thật một chỗ, nối khi đọc. Document: gom thứ hay đọc cùng nhau vào một tài liệu. Key-value: tra giá trị bằng khóa.
2. NoSQL gồm nhiều mô hình khác hẳn nhau. Phải so một mô hình cụ thể với một bài toán cụ thể.
3. Hiện một đơn rẻ: đọc một document. Tổng bán đắt: phải xem mọi đơn, trừ khi đã tính trước.
4. Tự giữ thêm khóa như `customer:<id>:orders` chứa danh sách mã đơn, và cập nhật nó mỗi khi có đơn. Sai thường gặp: quét mọi khóa.
5. Khi đơn phải giữ đúng tên và giá lúc mua, dù sản phẩm sau này đổi.
6. Code đọc vẫn mong một hình dạng nhất định. Document kiểu cũ làm code mới lỗi lúc chạy, vì cơ sở dữ liệu không chặn từ lúc ghi.
7. Cột thường cho phần chung, cột JSON cho phần riêng, và index theo biểu thức cho trường hay tìm.
8. Document có giới hạn kích thước (MongoDB 16 MB), và mỗi lần đọc bài phải tải toàn bộ bình luận.
9. Sai: "SQL không mở rộng được" khi chưa đo. Đúng: cách đọc ghi chính khớp với document hoặc key-value, hoặc số đo cho thấy đã chạm giới hạn.

</details>
