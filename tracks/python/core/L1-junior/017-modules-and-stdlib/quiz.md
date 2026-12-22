# Quiz: Module và thư viện chuẩn

1. Module là gì? File `bill_tools.py` được import bằng tên nào?
2. Với `import math` và `from math import sqrt`, viết cách tính căn bậc hai của
   16 cho từng trường hợp.
3. File `a.py` có dòng `print("A")` nằm ngoài hàm. `b.py` có hai dòng
   `import a`. Chạy `b.py`, chữ `A` hiện mấy lần?
4. `__name__` có giá trị gì khi file được chạy trực tiếp? Khi được import?
5. Vì sao phần chạy thử nên nằm trong `if __name__ == "__main__":`?
6. **Tìm lỗi.** Một bạn tạo `math.py` để ghi bài tập toán; file khác trong cùng
   thư mục báo module `math` không có `sqrt`. Nguyên nhân có thể là gì?
7. **Tìm lỗi.** `import pricing.py` sai ở đâu?
8. **Đoán output.**
   ```python
   from math import floor, ceil

   print(floor(4.7), ceil(4.1))
   ```
9. Vì sao nên tránh `from module import *`?
10. Bạn cần tính trung vị của một list số. Nêu các bước bạn làm trước khi tự
    viết hàm.

<details>
<summary>Đáp án gợi ý</summary>

1. Một file `.py` chứa code dùng lại được. Tên là `bill_tools`.
2. `math.sqrt(16)` và `sqrt(16)`; đều cho `4.0`.
3. Một lần. Lần import thứ hai dùng lại module đã nạp. Đáp án sai thường gặp:
   hai lần.
4. `"__main__"` khi chạy trực tiếp; tên module khi được import.
5. Để nó chạy khi thử riêng file đó mà không chạy khi file khác import.
6. `math.py` của bạn có thể bị nạp thay cho module chuẩn vì thư mục chương trình
   được tìm trước. (Trên bản Python có `math` nạp sẵn thì lỗi không xảy ra,
   nhưng vẫn nên đổi tên.)
7. `import` dùng tên module, không có đuôi. Sửa: `import pricing`.
8. `4 5`.
9. Mọi tên bị đưa vào file, có thể đè tên đang dùng, và người đọc không biết
   hàm từ đâu ra.
10. Tra mục lục thư viện chuẩn, thấy `statistics`, đọc `median`, thử với một
    list nhỏ biết trước kết quả, rồi dùng `from statistics import median`.

</details>
