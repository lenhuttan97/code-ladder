# Quiz: Chọn cơ sở dữ liệu

Trả lời mà không mở lại bài.

1. Vì sao loại trừ bằng yêu cầu bắt buộc nên làm trước khi chấm điểm?
2. Kể lại bốn câu hỏi giúp loại nhanh nhất.
3. Ứng dụng ghi chú chạy trên điện thoại, không cần mạng. Bạn chọn gì, và loại PostgreSQL vì lý do nào?
4. Hai kết nối cùng mở một file SQLite ở chế độ WAL. Kết nối A đang ghi dở. Kết nối B đọc được không? Ghi được không?
5. Sửa câu này thành một yêu cầu kiểm chứng được: "Cơ sở dữ liệu phải thật nhanh."
6. Đội đang dùng PostgreSQL muốn thêm MongoDB cho một tính năng nhỏ. Nêu ba khoản chi phí hay bị quên.
7. Một đội lưu đơn hàng chỉ trong Redis với cấu hình mặc định. Chuyện gì xảy ra khi máy sập?
8. Bản ghi quyết định cần những phần nào để người đến sau dùng được?
9. "Ta sẽ có 10 triệu người dùng nên phải dùng cụm phân tán ngay." Bạn trả lời thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Điểm cao ở tiêu chí khác không bù được một yêu cầu bắt buộc bị hỏng, nhưng tổng điểm lại che điều đó.
2. Có chạy máy chủ được không; có nhiều máy cùng ghi không; có quan hệ và giao dịch không; mất vài giây dữ liệu cuối được không.
3. SQLite, vì nó chạy ngay trong ứng dụng. PostgreSQL cần một tiến trình máy chủ.
4. Đọc được. Ghi thì phải chờ, hoặc nhận `database is locked` khi hết thời gian chờ. Sai thường gặp: cho rằng cả đọc cũng bị chặn.
5. Ví dụ: "tìm đơn theo khách trả về dưới 50 ms ở p95, với 200 triệu đơn và 1000 truy vấn mỗi giây".
6. Sao lưu và phục hồi, giám sát và trực sự cố, nâng cấp phiên bản, đào tạo đội, đồng bộ dữ liệu giữa hai hệ (ba ý bất kỳ).
7. Có thể mất những lần ghi sau lần chụp cuối xuống đĩa.
8. Quyết định, bối cảnh có con số, lựa chọn đã loại kèm lý do, cái giá chấp nhận, điều kiện xem lại.
9. Hỏi tải thật hôm nay và tốc độ tăng, ước lượng xem một máy chịu được tới đâu, rồi ghi ngưỡng để xem lại.

</details>
