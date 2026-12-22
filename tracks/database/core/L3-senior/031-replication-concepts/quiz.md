# Quiz: Sao chép dữ liệu

Trả lời mà không mở lại bài.

1. Kể đường đi của một lệnh ghi từ ứng dụng tới khi replica có dữ liệu đó.
2. Thêm 3 replica có làm hệ thống ghi nhanh hơn không? Giải thích.
3. So sánh đồng bộ và bất đồng bộ khi primary hỏng ngay sau lúc báo "đã lưu".
4. Chỉ có một replica, chế độ đồng bộ, và replica đó chết. Lệnh ghi tiếp theo ra sao?
5. Người dùng đổi ảnh đại diện, tải lại trang vẫn thấy ảnh cũ, lát sau thì đúng. Chuyện gì xảy ra? Nêu hai cách sửa.
6. Nhật ký dài 120. Ba replica đang ở vị trí 118, 120, 95. Primary chết: chọn máy nào, mất gì? Nếu chỉ còn máy ở vị trí 95 thì mất gì?
7. "Có replica rồi thì không cần sao lưu." Đưa một tình huống bác bỏ câu này.
8. Split-brain là gì, và vì sao khó dọn dẹp?
9. Điền chỗ trống: để bảo đảm read-your-writes, đọc từ replica có vị trí đã áp dụng ____ vị trí lần ghi của người dùng, nếu không có thì
   đọc từ ____.

<details><summary>Đáp án gợi ý</summary>

1. Primary chốt và ghi nhật ký; nhật ký được gửi sang replica; replica áp dụng theo thứ tự.
2. Không. Mọi lệnh ghi vẫn qua primary. Replica chia tải đọc.
3. Đồng bộ: lần ghi còn trên replica. Bất đồng bộ: có thể mất dù người dùng đã được báo thành công.
4. Bị treo, chờ xác nhận. Vì vậy cần ít nhất hai replica nếu dùng đồng bộ.
5. Đọc từ replica đang trễ. Sửa bằng cách đọc từ máy đã có lần ghi đó, đọc từ primary trong lúc đầu, hoặc hiển thị luôn dữ liệu vừa gửi.
6. Máy ở 120, không mất gì. Nếu chỉ còn máy ở 95 thì mất 25 thay đổi.
7. Chạy `DELETE` nhầm: replica xóa theo. Chỉ bản sao lưu còn dữ liệu cũ.
8. Hai máy cùng nhận ghi như primary. Hai lịch sử khác nhau, có thể mâu thuẫn, không tự gộp được.
9. Lớn hơn hoặc bằng; primary.

</details>
