# Quiz: match-case

1. `match-case` có từ phiên bản Python nào? Máy dùng Python cũ hơn sẽ báo gì
   khi gặp câu lệnh `match`?
2. Vì sao `match-case` không cần lệnh `break` sau mỗi nhánh? Nếu không có
   `case` nào khớp thì sao?
3. `case _:` dùng để làm gì và nên đặt ở đâu? Vì sao `_` không phải tên biến
   thường?
4. Dấu `|` trong `case "start" | "begin":` có tác dụng gì?
5. Guard `if` trong `case` hoạt động thế nào? Viết một `case` guard kiểm tra
   điểm từ 8 trở lên.
6. Vì sao `choice = input("Chọn: ")` rồi `match choice:` phải viết
   `case "1":` thay vì `case 1:`?
7. **Đoán output.**
   ```python
   choice = input("Chọn món (1-3): ")
   match choice:
       case "1":
           print("Phở bò")
       case "2":
           print("Bún chả")
       case "3":
           print("Cơm tấm")
       case _:
           print("Món không có trong thực đơn")
   ```
   Nếu người dùng gõ `2` thì in gì? Nếu gõ `9`? Nếu gõ `1` rồi một bạn tưởng
   phải có `break` thì có cần không?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   choice = "1"
   match choice
       case "1":
           print("Một")
   ```
   Python báo gì? Sửa thế nào?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   choice = "1"
   match choice:
       case other:
           print("Đã chọn:", other)
       case "1":
           print("Một")
   ```
   Python báo gì? Vì sao `case other:` gây lỗi khi có `case` phía sau? Sửa
   thế nào?
10. **Tìm lỗi.** Một bạn viết:
    ```python
    match choice:
        case "1":
        print("Một")
        case _:
            print("Khác")
    ```
    Python báo gì? Sửa thế nào?
11. Một bạn nói: "`match` giống `if/elif` ở chỗ phải so sánh chuỗi `choice`
    với biến `other` bằng `case other:`." Đúng hay sai? Giải thích.

<details>
<summary>Đáp án gợi ý</summary>

1. Từ Python 3.10 (PEP 634). Python 3.9 hoặc cũ hơn báo `SyntaxError` vì chưa
   hiểu câu lệnh `match`. Đáp án sai thường gặp: nói có từ Python 3.0.
2. Python chỉ chạy nhánh khớp đầu tiên rồi dừng; không rơi xuống nhánh sau
   như `switch` kiểu cũ. Nếu không mẫu nào khớp, không nhánh nào chạy.
3. `case _:` là mẫu đại diện luôn khớp, thay cho `else:`, đặt cuối cùng. Dấu
   `_` là wildcard, không lưu giá trị vào biến nào.
4. Gộp nhiều giá trị vào cùng một nhánh: nhánh chạy khi giá trị bằng `"start"`
   hoặc `"begin"`.
5. Mẫu phải khớp trước, rồi điều kiện sau `if` đúng thì nhánh mới chạy; nếu
   điều kiện sai, Python thử `case` kế tiếp. Ví dụ `case s if s >= 8:`.
6. `input()` trả về chuỗi `"1"`. `case "1":` so với chuỗi nên khớp; `case 1:`
   so với số nguyên nên không khớp (`"1"` khác `1`). Đáp án sai thường gặp:
   nghĩ Python tự đổi `"1"` thành `1`.
7. Gõ `2` → `Bún chả`; gõ `9` → `Món không có trong thực đơn`; gõ `1` →
   `Phở bò` và không cần `break`, vì `match` tự dừng sau nhánh khớp đầu tiên.
   Đáp án sai thường gặp: nghĩ phải thêm `break` hoặc in thêm nhánh mặc định.
8. `SyntaxError: expected ':'` vì dòng `match choice` thiếu dấu `:`. Sửa:
   `match choice:`.
9. `SyntaxError: name capture 'other' makes remaining patterns unreachable`.
   `case other:` không phải phép so sánh mà là mẫu nhận giá trị, luôn khớp nên
   `case "1":` phía sau không bao giờ chạy được. Sửa: đặt `case "1":` trước,
   và dùng `case _:` ở cuối cho mặc định.
10. `IndentationError: expected an indented block after 'case' statement on
    line 2`. Lệnh trong `case` phải thụt vào sâu hơn `case` (8 dấu cách nếu
    `match` ở cột 0, `case` ở 4). Sửa: thụt `print("Một")` thêm 4 dấu cách.
11. Sai. Trong `match`, tên đứng một mình trong `case` như `case other:` là
    mẫu nhận giá trị và luôn khớp, không phải so sánh với biến `other`. Muốn
    so chuỗi `"1"`, viết `case "1":`. Đáp án sai thường gặp: nhầm mẫu capture
    với phép so sánh biến.

</details>
