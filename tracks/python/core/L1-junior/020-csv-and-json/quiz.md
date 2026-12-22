# Quiz: CSV và JSON

1. Vì sao không nên đọc CSV bằng `line.split(",")`? Cho một ví dụ hỏng.
2. Ô `12` trong CSV đọc bằng `DictReader` có kiểu gì? Trong JSON, số `12` đọc
   bằng `json.load` có kiểu gì?
3. Chọn CSV hay JSON, kèm lý do: (a) danh sách 5000 giao dịch gửi kế toán;
   (b) cấu hình có phần lồng trong phần.
4. `dump`, `dumps`, `load`, `loads`: hàm nào nhận file, hàm nào nhận hay trả về
   chuỗi?
5. **Đoán output.**
   ```python
   import json

   print(json.dumps([True, None, "a"]))
   print(json.loads("[1, 2.5]"))
   ```
6. **Đoán output.** Khóa sau khi đi một vòng qua JSON:
   ```python
   import json

   data = json.loads(json.dumps({1: "một"}))
   print(data)
   ```
7. `ensure_ascii=False` thay đổi điều gì? Bỏ đi thì dữ liệu đọc lại có sai không?
8. **Tìm lỗi.** File `a.json` chứa `{"x": 1,}`. `json.load` báo lỗi. Vì sao?
9. **Tìm lỗi.** Tổng `qty` in ra `35` thay vì `8`, dữ liệu là `3` và `5`. Khả
   năng cao nhất là gì?
10. Dữ liệu sau hỏng ở dòng thứ hai: `qty` là `"x"`. Viết vòng lặp đọc
    `csv.DictReader(file)`, bỏ dòng hỏng và đếm số dòng bị bỏ.

<details>
<summary>Đáp án gợi ý</summary>

1. Ô chứa dấu phẩy sẽ bị cắt đôi, ví dụ `"Bánh mì, trứng",25000`.
2. Chuỗi `"12"`; số nguyên `12`.
3. (a) CSV: dữ liệu dạng bảng, mở được bằng bảng tính. (b) JSON: CSV không diễn
   tả được phần lồng nhau.
4. `dump(data, file)` và `load(file)` dùng file; `dumps` trả về chuỗi, `loads`
   nhận chuỗi.
5. `[true, null, "a"]` rồi `[1, 2.5]`.
6. `{'1': 'một'}`. Khóa JSON luôn là chuỗi. Đáp án sai thường gặp: `{1: 'một'}`.
7. Chữ có dấu được ghi nguyên thay vì dạng `\uXXXX`. Bỏ đi thì file khó đọc bằng
   mắt nhưng đọc lại vẫn đúng.
8. JSON không cho dấu phẩy sau phần tử cuối, khác với Python.
9. Chưa đổi sang số nên `"3" + "5"` nối thành `"35"`.
10. ```python
    skipped = 0
    for row in csv.DictReader(file):
        try:
            quantity = int(row["qty"])
        except ValueError:
            skipped = skipped + 1
    ```
    `try` phải nằm trong vòng lặp để các dòng sau vẫn được đọc.

</details>
