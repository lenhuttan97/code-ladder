# Quiz: Đọc và ghi file

1. `with` giúp gì khi làm việc với file? Điều gì có thể xảy ra nếu quên đóng
   file?
2. So sánh ba chế độ `"r"`, `"w"`, `"a"` khi file **đã có** nội dung.
3. Vì sao nên ghi rõ `encoding="utf-8"` dù Python mới đã mặc định như vậy?
4. **Đoán output.**
   ```python
   from pathlib import Path

   path = Path("photos") / "2026" / "tet.jpg"
   print(path.name)
   print(path.parent.name)
   ```
5. Đọc file ba dòng bằng `for line in file: print(line)` thì màn hình có gì lạ?
   Sửa thế nào?
6. **Tìm lỗi.** Chạy chương trình 5 lần, bạn này vẫn chỉ thấy một dòng trong
   `log.txt`:
   ```python
   with open("log.txt", "w", encoding="utf-8") as file:
       file.write("đã chạy\n")
   ```
7. **Tìm lỗi.** `open("out/a.txt", "w")` báo `FileNotFoundError` dù đang ghi file
   mới. Vì sao?
8. File code nằm ở `/home/lan/app/main.py`. Bạn đứng ở `/home/lan` và chạy
   `python3 app/main.py`. `open("data.txt")` tìm file ở đâu?
9. Viết hàm `count_lines(path)` trả về số dòng, và `0` khi file không có.
10. Khi nào nên dùng `for line in file` thay vì `file.read()`?

<details>
<summary>Đáp án gợi ý</summary>

1. `with` đóng file khi ra khỏi khối, kể cả khi có lỗi. Quên đóng thì dữ liệu có
   thể chưa ghi hết xuống ổ đĩa.
2. `"r"` đọc từ đầu; `"w"` xóa hết rồi ghi; `"a"` giữ nguyên và ghi tiếp vào
   cuối.
3. Trước Python 3.15, `open` dùng bảng mã của hệ điều hành nên trên Windows
   tiếng Việt dễ hỏng. Ghi rõ thì mọi máy như nhau.
4. `tet.jpg` rồi `2026`.
5. Có dòng trống xen giữa, vì `line` còn `\n` và `print` xuống dòng thêm lần
   nữa. Dùng `print(line.strip())`.
6. `"w"` xóa nội dung cũ mỗi lần mở. Đổi thành `"a"`.
7. Thư mục `out` chưa có; `open` không tạo thư mục. Gọi
   `Path("out").mkdir(exist_ok=True)` trước.
8. Ở `/home/lan/data.txt`, tính từ thư mục đang đứng. Đáp án sai thường gặp:
   `/home/lan/app/data.txt`.
9. ```python
   def count_lines(path):
       count = 0
       try:
           with open(path, encoding="utf-8") as file:
               for line in file:
                   count = count + 1
       except FileNotFoundError:
           return 0
       return count
   ```
10. Khi file lớn hoặc xử lý được từng dòng: không phải nạp cả file vào bộ nhớ.

</details>
