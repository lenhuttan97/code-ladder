# Quiz: Comprehension

Trả lời mà không mở lại bài.

1. Viết lại thành comprehension:

   ```python
   result = []
   for name in names:
       if name.startswith("A"):
           result.append(name.upper())
   ```

2. Viết lại thành vòng lặp: `{word: len(word) for word in words if word}`.
3. `[n for n in nums if n > 0]` và `[n if n > 0 else 0 for n in nums]` khác nhau thế nào? Cho `nums = [3, -1]`.
4. Đoán kết quả: `[a + b for a in "xy" for b in "12"]`.
5. `{len(w) for w in ["an", "bo", "cat"]}` có mấy phần tử? Vì sao?
6. Tìm lỗi: `[cell for cell in row for row in table]`.
7. Hai người dùng cùng tên. `{u["name"]: u for u in users}` mất gì? Làm sao biết là đã mất?
8. Đoạn nào nên giữ là vòng `for`: (a) lấy tên từ danh sách người dùng; (b) gửi email cho từng người. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. `[name.upper() for name in names if name.startswith("A")]`.
2. `result = {}`; lặp `words`; `if word: result[word] = len(word)`.
3. Dạng đầu bỏ số không dương: `[3]`. Dạng sau thay bằng 0: `[3, 0]`.
4. `['x1', 'x2', 'y1', 'y2']`.
5. 2 phần tử (`2` và `3`): set bỏ trùng.
6. `row` được dùng trước khi có. Đổi thành `for row in table for cell in row`.
7. Người trước bị ghi đè. So `len(dict)` với `len(users)`.
8. (b): việc cần là tác dụng phụ, không phải danh sách kết quả.

</details>
