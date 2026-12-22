# Quiz: Python là gì? Cài Python và chạy chương trình đầu tiên

1. Kể hai cách chạy code Python. Cách nào dùng để viết chương trình dài và
   cách nào để thử nhanh một phép tính?
2. Trong file `.py`, vì sao không được viết dấu `>>>` trước lệnh `print()`?
3. Lệnh nào kiểm tra phiên bản Python đã cài? Lệnh nào chạy file
   `hello.py`? Bản ổn định lúc viết bài là bản nào?
4. Trên Windows, tài liệu python.org hiện khuyên cài Python bằng công cụ nào?
   Trên Linux thì nên dùng cách nào?
5. Dấu nhắc `>>>` xuất hiện khi nào? Làm sao thoát khỏi nó?
6. Giải thích điều gì xảy ra khi Python gặp `SyntaxError` so với `NameError`.
   Lỗi nào xảy ra trước khi chương trình chạy?
7. **Đoán output.** File `test.py` có hai dòng:
   ```python
   print("Xin chào")
   print("Tạm biệt")
   ```
   Khi gõ `python3 test.py`, màn hình in ra gì? Nếu gõ từng dòng trong REPL
   thì có thêm dấu gì trong code bạn gõ?
8. **Tìm lỗi.** File `chao.py` chứa dòng `print("Chào bạn)` (thiếu dấu nháy
   đóng). Python báo loại lỗi nào và ở dòng mấy? Sửa thế nào?
9. Bạn gõ `prnt("Hello")`. Python báo gì? Vì sao lỗi này khác lỗi thiếu dấu
   nháy đóng?
10. Bạn chép một đoạn phiên REPL vào `bai.py`:
    ```text
    >>> print("Hi")
    ```
    Rồi chạy `python3 bai.py`. Chuyện gì xảy ra? Sửa file thế nào?
11. **Giải thích cơ chế.** Vì sao nói CPython vừa biên dịch vừa thông dịch?
    File `.pyc` được tạo khi nào và nằm ở đâu? Nó làm chương trình chạy nhanh
    hơn hay chỉ giúp nạp nhanh hơn?
12. **Ưu và nhược điểm.** Nêu một ưu điểm và một nhược điểm của Python. Vì sao
    lỗi kiểu trong Python thường lộ lúc chạy thay vì bị bắt trước khi chạy?

<details>
<summary>Đáp án gợi ý</summary>

1. REPL: gõ `python3` rồi Enter, thấy dấu `>>>`, thử nhanh từng dòng. File
   script: viết vào `ten_file.py` rồi chạy `python3 ten_file.py`, dùng cho
   chương trình nhiều dòng.
2. `>>>` chỉ là dấu nhắc của REPL, không phải cú pháp Python. Chép vào file
   sẽ bị `SyntaxError: invalid syntax`.
3. Kiểm tra: `python3 --version` (Windows có thể là `py --version`). Chạy file:
   `python3 hello.py`. Bản ổn định lúc viết bài: Python 3.15.3 (8/12/2026).
4. Windows: Python install manager (tải từ python.org/downloads; full installer
   cũ đã deprecated theo docs.python.org/3/using/windows.html). Linux: trình
   quản lý gói của hệ điều hành như `sudo apt install python3`.
   Đáp án sai thường gặp: nói Linux phải tải file `.exe` hoặc tự biên dịch.
5. Khi mở REPL bằng `python3`. Thoát bằng `exit()` (hoặc Ctrl-D trên
   macOS/Linux, Ctrl-Z rồi Enter trên Windows).
6. `SyntaxError` là lỗi cú pháp, Python phát hiện trước khi chạy chương trình;
   nó chỉ dòng và dấu `^` ở chỗ sai. `NameError` xảy ra lúc đang chạy, khi
   Python gặp một tên chưa được định nghĩa, ví dụ `prnt`.
7. Kết quả:
   ```text
   Xin chào
   Tạm biệt
   ```
   Trong REPL bạn gõ hai dòng tương tự nhưng không gõ `>>>`; dấu `>>>` do
   Python tự hiện. Đáp án sai thường gặp: quên rằng trong file `.py` không
   viết `>>>`.
8. `SyntaxError: unterminated string literal (detected at line 1)`. Sửa:
   thêm dấu `"` đóng sau chữ `bạn`, thành `print("Chào bạn")`.
9. `NameError: name 'prnt' is not defined. Did you mean: 'print'?` Vì tên hàm
   gõ sai, Python không tìm thấy tên đó lúc chạy. Thiếu dấu nháy đóng là lỗi
   cú pháp (`SyntaxError: unterminated string literal`), bị bắt trước khi
   chạy.
10. Python báo `SyntaxError: invalid syntax` vì dòng bắt đầu bằng `>>>`. Sửa:
    xóa `>>>`, chỉ giữ `print("Hi")`.
11. CPython dịch mã nguồn thành bytecode (bước biên dịch) rồi trình thông dịch
    chạy từng lệnh bytecode (bước thông dịch). File `.pyc` được tạo khi một
    module được import, lưu trong `__pycache__/ten_module.cpython-314.pyc`.
    File chạy trực tiếp bằng `python3 hello.py` được dịch lại mỗi lần và không
    lưu cache. `.pyc` chỉ giúp nạp nhanh hơn, không làm chương trình chạy
    nhanh hơn. Đáp án sai thường gặp: nói Python không biên dịch gì, hoặc nói
    `.pyc` là mã máy.
12. Ví dụ ưu điểm: cú pháp dễ đọc, viết nhanh, thư viện chuẩn lớn. Ví dụ nhược
    điểm: vòng lặp tính toán thuần thường chậm hơn C/Java; bản mặc định có GIL
    nên đa luồng CPU-bound kém hiệu quả. Lỗi kiểu lộ lúc chạy vì Python kiểm
    tra kiểu động: biến không khai báo kiểu, giá trị mang kiểu và chỉ được
    kiểm tra khi lệnh thực sự chạy. Đáp án sai thường gặp: nói Python bắt mọi
    lỗi kiểu trước khi chạy như Java, hoặc nói dynamic typing làm Python luôn
    nhanh hơn ngôn ngữ biên dịch.

</details>
