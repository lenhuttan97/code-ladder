# Quiz: Storage engine

1. Hai tầng của MySQL làm gì? Storage engine nằm ở đâu?
2. Kể bốn thứ InnoDB có mà MyISAM không.
3. `ROLLBACK` trên bảng MyISAM: có lỗi không? Dữ liệu ra sao?
4. Viết truy vấn tìm mọi bảng MyISAM trong cơ sở dữ liệu hiện tại.
5. Một câu `UPDATE` chậm trên MyISAM ảnh hưởng tới người đang đọc thế nào?
6. **Tìm lỗi.** Khai báo `FOREIGN KEY` mà vẫn ghi được dòng con mồ côi. Kiểm tra gì?
7. **Tìm lỗi.** `ALTER TABLE ... ADD FOREIGN KEY` báo `Cannot add or update a child row`. Vì sao?
8. Bảng `MEMORY` hợp với dữ liệu nào? Rủi ro gì?
9. Trước khi đổi engine một bảng 50 GB cần chuẩn bị gì?
10. Dự án mới, bạn có cần ghi `ENGINE = InnoDB` không?

<details>
<summary>Đáp án gợi ý</summary>

1. Tầng trên xử lý SQL; tầng dưới (engine) đọc ghi dữ liệu.
2. Transaction, khóa ngoại, khóa từng dòng, tự phục hồi sau sự cố.
3. Không lỗi (chỉ cảnh báo); thay đổi vẫn còn.
4. `SELECT table_name FROM information_schema.tables WHERE table_schema = DATABASE() AND engine = 'MyISAM';`
5. Khóa cả bảng, mọi người phải chờ.
6. Engine của bảng; MyISAM bỏ qua khóa ngoại.
7. Đã có dòng con trỏ tới cha không tồn tại; dọn trước.
8. Dữ liệu tạm, tạo lại được; mất hết khi máy chủ khởi động lại.
9. Sao lưu, chỗ trống trên đĩa, chọn giờ vắng, thử trên bản sao.
10. Không bắt buộc, đó là mặc định; ghi rõ cũng không hại gì.

</details>
