# Quiz: Biến và in ra màn hình

1. Phép gán `age = 20` có nghĩa gì? `age = age + 1` hoạt động theo thứ tự
   nào?
2. Kể ba quy tắc đặt tên biến. Vì sao `2nd_name` và `class` là tên không hợp
   lệ?
3. Giải thích vì sao `Name` và `name` có thể cùng tồn tại trong một chương
   trình.
4. Trong `print("Tên:", name)`, dấu phẩy làm gì? Màn hình in ra sao nếu
   `name = "Lan"`?
5. `sep` và `end` trong `print()` khác nhau thế nào? Viết một lệnh in
   `A-B` và một lệnh in `A` không xuống dòng.
6. Vì sao nên đặt `price` thay cho `x`? Cho một ví dụ tên biến hợp lệ và một
   tên không hợp lệ.
7. **Đoán output.**
   ```python
   score = 5
   score = score * 2
   score = score - 3
   print("Điểm:", score)
   ```
   Màn hình in gì?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   print("Số lượng:", quantity)
   quantity = 4
   ```
   Python báo gì? Vì sao? Sửa bằng cách sắp xếp lại chương trình.
9. **Tìm lỗi.** Một bạn viết `class = "6A"` để lưu tên lớp. Python báo lỗi gì
   và nên sửa thành tên nào?
10. Nếu quên dùng biến tạm khi đổi chỗ `left` và `right`:
    ```python
    left = "trái"
    right = "phải"
    left = right
    right = left
    ```
    Sau khi chạy, hai biến có giá trị gì? Vì sao? Cách sửa?

<details>
<summary>Đáp án gợi ý</summary>

1. `age = 20` gán giá trị 20 cho tên `age`. `age = age + 1` đọc giá trị cũ
   của `age`, cộng 1, rồi gán giá trị mới lại cho `age` (nên `age` thành 21).
   Đáp án sai thường gặp: coi `=` là phép so sánh bằng.
2. Chỉ gồm chữ cái, chữ số, dấu `_`; không bắt đầu bằng chữ số; không trùng
   từ khóa của Python. `2nd_name` bắt đầu bằng số, `class` là từ khóa.
3. Python phân biệt chữ hoa chữ thường nên `Name` và `name` là hai tên khác
   nhau, mỗi tên trỏ tới giá trị riêng.
4. Dấu phẩy ngăn các giá trị cần in; `print()` tự chèn một dấu cách giữa
   chúng. Kết quả: `Tên: Lan`.
5. `sep` là ký tự nằm giữa các giá trị (mặc định dấu cách); `end` là ký tự
   sau giá trị cuối (mặc định xuống dòng). `print("A", "B", sep="-")` in
   `A-B`; `print("A", end="")` in `A` không xuống dòng.
6. Tên mô tả giúp người đọc hiểu ý nghĩa biến. Hợp lệ: `total_price`; không
   hợp lệ: `total-price` (dấu gạch ngang không được phép) hoặc `2price`.
   Đáp án sai thường gặp: cho rằng tên có dấu tiếng Việt như `gia_tiền` là
   hợp lệ theo quy ước của course này.
7. Kết quả: `Điểm: 7`. Lần lượt `score` = 5 → 5 * 2 = 10 → 10 - 3 = 7.
   Đáp án sai thường gặp: in ra `10` vì quên bước trừ cuối.
8. `NameError: name 'quantity' is not defined`, vì lệnh `print()` dùng biến
   trước khi dòng gán bên dưới chạy tới. Sửa: đặt `quantity = 4` lên trước
   `print(...)`.
9. `SyntaxError: invalid syntax`, vì `class` là từ khóa. Sửa: đổi thành
   `class_name = "6A"` (hoặc `grade = "6A"`).
10. Cả hai biến đều thành `"phải"`. Dòng `left = right` chép `"phải"` sang
    `left`; dòng `right = left` lấy chính giá trị vừa chép đó nên `"trái"` bị
    mất. Cần biến tạm: `temp = left; left = right; right = temp`.

</details>
