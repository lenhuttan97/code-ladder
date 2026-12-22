# Quiz: Kiểu dữ liệu của MySQL

1. `BOOLEAN` trong MySQL thật ra là kiểu gì?
2. Vì sao khóa chính nên là `BIGINT` thay cho `INT`?
3. `DATETIME` và `TIMESTAMP`: cái nào đổi theo múi giờ của phiên?
4. Giới hạn năm 2038 áp dụng cho kiểu nào?
5. `LAST_INSERT_ID()` trả về gì sau khi thêm 5 dòng trong một câu?
6. Vì sao `AUTO_INCREMENT` không hợp làm số hóa đơn liên tục?
7. **Đoán kết quả.** `SELECT 5 / 2, 5 DIV 2;`
8. **Tìm lỗi.** `Out of range value for column 'balance'`.
9. **Tìm lỗi.** Giá `19.999` lưu vào `DECIMAL(10,2)` đọc ra `20.00`. Có báo lỗi không? Xử lý ở đâu?
10. Chọn kiểu: (a) ngày sinh; (b) thời điểm đăng nhập; (c) mô tả dài; (d) tỷ lệ 0–100.

<details>
<summary>Đáp án gợi ý</summary>

1. `TINYINT(1)`.
2. `INT` hết ở 2,1 tỷ dòng; đổi kiểu khóa khi bảng đã lớn rất tốn công.
3. `TIMESTAMP`.
4. `TIMESTAMP`.
5. Mã của dòng đầu tiên trong câu đó.
6. Thêm lỗi, rollback, xóa đều để lại lỗ hổng.
7. `2.5000` và `2`.
8. Giá trị vượt giới hạn của kiểu; đổi sang `BIGINT`.
9. Không, MySQL làm tròn. Kiểm tra số chữ số thập phân ở ứng dụng.
10. (a) `DATE`; (b) `DATETIME` ghi UTC; (c) `TEXT`; (d) `TINYINT UNSIGNED` kèm `CHECK`, hoặc `DECIMAL(5,2)`.

</details>
