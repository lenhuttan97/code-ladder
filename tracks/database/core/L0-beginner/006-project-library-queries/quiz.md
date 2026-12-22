# Quiz: Tra cứu thư viện sách

Các câu dùng bảng `sach` 8 cuốn của bài. Cố viết truy vấn trước khi xem lại bài.

1. Nêu bốn bước đổi một câu hỏi thành truy vấn, và phần SQL ứng với mỗi bước.
2. Viết truy vấn: cuốn Văn học rẻ nhất là cuốn nào (`ma`, `tieu_de`, `gia`)?
3. Viết truy vấn: hiệu sách có những loại sách nào, mỗi loại hiện một lần?
4. Viết truy vấn: sách xuất bản trước 2016, cũ nhất đứng đầu (`ma`, `tieu_de`,
   `nam_xuat_ban`). Cuốn chưa rõ năm có xuất hiện không?
5. Khách hỏi "sách Văn học và Khoa học". Vì sao không dùng `AND`?
6. **Đoán output.** Trả về những mã nào, theo thứ tự nào?
   ```sql
   SELECT ma FROM sach WHERE gia < 90000 ORDER BY gia DESC LIMIT 2;
   ```
7. **Tìm lỗi.** Bạn cần cuốn đắt nhất và viết
   `SELECT * FROM sach ORDER BY gia LIMIT 1;`. Kết quả là cuốn nào? Sửa thế nào?
8. **Tìm lỗi.** `SELECT ma FROM sach WHERE tieu_de = NULL;` không ra hàng nào dù cuốn
   số 8 chưa có tên. Sửa thế nào?
9. Truy vấn của bạn trả về kết quả rỗng và không báo lỗi. Nêu hai việc bạn kiểm tra.
10. **Trắc nghiệm.** Câu nào cần `ORDER BY`?
    A. "Sách nào của Tô Hoài?"
    B. "Hai cuốn mới nhất?"
    C. "Sách nào chưa có tên?"

<details>
<summary>Đáp án gợi ý</summary>

1. Cột (`SELECT`), hàng (`WHERE`), thứ tự (`ORDER BY`), số lượng (`LIMIT`).
2. `SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Văn học' ORDER BY gia LIMIT 1;`,
   ra mã 4.
3. `SELECT DISTINCT loai FROM sach;`.
4. `SELECT ma, tieu_de, nam_xuat_ban FROM sach WHERE nam_xuat_ban < 2016 ORDER BY
   nam_xuat_ban;`, ra mã 3, 6. Cuốn 4 không xuất hiện vì `NULL < 2016` là "chưa biết".
5. Một cuốn chỉ có một loại nên không thỏa cả hai. Dùng `OR` hoặc `IN`.
6. 3 rồi 6 (85000, 70000).
7. Ra cuốn rẻ nhất, mã 8. Thêm `DESC`.
8. `WHERE tieu_de IS NULL`.
9. Ví dụ: có dùng `= NULL` không; có dùng `AND` trên cùng một cột không; chữ trong
   nháy có gõ đúng dấu, đúng hoa thường không; có so số với chữ không.
10. B.

</details>
