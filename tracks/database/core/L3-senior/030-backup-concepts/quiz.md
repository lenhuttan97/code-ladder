# Quiz: Sao lưu và khôi phục

Trả lời mà không mở lại bài.

1. RPO và RTO khác nhau thế nào? Mỗi thứ trả lời câu hỏi nào?
2. Sao lưu lúc 2 giờ sáng mỗi ngày. Khôi phục mất 3 giờ. Máy hỏng lúc 1 giờ sáng. Mất bao nhiêu dữ liệu, và mấy giờ thì chạy lại được?
3. Đầy đủ vào Chủ nhật, tăng dần từ thứ Hai tới thứ Bảy. File thứ Tư bị hỏng. Khôi phục được tới ngày nào?
4. Lúc 14:20 có người xóa nhầm bảng. PITR cần những gì, và nên dừng ở đâu?
5. Vì sao chạy lại toàn bộ nhật ký không cứu được trường hợp ở câu 4?
6. `cp live.db backup.db` khi ứng dụng đang chạy ở chế độ WAL. `integrity_check` trên bản sao báo `ok`. Còn rủi ro gì?
7. Viết ba bước của một lần khôi phục thử.
8. Script sao lưu chạy hằng đêm và luôn kết thúc với mã 0. Vì sao vẫn chưa đủ tin?
9. Bản sao lưu nằm trên cùng ổ đĩa với dữ liệu. Nêu hai sự cố làm mất cả hai.

<details><summary>Đáp án gợi ý</summary>

1. RPO: mất tối đa bao nhiêu dữ liệu. RTO: ngừng tối đa bao lâu. Sai thường gặp: đổi chỗ hai khái niệm.
2. Mất 23 giờ dữ liệu. Chạy lại lúc 4 giờ sáng nếu bắt tay vào làm ngay.
3. Thứ Ba. Các bản từ thứ Năm trở đi cần file thứ Tư.
4. Một bản đầy đủ trước 14:20 và nhật ký liên tục từ bản đó. Dừng ngay trước lệnh xóa.
5. Lệnh xóa cũng nằm trong nhật ký nên được chạy lại.
6. Thiếu dữ liệu mới chốt còn nằm trong file `-wal`. `integrity_check` kiểm tra cấu trúc, không biết thiếu gì.
7. Khôi phục ra nơi khác; kiểm tra độ lành lặn; so nội dung với con số đã ghi. Đo thời gian để so với RTO.
8. Mã 0 chỉ nói script không báo lỗi. File có thể rỗng, thiếu hoặc chép nhầm nguồn.
9. Ví dụ: ổ đĩa hỏng, mã độc mã hóa máy, xóa nhầm cả máy chủ.

</details>
