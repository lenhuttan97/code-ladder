title: Comprehension: tạo danh sách, dict và set trong một biểu thức
+ https://docs.python.org/3/reference/expressions.html#displays-for-lists-sets-and-dictionaries

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi một vòng lặp "tạo danh sách rỗng rồi `append`" thành comprehension, và đổi ngược lại.
2. Viết list, dict và set comprehension có điều kiện lọc.
3. Phân biệt `if` lọc phần tử với `if ... else` chọn giá trị.
4. Quyết định khi nào vòng `for` thường dễ đọc hơn.

# Giải thích

Bài 013 đã dùng `list`, `dict`, `set`. Phần lớn code tạo ra chúng có chung một khuôn: danh sách rỗng, vòng lặp, điều kiện, `append`.
**Comprehension** viết khuôn đó thành một biểu thức.

## Từ vòng lặp sang comprehension

```text
result = []
for order in orders:            [ order["total"]          <- giá trị giữ lại
    if order["paid"]:             for order in orders     <- lặp qua đâu
        result.append(...)        if order["paid"] ]      <- giữ phần tử nào
```

Đọc theo thứ tự: "lấy `total`, với mỗi đơn trong `orders`, nếu đơn đã trả tiền". Ba phần này có mặt trong cả hai cách viết. Khác biệt là
comprehension nói **kết quả là gì**, còn vòng lặp mô tả từng bước tạo ra nó.

## Bốn dạng

| Viết | Tạo ra |
|---|---|
| `[x for ...]` | list |
| `{x for ...}` | set |
| `{k: v for ...}` | dict |
| `(x for ...)` | generator, bài 031 |

## Hai loại `if`

- `if` ở **cuối** lọc bỏ phần tử, và không có `else`.
- `a if điều_kiện else b` ở **đầu** chọn giá trị, và không bỏ phần tử nào.

# Ví dụ

## Ví dụ mẫu (I Do): đơn hàng

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

- Hai dòng đầu giống nhau: comprehension chỉ là cách viết khác của vòng lặp.
- Set bỏ khách trùng. Set không có thứ tự, nên ta `sorted` trước khi in.
- Dict comprehension đi qua `.items()` để có cả tên lẫn giá.

## Hai vòng `for`, và `if ... else`

@@code nested.py

Kết quả của `nested.py`:

@@out nested.py

Trong dòng `flatten`, hai `for` đứng theo **đúng thứ tự** như khi viết vòng lặp lồng nhau: vòng ngoài trước. Dòng `transpose` thì khác: đó là
một comprehension nằm **bên trong** một comprehension khác.

Hai `for` là mức tối đa còn dễ đọc. Cần ba vòng, hoặc vừa lồng vừa lọc phức tạp, thì viết vòng lặp thường hoặc tách thành hàm.

## Cùng làm (We Do): làm sạch email

Bỏ khoảng trắng, đổi sang chữ thường, bỏ email rỗng và email trùng. Điền chỗ trống:

```python
unique = ____ email.____ for email in emails ____ ____
```

Gợi ý: kiểu nào tự bỏ phần tử trùng? Chuỗi chỉ có khoảng trắng có được coi là rỗng không?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

## Tự làm (You Do)

Viết các hàm rồi so với `you_do.py`; `test_you_do.py` kiểm tra chúng.

1. `long_words(text, minimum)`: các từ dài từ `minimum` ký tự trở lên.
2. `index_by_id(users)`: đổi danh sách người dùng thành `dict` tra theo `id`.
3. `common_tags(posts)`: các nhãn xuất hiện ở ít nhất hai bài viết. Một bài ghi trùng nhãn thì chỉ tính một lần.

@@code you_do.py

Ở bài 3, `tags.count(tag)` duyệt cả danh sách cho từng nhãn, tức O(n²). Dữ liệu lớn thì dùng `collections.Counter`.

# Lỗi hay gặp

`misconceptions.py` chạy cả bốn trường hợp:

@@code misconceptions.py

@@out misconceptions.py

1. **Viết `else` ở phần lọc.** `if` cuối chỉ trả lời giữ hay bỏ. Muốn thay giá trị thì đưa lên đầu: `[n if n % 2 else 0 for n in range(5)]`.
2. **Đảo thứ tự hai `for`.** Vòng nào tạo ra biến thì phải đứng trước vòng dùng biến đó: `for row in rows for value in row`.
3. **Khóa trùng trong dict.** Giá trị sau ghi đè giá trị trước mà không báo gì. Kiểm tra khóa có duy nhất không trước khi dùng.
4. **Dùng comprehension để gọi `print`.** Nó tạo ra một danh sách `None` vô ích. Chỉ cần tác dụng phụ thì dùng `for`.

# Tóm tắt

- Comprehension gồm: giá trị giữ lại, lặp qua đâu, giữ phần tử nào.
- Ngoặc vuông cho list; ngoặc nhọn cho set, thêm `k: v` thì thành dict.
- `if` cuối để lọc, `if ... else` đầu để chọn giá trị.
- Quá hai vòng `for`, hoặc cần tác dụng phụ, thì dùng vòng lặp thường.

Bài tiếp theo: `031-iterators-generators`, xử lý từng phần tử mà không tạo cả danh sách.
=====QUIZ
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
