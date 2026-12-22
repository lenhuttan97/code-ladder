# Quiz: Mini-project sổ liên lạc

1. Vì sao `contacts.py` không có lệnh `input` và `print` nào?
2. Khóa của dict danh bạ là gì? Nếu có hai người cùng tên "Lan" thì cách lưu này
   gặp vấn đề gì?
3. Vì sao `add_contact` gán `contacts[name] = phone` ở dòng cuối cùng?
4. `add_contact` không có `return`, sao chỗ gọi vẫn thấy người mới?
5. **Đoán output.**
   ```python
   print("0901".isdecimal(), "09a1".isdecimal(), "".isdecimal())
   print(int("0042"))
   ```
6. Chuyển `try` ra ngoài vòng lặp `while` trong `contact_app.py` thì chương trình
   cư xử thế nào khi tìm tên không có?
7. **Tìm lỗi.** Đoạn dưới định xóa mọi số không đủ 10 chữ số. Lỗi gì, sửa sao?
   ```python
   contacts = {"A": "123", "B": "0901234567"}
   for name in contacts:
       if len(contacts[name]) != 10:
           del contacts[name]
   ```
8. `except Exception` thay cho `except ContactError` trong `contact_app.py` có
   gì không ổn?
9. Muốn thêm quy tắc "tên dài tối đa 50 ký tự", bạn sửa file nào, thêm gì?
10. Nêu hai lợi ích của `check_contacts.py` so với việc tự gõ lệnh vào chương
    trình để thử.

<details>
<summary>Đáp án gợi ý</summary>

1. Để dùng lại được với giao diện khác và kiểm tra tự động được.
2. Tên. Người thứ hai bị từ chối vì khóa phải duy nhất; muốn cho phép thì cần
   khóa khác, ví dụ số điện thoại.
3. Mọi kiểm tra xong mới sửa dữ liệu; có lỗi giữa chừng thì danh bạ vẫn nguyên.
4. Tham số và biến ở chỗ gọi cùng trỏ tới một dict; sửa tại chỗ thì cả hai đều
   thấy. Đáp án sai thường gặp: hàm phải trả dict về.
5. `True False False` rồi `42`.
6. Lỗi thoát khỏi vòng lặp, chương trình in lỗi một lần rồi kết thúc.
7. `RuntimeError: dictionary changed size during iteration`. Duyệt
   `for name in list(contacts):`.
8. Nó bắt cả lỗi lập trình như `NameError`, `TypeError`, rồi in ra như thể người
   dùng nhập sai.
9. `contacts.py`, trong `add_contact`:
   `if len(name) > 50: raise ContactError("tên quá dài")`.
10. Chạy lại được bao nhiêu lần cũng như nhau, và kiểm tra được các trường hợp
    sai mà không phải gõ lại từng lần.

</details>
