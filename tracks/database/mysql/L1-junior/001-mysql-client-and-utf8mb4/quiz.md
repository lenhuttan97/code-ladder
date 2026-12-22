# Quiz: Client mysql và utf8mb4

1. `utf8` và `utf8mb4` trong MySQL khác nhau thế nào?
2. Bảng mã và collation khác nhau thế nào?
3. Giải nghĩa `utf8mb4_0900_as_ci`.
4. Với collation mặc định, `'Đà' = 'da'`? (Gợi ý: hỏi riêng về `đ`.) Kiểm tra bằng cách nào?
5. `LENGTH('á')` và `CHAR_LENGTH('á')` cho gì?
6. `VARCHAR(10)` chứa được 10 chữ hay 10 byte?
7. **Tìm lỗi.** Tìm "hoa" ra cả "hỏa". Muốn chỉ ra "hoa", "Hoa".
8. **Tìm lỗi.** `Incorrect string value: '\xF0\x9F...'` khi khách gửi emoji.
9. Danh sách khách xếp "Đức" lẫn vào giữa các tên vần D. Sửa thế nào?
10. Kết thúc câu bằng `\G` để làm gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `utf8` (`utf8mb3`) tối đa 3 byte mỗi chữ, không chứa emoji; `utf8mb4` là UTF-8 đầy đủ.
2. Bảng mã: lưu thành byte nào. Collation: so và sắp thế nào.
3. UTF-8, phân biệt dấu, bỏ qua hoa thường.
4. Chạy `SELECT 'Đà' = 'da';`. Với `0900_ai_ci`, `đ` được coi như `d` nên kết quả là 1; với collation `vi_0900` thì 0.
5. 2 và 1.
6. 10 chữ.
7. `COLLATE utf8mb4_0900_as_ci`.
8. Cột hoặc kết nối dùng `utf8mb3`; chuyển sang `utf8mb4`.
9. `ORDER BY name COLLATE utf8mb4_vi_0900_ai_ci`, hoặc đặt collation đó cho cột.
10. Hiện mỗi dòng theo chiều dọc, dễ đọc khi nhiều cột.

</details>
