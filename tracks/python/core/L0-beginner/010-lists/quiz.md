# Quiz: List

1. List là gì? Viết một list gồm ba tên thành phố. Vì sao nói list sửa được
   còn chuỗi thì không?
2. Với `fruits = ["táo", "cam", "chuối", "xoài"]`, `fruits[0]`, `fruits[-1]`
   và `fruits[1:3]` cho gì? `fruits[:2]` có bao nhiêu phần tử?
3. `append(v)` khác `remove(v)` thế nào? `remove(v)` báo lỗi gì khi `v` không
   có trong list?
4. `scores.sort()` làm gì? Nó trả về list mới hay sửa list cũ? `scores[0] = 6`
   làm gì?
5. `len(scores)` và `9 in scores` dùng để làm gì? Khi nào `9 in scores` cho
   `False`?
6. Vì sao `b = a` với list rồi `b.append(3)` lại làm `a` đổi theo? Muốn list
   `c` độc lập với `a` thì làm sao?
7. **Đoán output.**
   ```python
   fruits = ["táo", "cam", "chuối"]
   fruits.remove("cam")
   fruits.append("xoài")
   print(fruits)
   print(len(fruits))
   print(fruits[-1])
   ```
   Màn hình in gì?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   fruits = ["táo", "cam"]
   print(fruits[5])
   ```
   Python báo gì? Vì sao? Sửa thế nào để in phần tử cuối mà không dùng
   `len()`?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   fruits = ["táo", "cam"]
   fruits.remove("chuối")
   ```
   Python báo gì? Vì sao? Sửa bằng `if` để chỉ xóa khi có.
10. **Tìm lỗi.** Một bạn viết:
    ```python
    numbers = [1, 2]
    print(numbers + 3)
    ```
    Python báo gì? Vì sao? Sửa để thêm 3 vào cuối list.
11. Một bạn nói: "`b = a` chép list `a` sang list `b` mới nên sửa `b` không
    ảnh hưởng `a`." Đúng hay sai? Giải thích bằng một ví dụ.
12. Với `a = [1, 2]`, sau đoạn code dưới đây `a` và `c` là gì?
    ```python
    c = a[:]
    c.append(3)
    c[0] = 9
    ```
    Giải thích vì sao `a` không đổi.

<details>
<summary>Đáp án gợi ý</summary>

1. List là dãy giá trị có thứ tự trong ngoặc vuông, ví dụ
   `["Hà Nội", "Huế", "Đà Nẵng"]`. List sửa được tại chỗ (gán phần tử,
   `append`, `remove`); chuỗi bất biến nên gán vào ký tự báo `TypeError`. Đáp
   án sai thường gặp: nói list không thay đổi được.
2. `fruits[0]` → `"táo"`; `fruits[-1]` → `"xoài"`; `fruits[1:3]` →
   `["cam", "chuối"]` (không tính vị trí 3); `fruits[:2]` có 2 phần tử
   `["táo", "cam"]`.
3. `append(v)` thêm `v` vào cuối; `remove(v)` xóa phần tử **đầu tiên** bằng
   `v`. Nếu `v` không có, `remove` báo
   `ValueError: list.remove(x): x not in list`.
4. `scores.sort()` sắp xếp list tại chỗ (tăng dần với số), không trả về list
   mới. `scores[0] = 6` thay phần tử đầu tiên bằng 6.
5. `len(scores)` cho số phần tử; `9 in scores` kiểm tra 9 có trong list không.
   Cho `False` khi 9 không có trong list. Đáp án sai thường gặp: nghĩ `9 in
   scores` kiểm tra chỉ số 9.
6. `b = a` không chép list mà cho cả hai tên cùng trỏ tới một list; sửa qua
   `b` là sửa list đó nên `a` thấy thay đổi. Muốn độc lập: `c = a[:]` hoặc
   `c = a.copy()`.
7. Sau `remove("cam")` còn `["táo", "chuối"]`; `append("xoài")` thành
   `["táo", "chuối", "xoài"]`. In:
   ```text
   ['táo', 'chuối', 'xoài']
   3
   xoài
   ```
8. `IndexError: list index out of range` vì list chỉ có 2 phần tử, chỉ số hợp
   lệ 0 và 1. Sửa để lấy phần tử cuối: `print(fruits[-1])`.
9. `ValueError: list.remove(x): x not in list` vì `"chuối"` không có trong
   `fruits`. Sửa:
   ```python
   if "chuối" in fruits:
       fruits.remove("chuối")
   ```
10. `TypeError: can only concatenate list (not "int") to list`, vì `+` nối
    hai list, không cộng số vào từng phần tử. Sửa: `numbers.append(3)` (hoặc
    `numbers = numbers + [3]`).
11. Sai. `b = a` làm cả hai tên cùng trỏ một list. Ví dụ `a = [1, 2]; b = a;
    b.append(3)` thì `a` cũng thành `[1, 2, 3]`. Muốn bản sao độc lập phải
    dùng `b = a[:]` hoặc `b = a.copy()`. Đáp án sai thường gặp: nghĩ gán list
    là sao chép.
12. `a` vẫn là `[1, 2]`; `c` là `[9, 2, 3]`. `a[:]` tạo một list mới độc lập
    nên `append` và gán `c[0] = 9` chỉ sửa `c`, không ảnh hưởng `a`.

</details>
