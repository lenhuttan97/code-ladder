# Quiz: Dạy lại một chủ đề

Trả lời mà không mở lại bài.

1. Kể năm bước của một bài giảng ngắn theo đúng thứ tự.
2. Thu hẹp chủ đề "giải thích về MVCC" thành một câu hỏi cho bài 5 phút.
3. Vì sao bắt người nghe dự đoán trước khi chạy ví dụ?
4. Trong ví dụ index, vì sao đếm số lần nhìn dữ liệu thay vì đo mili giây?
5. Danh sách đã sắp có 1 triệu phần tử. Khoảng bao nhiêu lần nhìn là tìm thấy? Thêm một triệu nữa thì sao?
6. Câu "index làm mọi truy vấn nhanh hơn" sai ở đâu? Viết lại cho đúng mà vẫn dễ hiểu.
7. Sửa lời mở đầu này: "Hôm nay ta học WAL, viết tắt của write-ahead logging, một kỹ thuật đảm bảo durability."
8. Cuối bài, bạn hỏi "hiểu chưa?" và mọi người gật. Vì sao chưa đủ, và nên hỏi gì?

<details><summary>Đáp án gợi ý</summary>

1. Tình huống, dự đoán, chạy, giải thích, kiểm tra.
2. Ví dụ: "Vì sao báo cáo đang chạy không thấy đơn hàng vừa được lưu?"
3. Dự đoán buộc họ dùng hiểu biết sẵn có. Chênh lệch giữa điều đoán và kết quả làm họ chú ý và nhớ lâu.
4. Thời gian thay đổi theo máy và lần chạy. Số lần nhìn luôn như nhau và gắn thẳng với cơ chế.
5. Khoảng 20 lần. Gấp đôi dữ liệu chỉ thêm khoảng một lần.
6. Ghi chậm hơn, và truy vấn lấy phần lớn bảng không được lợi. "Index giúp tìm vài hàng trong bảng lớn nhanh hơn, đổi lại mỗi lần ghi tốn thêm công."
7. Ví dụ: "Bạn vừa bấm Thanh toán, màn hình báo thành công, đúng lúc đó máy chủ mất điện. Đơn của bạn còn không?" Tên gọi đến sau.
8. Gật đầu không cho thấy họ hiểu gì. Đưa một tình huống mới và yêu cầu tự giải thích hoặc dự đoán kết quả.

</details>
