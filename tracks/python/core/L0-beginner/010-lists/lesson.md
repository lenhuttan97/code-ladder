---
title: "List: tạo, duyệt, cắt và sửa"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/009-loops
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/introduction.html#lists  # tạo list, cắt, nối, sửa, append
  - https://docs.python.org/3/tutorial/datastructures.html#more-on-lists  # phương thức list: append, remove, sort, copy
  - https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types  # list, sửa theo chỉ số, del
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 5 Lists (sections 5.1–5.6, pp. 45–57)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 4 Lists, indexes, slices, methods, references (pp. 79–93)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo list, đếm phần tử bằng `len()`, lấy phần tử theo chỉ số, cắt đoạn và
  kiểm tra bằng `in`.
- Thêm, xóa, sửa và sắp xếp list bằng `append()`, `remove()`, `del`,
  `sort()`.
- Duyệt list bằng `for` để tính tổng và trung bình.
- Giải thích vì sao `b = a` làm hai tên cùng trỏ một list, và sao chép bằng
  `a[:]`; sửa lỗi `IndexError`, `ValueError`, `TypeError`.

# Giải thích

Bài 009 dạy lặp qua các số sinh ra từ `range`. Nhưng muốn giữ nhiều giá trị
thật — điểm của nhiều môn, các việc cần làm — ta cần một chỗ để chứa chúng.
**List** (danh sách) là dãy giá trị có thứ tự, viết trong ngoặc vuông, các
phần tử cách nhau bởi dấu phẩy: `[8, 7, 9]`. Khác chuỗi, list **sửa được**
sau khi tạo.

## 1. List là dãy có thứ tự

Các thao tác đọc giống chuỗi (bài 005): chỉ số bắt đầu từ `0`, chỉ số âm đếm
từ cuối, `len(scores)` là số phần tử, `scores[-2:]` cắt từ phần tử áp cuối
đến hết. Cắt `scores[a:b]` lấy từ vị trí `a` đến **trước** `b` và tạo ra
list mới. Toán tử `in` kiểm tra có phần tử đó trong list không:
`9 in scores` cho `True`. `print(scores)` hiện list kèm ngoặc vuông và dấu
nháy quanh chuỗi, ví dụ `['táo', 'cam']`; dấu nháy không phải nội dung phần
tử.

## 2. Thêm, xóa, sửa và sắp xếp

- Gán theo chỉ số để sửa: `scores[0] = 6` thay phần tử đầu.
- `scores.append(10)` thêm một phần tử vào cuối list.
- `scores.remove(7)` xóa phần tử **đầu tiên** bằng 7; nếu không có 7 thì báo
  `ValueError`.
- `del scores[1]` xóa phần tử ở vị trí 1.
- `scores.sort()` sắp xếp list **tại chỗ** (từ nhỏ đến lớn với số, theo thứ
  tự chữ cái với chuỗi), làm thay đổi chính list đó.

Các lệnh trên thay đổi chính list đang có; không cần gán lại `scores = ...`.
List chứa được nhiều kiểu, nhưng khi `sort()` nên dùng các phần tử so sánh
được với nhau (toàn số hoặc toàn chuỗi).

## 3. Duyệt list bằng `for`

`for score in scores:` lấy từng phần tử của list gán cho `score`, lần lượt
từ đầu đến cuối. Kết hợp với mẫu cộng dồn ở bài 009 để tính tổng, rồi chia
cho `len(scores)` để tính trung bình. Muốn vừa biết vị trí vừa biết giá trị,
có thể dùng `for i in range(len(scores)):` rồi đọc `scores[i]`; với người mới,
cách `for score in scores` thường ngắn và rõ hơn khi chỉ cần giá trị.

## 4. Gán list là chia sẻ cùng một list

Với số và chuỗi, gán `b = a` rồi đổi `b` không ảnh hưởng `a`. Với list thì
khác: `b = a` không chép nội dung, mà cho hai tên cùng trỏ tới **một** list.
Vì vậy `b.append(3)` cũng làm `a` thay đổi. Muốn một list độc lập, hãy sao
chép bằng `c = a[:]` (hoặc `c = a.copy()`); sửa `c` khi đó không ảnh hưởng
`a`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `lists_demo.py`

```python
scores = [8, 7, 9]
scores.append(10)
scores.remove(7)
scores.sort()
print("Điểm:", scores)
print("Số môn:", len(scores))
print("Môn đầu:", scores[0])
print("Hai môn cuối:", scores[-2:])
print("Có điểm 9 không?", 9 in scores)
scores[0] = 6
print("Sau khi sửa:", scores)
```

Kết quả:

```text
Điểm: [8, 9, 10]
Số môn: 3
Môn đầu: 8
Hai môn cuối: [9, 10]
Có điểm 9 không? True
Sau khi sửa: [6, 9, 10]
```

Vì sao viết thế này?

- `scores` bắt đầu có ba phần tử; `append(10)` thêm 10, `remove(7)` xóa 7,
  còn `[8, 9, 10]`; `sort()` xếp lại thành `[8, 9, 10]`.
- `scores[-2:]` lấy từ phần tử áp cuối đến hết, trả về một list mới.
- `9 in scores` trả về `True`, vì 9 có trong list.
- `scores[0] = 6` sửa trực tiếp phần tử đầu; không cần gán lại cả list.

## Cùng làm (We Do): `we_do_todo.py`

Yêu cầu: bắt đầu với `todo = ["học Python", "làm bài tập", "đi bộ"]`. Thêm
`"uống nước"` vào cuối, xóa `"đi bộ"`, rồi in danh sách, số việc và kiểm tra
có `"học Python"` không. Kết quả cần đạt:
`Việc cần làm: ['học Python', 'làm bài tập', 'uống nước']`,
`Số việc: 3`, `Có học Python không? True`. Gợi ý: dùng `append()`, `remove()`,
`len()`, `in`. Tự viết trước khi xem đáp án.

Đáp án (`we_do_todo.py`):

```python
todo = ["học Python", "làm bài tập", "đi bộ"]
todo.append("uống nước")
todo.remove("đi bộ")
print("Việc cần làm:", todo)
print("Số việc:", len(todo))
print("Có học Python không?", "học Python" in todo)
```

Kết quả:

```text
Việc cần làm: ['học Python', 'làm bài tập', 'uống nước']
Số việc: 3
Có học Python không? True
```

Điểm cần nhớ: `append` thêm vào cuối, `remove` xóa theo **giá trị** (không
phải theo vị trí). Sau khi xóa một việc, `len(todo)` là 3.

## Tự làm (You Do)

1. **`you_do_1_access.py`** — với `fruits = ["táo", "cam", "chuối", "xoài"]`,
   in phần tử đầu, phần tử cuối, hai phần tử đầu (dạng list), số phần tử, và
   kết quả `"cam" in fruits`. Kết quả mong đợi: `táo`, `xoài`,
   `['táo', 'cam']`, `4`, `True` (mỗi thứ một dòng).

2. **`you_do_2_modify.py`** — với `numbers = [3, 1, 2]`, thêm 4 vào cuối,
   sắp xếp tăng dần rồi in; sau đó xóa 2 rồi in lại. Kết quả mong đợi:
   `[1, 2, 3, 4]` rồi `[1, 3, 4]`.

3. **`you_do_3_sum.py`** — với `scores = [6, 8, 7]`, dùng `for` cộng dồn và in
   `Tổng: 21`, rồi in `Trung bình: 7.0` (tổng chia `len(scores)`).

4. **`you_do_4_copy.py`** — với `a = [1, 2]`, gán `b = a`, `b.append(3)`, in
   `a`; sau đó tạo `c = a[:]`, `c.append(4)`, in `a` và `c`. Kết quả mong đợi:
   `a sau khi sửa b: [1, 2, 3]`, `a sau khi sửa c: [1, 2, 3]`,
   `c: [1, 2, 3, 4]`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Lấy chỉ số vượt quá cuối list

Sai (`broken_index_range.py`):

```python
fruits = ["táo", "cam"]
print(fruits[5])
```

Lỗi thật:

```text
IndexError: list index out of range
```

Vì sao: list chỉ có 2 phần tử nên chỉ số hợp lệ là `0`, `1` (hoặc `-1`,
`-2`); vị trí 5 không tồn tại. Cách sửa: kiểm tra `len(fruits)` trước khi
truy cập, hoặc dùng chỉ số đúng như `fruits[1]`.

## 2. Xóa phần tử không có trong list

Sai (`broken_remove_missing.py`):

```python
fruits = ["táo", "cam"]
fruits.remove("chuối")
print(fruits)
```

Lỗi thật:

```text
ValueError: list.remove(x): x not in list
```

Vì sao: `remove` chỉ xóa phần tử có trong list; `"chuối"` không có nên báo
lỗi. Cách sửa: kiểm tra trước bằng `if "chuối" in fruits:` rồi mới
`fruits.remove("chuối")`.

## 3. Cộng list với số

Sai (`broken_add_int.py`):

```python
numbers = [1, 2]
print(numbers + 3)
```

Lỗi thật:

```text
TypeError: can only concatenate list (not "int") to list
```

Vì sao: dấu `+` nối hai list với nhau, không cộng một số vào từng phần tử.
Cách sửa: thêm từng phần tử bằng `numbers.append(3)`, hoặc nối hai list:
`numbers + [3]` cho `[1, 2, 3]`.

# Tóm tắt

- List là dãy giá trị có thứ tự trong ngoặc vuông, sửa được; chỉ số từ 0,
  chỉ số âm tính từ cuối; `s[a:b]` cắt từ `a` đến trước `b`; `len()` đếm và
  `in` kiểm tra thành viên.
- Thêm/xóa/sửa: `append(v)`, `remove(v)` (xóa giá trị đầu tiên khớp, báo
  `ValueError` nếu không có), `del s[i]`, gán `s[i] = v`, `sort()` xếp tại
  chỗ.
- Duyệt list bằng `for x in s:`; kết hợp cộng dồn để tính tổng, chia
  `len(s)` để tính trung bình.
- `b = a` chia sẻ cùng một list; muốn bản độc lập thì sao chép bằng `a[:]`
  hoặc `a.copy()`. Lỗi hay gặp: `IndexError`, `ValueError`, `TypeError`.
- Chuỗi bất biến (bài 005) khác list ở chỗ list sửa được tại chỗ.

Bài tiếp theo: `011-project-number-guess` — ghép vòng lặp, rẽ nhánh, `input`
và list để làm trò chơi đoán số.
