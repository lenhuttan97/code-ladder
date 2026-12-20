# Quiz: Rẽ nhánh

1. Viết cấu trúc của một câu lệnh `if` và giải thích vai trò của dấu `:` và
   thụt lề.
2. `else` chạy khi nào? `else` có điều kiện riêng không?
3. `elif` khác gì với viết nhiều câu lệnh `if` riêng? Vì sao trong ví dụ xếp
   loại điểm phải kiểm tra `score >= 8` trước `score >= 6.5`?
4. Vì sao `if age = 18:` báo lỗi? Sửa lại cho đúng.
5. Vì sao `if age >= 18:` báo `TypeError` khi `age = input("Tuổi: ")`? Sửa
   bằng một dòng.
6. Dòng `print("Xong")` thẳng hàng với `if` chạy khi nào? Nếu thụt vào trong
   nhánh `if` thì khác gì?
7. **Đoán output.**
   ```python
   score = 7
   if score >= 8:
       print("Giỏi")
   elif score >= 6.5:
       print("Khá")
   elif score >= 5:
       print("Đạt")
   else:
       print("Chưa đạt")
   print("Xong")
   ```
   Màn hình in gì? Nếu đổi `score = 4` thì sao?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   age = 15
   if age >= 18:
   print("Người lớn")
   ```
   Python báo gì? Vì sao? Sửa thế nào?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   age = input("Tuổi: ")
   if age >= 18:
       print("Đủ tuổi")
   ```
   Khi nhập `20`, Python báo gì? Vì sao? Sửa chương trình.
10. Một bạn nói: "Trong chuỗi `if/elif`, Python kiểm tra hết mọi điều kiện rồi
    mới chọn nhánh đúng." Đúng hay sai? Giải thích bằng ví dụ `score = 9`.
11. Viết đoạn code hỏi nhiệt độ (số nguyên) và in `Lạnh` nếu dưới 20, `Mát`
    nếu dưới 30, `Nóng` nếu từ 30 trở lên.

<details>
<summary>Đáp án gợi ý</summary>

1. `if <điều kiện>:` rồi các dòng lệnh thụt vào 4 dấu cách. Dấu `:` mở khối
   lệnh; thụt lề cho Python biết dòng nào thuộc khối. Đáp án sai thường gặp:
   nói thụt lề chỉ để cho đẹp.
2. `else` chạy khi điều kiện của `if` (và mọi `elif` trước nó) đều sai.
   `else` không có điều kiện riêng; viết `else:` là đủ.
3. Với nhiều `if` riêng, các điều kiện sau vẫn được kiểm tra dù điều kiện
   trước đúng; trong `if/elif`, chỉ nhánh đúng đầu tiên chạy. Vì vậy phải xét
   mức cao trước; nếu xét `score >= 5` trước, điểm 9 sẽ dừng ở nhánh Đạt.
4. `=` là phép gán, không phải so sánh; điều kiện cần giá trị `True`/`False`.
   Sửa: `if age == 18:`.
5. `input()` trả về `str`, `18` là `int`; toán tử `>=` không so sánh chuỗi với
   số. Sửa: `age = int(input("Tuổi: "))`.
6. `print("Xong")` thẳng hàng với `if` nằm ngoài khối nên luôn chạy, dù điều
   kiện đúng hay sai. Nếu thụt vào trong nhánh `if`, nó chỉ chạy khi điều kiện
   đúng (và phải thụt vào tất cả các nhánh nếu muốn mỗi nhánh in riêng).
7. Với `score = 7`: in `Khá` rồi `Xong`. Với `score = 4`: in `Chưa đạt` rồi
   `Xong`. Đáp án sai thường gặp: in cả `Khá` và `Đạt`.
8. `IndentationError: expected an indented block after 'if' statement on line
   2`. Sau `if:` phải có khối lệnh thụt vào. Sửa: thêm 4 dấu cách trước
   `print("Người lớn")`.
9. `TypeError: '>=' not supported between instances of 'str' and 'int'`. `age`
   là chuỗi `"20"`. Sửa: `age = int(input("Tuổi: "))` trước `if`.
10. Sai. Python kiểm tra lần lượt và chạy nhánh đúng đầu tiên; với `score = 9`,
    `score >= 8` đúng nên in `Giỏi` và bỏ qua các `elif` còn lại. Đáp án sai
    thường gặp: nghĩ Python chạy tất cả nhánh đúng.
11. Ví dụ:
    ```python
    temperature = int(input("Nhiệt độ: "))
    if temperature < 20:
        print("Lạnh")
    elif temperature < 30:
        print("Mát")
    else:
        print("Nóng")
    ```

</details>
