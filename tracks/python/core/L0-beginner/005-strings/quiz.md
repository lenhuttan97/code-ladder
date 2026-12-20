# Quiz: Chuỗi

1. Với `s = "Python"`, `s[0]`, `s[-1]`, `s[:3]` và `len(s)` cho gì? Giải
   thích vì sao `s[0:3]` chỉ có ba ký tự.
2. Vì sao `word[10]` báo `IndexError` còn `word[:10]` không báo lỗi?
3. `+` và `*` làm gì với chuỗi? Viết biểu thức tạo `"ViệtViệtViệt"`.
4. `"Lan" == "lan"` cho gì? Làm sao so hai chuỗi không phân biệt hoa thường?
5. Toán tử `in` dùng để làm gì với chuỗi? Cho một ví dụ cho kết quả `True`
   và một ví dụ cho kết quả `False`.
6. f-string là gì? Viết một f-string in câu `Nam 20 tuổi` từ biến `name =
   "Nam"` và `age = 20`. Vì sao `f"Chào {name"` bị `SyntaxError`?
7. Chuỗi bất biến nghĩa là gì? Vì sao `name[0] = "T"` bị lỗi? Viết cách đổi
   `"Lan"` thành `"Tan"` bằng cách tạo chuỗi mới.
8. **Đoán output.**
   ```python
   code = "AB-2026-07"
   print(code[-2:])
   print(code[3:7])
   print(len(code))
   print("2026" in code)
   ```
   Màn hình in gì?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   name = "Minh"
   print(name[-10])
   ```
   Python báo gì? Vì sao? Sửa thế nào để lấy ký tự đầu mà không dùng chỉ số
   dương?
10. **Tìm lỗi.** Một bạn viết:
    ```python
    name = "Lan"
    name[0] = "T"
    print(name)
    ```
    Python báo gì? Sửa bằng hai dòng mà vẫn giữ tên biến `name`.
11. Một bạn nói: `"ha" * 3` tạo ra `"hahaha"` còn `"ha" + 3` cũng tạo ra
    `"hahaha"`. Đúng hay sai? Vì sao?

<details>
<summary>Đáp án gợi ý</summary>

1. `s[0]` → `P`; `s[-1]` → `n`; `s[:3]` → `Pyt`; `len(s)` → `6`. Slice
   `s[a:b]` không tính vị trí `b`, nên `s[0:3]` lấy vị trí 0, 1, 2.
2. Lấy một ký tự phải có vị trí tồn tại trong chuỗi, nên `word[10]` báo
   `IndexError: string index out of range`. Slice tự cắt đến cuối chuỗi nếu
   điểm kết thúc vượt quá, nên `word[:10]` trả cả chuỗi.
3. `+` nối hai chuỗi, `*` lặp chuỗi với số lần. `"Việt" * 3` → `"ViệtViệtViệt"`.
4. `False` vì so sánh phân biệt hoa thường. Dùng `.lower()` cho cả hai:
   `"Lan".lower() == "lan".lower()` → `True`. Đáp án sai thường gặp: nói `==`
   tự bỏ qua hoa thường.
5. Kiểm tra một chuỗi con có nằm trong chuỗi khác. Ví dụ `"2026" in
   "Python2026"` → `True`; `"Java" in "Python2026"` → `False`.
6. f-string là chuỗi có tiền tố `f`, chèn biểu thức trong `{}`. Ví dụ
   `f"{name} {age} tuổi"` → `Nam 20 tuổi`. `f"Chào {name"` thiếu `}` đóng nên
   báo `SyntaxError: f-string: expecting '}'`.
7. Bất biến là không đổi nội dung sau khi tạo; gán vào ký tự báo `TypeError:
   'str' object does not support item assignment`. Cách đổi:
   `name = "T" + name[1:]` (hoặc `name = "Tan"`).
8. Kết quả:
   ```text
   07
   2026
   10
   True
   ```
   `code[-2:]` lấy hai ký tự cuối; `code[3:7]` lấy `2026`; chuỗi `AB-2026-07`
   dài 10 ký tự. Đáp án sai thường gặp: đếm `code[3:7]` ra năm chữ số.
9. `IndexError: string index out of range` vì `-10` vượt quá 4 ký tự của
   `"Minh"` (chỉ số âm hợp lệ từ `-1` đến `-4`). Lấy ký tự đầu bằng chỉ số âm:
   `name[-4]`, hoặc đơn giản `name[0]`.
10. `TypeError: 'str' object does not support item assignment`. Sửa:
    `name = "T" + name[1:]` rồi `print(name)`.
11. Sai. `"ha" * 3` lặp chuỗi nên ra `"hahaha"`. `"ha" + 3` báo
    `TypeError: can only concatenate str (not "int") to str` vì `+` không nối
    chuỗi với số. Đáp án sai thường gặp: nghĩ `+` cần số như `*`.

</details>
