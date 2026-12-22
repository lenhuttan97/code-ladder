# Quiz: Mini-project catalog thư viện

1. Vì sao nơi lưu chính là `HashMap` theo mã chứ không phải `ArrayList`?
2. Giữ song song một map và một list cùng dữ liệu gây rủi ro gì?
3. `lateFee` nằm ở `Item`. Làm sao nó tính đúng cho tạp chí?
4. `putIfAbsent` trả về gì khi thêm được? Khi mã đã có?
5. **Đoán output.** `Item` cho 14 ngày, 2000 mỗi ngày: `new Item("B", "x").lateFee(10)` và `lateFee(15)`.
6. Trong `item != null && item.borrow()`, đổi chỗ hai vế thì sao?
7. **Tìm lỗi.** Tìm "java" không ra "Java cơ bản". Thiếu gì trong `search`?
8. **Tìm lỗi.** `catalog.search("x").clear()` có làm mất dữ liệu của catalog không? Vì sao?
9. Thêm loại tài liệu "bản đồ", chỉ đọc tại chỗ (0 ngày mượn). Phải sửa những lớp nào?
10. `List.copyOf(list)` khác `return list` ở điểm nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Câu hỏi thường gặp nhất là "mã này là cuốn nào", và mã không được trùng.
2. Quên cập nhật một nơi là hai nơi lệch nhau.
3. Nó gọi `loanDays()` và `lateFeePerDay()`; đối tượng `Magazine` chạy bản ghi đè.
4. `null` khi thêm được; phần tử cũ khi mã đã có.
5. `0` và `2000`.
6. `item.borrow()` chạy trước, `item` là `null` thì `NullPointerException`.
7. Không đưa cả hai về chữ thường trước khi so.
8. Không. `search` tạo danh sách mới mỗi lần.
9. Chỉ thêm lớp `MapSheet` ghi đè `loanDays()`; `Catalog` không đổi.
10. Tạo bản sao không sửa được; `return list` đưa ra chính danh sách bên trong.

</details>
