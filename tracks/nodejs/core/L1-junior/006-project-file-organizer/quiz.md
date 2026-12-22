# Quiz: Mini-project sắp xếp thư mục

1. Vì sao tách `planMoves` khỏi `applyMoves`?
2. Vì sao mặc định không dời file?
3. `rename` làm gì khi đích đã có file?
4. `withFileTypes: true` để làm gì? Bỏ đi thì lần chạy thứ hai ra sao?
5. `parseArgs` hơn `process.argv.includes("--apply")` ở điểm nào?
6. **Đoán kết quả.** `planMoves(["A.PDF", "b", ".env"], loadRules({}))`.
7. **Tìm lỗi.** `moves.forEach(async ...)` rồi `console.log("Xong")`. Hai vấn đề?
8. Muốn thêm nhóm `videos`, sửa những chỗ nào?
9. Vì sao `loadRules` nhận `env` thay vì đọc `process.env` bên trong?
10. Thiết kế tính năng "hoàn tác": cần lưu thêm thông tin gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Kế hoạch kiểm tra được mà không chạm ổ đĩa, và in ra xem trước được.
2. Dời nhầm khó sửa; người dùng cần xem trước.
3. Ghi đè, không báo.
4. Biết mục nào là file. Không lọc thì các thư mục đích cũng bị dời vào `others`.
5. Báo lỗi với tùy chọn lạ, tách sẵn đường dẫn và tùy chọn.
6. `A.PDF` → documents; `b` → others; `.env` → others (`extname(".env")` là chuỗi rỗng). `listFiles` mới là chỗ bỏ file ẩn.
7. "Xong" in trước khi dời xong; lỗi trong callback không được bắt.
8. Chỉ `loadRules`.
9. Kiểm tra bằng object thường, không phụ thuộc môi trường.
10. Danh sách các lần dời đã thực hiện (từ đâu, tới đâu), ghi ra file.

</details>
