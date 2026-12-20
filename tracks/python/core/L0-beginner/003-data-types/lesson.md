---
title: "Kiểu dữ liệu cơ bản: int, float, str, bool"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/002-hello-world
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/stdtypes.html
  - https://docs.python.org/3/library/functions.html  # type, int, float, str
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 4 The absolute basics, numbers, type conversions, None (pp. 43–44); ch. 6 Strings, int/float parsing (pp. 68–69)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 1 Python Basics, data types and str/int/float (pp. 16–17, 25–27)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra bốn kiểu cơ bản `int`, `float`, `str`, `bool` trong ví dụ và dùng
  `type()` để kiểm tra kiểu của một giá trị.
- Giải thích vì sao `42` khác `"42"` và vì sao không thể cộng chuỗi với số.
- Chuyển đổi qua lại bằng `int()`, `float()`, `str()`, kể cả trường hợp
  `int("12.5")` bị lỗi.
- Đọc và sửa lỗi `TypeError`, `ValueError` khi dùng sai kiểu.

# Giải thích

Bài 002 cho bạn biết biến trỏ tới một giá trị và `print()` in giá trị ra.
Không phải giá trị nào cũng giống nhau: `20` cộng được, còn `"Xin chào"`
không. Mỗi giá trị có một **kiểu dữ liệu** (data type); biết kiểu giúp chọn
phép toán đúng và đọc lỗi nhanh.

## 1. Bốn kiểu dữ liệu cơ bản

**Kiểu dữ liệu** là loại của giá trị: số nguyên, số thập phân, chuỗi ký tự,
hay đúng/sai.

- `int` (**integer**, số nguyên): các số nguyên như `20`, `-3`, `0`, `2026`.
  Không có dấu chấm thập phân.
- `float` (**floating-point**, số thực): các số có phần thập phân như `19.5`,
  `-0.25`, `3.0`. Dấu chấm là dấu thập phân trong Python. Dù `3.0` bằng số
  nguyên 3, Python vẫn coi nó là `float`.
- `str` (**string**, chuỗi): văn bản đặt trong dấu nháy, như `"Minh"`,
  `"19.5"`, `"42"`, `""` (chuỗi rỗng). Dấu nháy báo cho Python biết đây là
  chữ, không phải số.
- `bool` (**boolean**): chỉ có hai giá trị `True` (đúng) và `False` (sai).
  Viết đúng chữ hoa chữ thường; không có dấu nháy.

Hàm `type()` cho biết kiểu của một giá trị: `type(20)` trả về
`<class 'int'>`. Hàm là đoạn code có tên, làm một việc; khi gọi phải đưa giá
trị vào trong ngoặc.

## 2. Vì sao `42` khác `"42"`?

`42` là số nguyên, còn `"42"` là chuỗi hai ký tự `'4'` và `'2'`. Với số, bạn
cộng trừ nhân chia được; với chuỗi, dấu `+` là nối chuỗi:
`"Hà" + " Nội"` thành `"Hà Nội"`. Dấu `+` không nối một chuỗi với một số:

```python
"Tuổi: " + 20
```

Python không biết bạn muốn cộng hay nối, nên báo
`TypeError: can only concatenate str (not "int") to str`. Tương tự, `"10" -
3` bị lỗi vì phép trừ không dùng cho chuỗi.

Muốn in chuỗi với số, dùng hai cách: `print("Tuổi:", 20)` (dấu phẩy, đã học
ở bài 002) hoặc đổi số thành chuỗi bằng `str()`.

## 3. Chuyển đổi kiểu dữ liệu

Có ba hàm đổi kiểu cơ bản:

- `int(x)` đổi sang số nguyên. `int("42")` cho `42`; `int(12.9)` cắt phần lẻ
  thành `12` (không làm tròn); `int("12.5")` báo lỗi vì chuỗi có dấu chấm.
- `float(x)` đổi sang số thực. `float("3.14")` cho `3.14`; `float(10)` cho
  `10.0`.
- `str(x)` đổi sang chuỗi. `str(29)` cho `"29"`; nối được với chuỗi khác.

Một giá trị **chuyển được** chỉ khi nội dung hợp lệ với kiểu đích. `int("42")`
được, `int("bốn mươi hai")` hoặc `int("12.5")` báo `ValueError`. Đây là lỗi
lúc chạy, vì Python chỉ biết nội dung chuỗi khi chạy tới lệnh đó.

## 4. Giá trị đúng/sai và `bool()`

`bool` xuất hiện nhiều ở các bài sau khi so sánh. Hai giá trị `True`, `False`
không phải chuỗi: viết `flag = true` (chữ thường) sẽ gây `NameError`. Hàm
`bool(x)` đổi giá trị sang đúng/sai: số `0` thành `False`, số khác `0` thành
`True`; chuỗi rỗng `""` thành `False`, chuỗi khác rỗng (kể cả `"0"`) thành
`True`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `data_types_demo.py`

```python
age = 20
price = 19.5
name = "Minh"
is_student = True

print(age, type(age))
print(price, type(price))
print(name, type(name))
print(is_student, type(is_student))
```

Kết quả:

```text
20 <class 'int'>
19.5 <class 'float'>
Minh <class 'str'>
True <class 'bool'>
```

Vì sao viết thế này?

- Mỗi biến giữ một kiểu khác nhau: `age` là số nguyên, `price` có dấu chấm
  nên là `float`, `name` đặt trong nháy nên là `str`, `is_student` là `True`
  không nháy nên là `bool`.
- `print(age, type(age))` in cả giá trị lẫn kiểu; dấu phẩy tự chèn dấu cách.
- Chú ý `"19.5"` trong nháy sẽ là `str`; thiếu nháy `19.5` là `float`; thiếu
  nháy với chữ `Minh` sẽ bị `NameError`.

## Cùng làm (We Do): `we_do_conversions.py`

Yêu cầu: bắt đầu với chuỗi `age_text = "12"` và `score_text = "9.5"`. Hãy
đổi `age_text` thành số nguyên để in tuổi và tuổi sang năm; đổi `score_text`
thành số thực rồi cộng thêm `0.5`; cuối cùng đổi `age` thành chuỗi và nối
thêm dấu `!`. Gợi ý: dùng `int()`, `float()`, `str()` đúng chỗ. Đáp án in ra
bốn dòng bắt đầu bằng `Năm tuổi:`, `Sang năm:`, `Điểm:`, `Thành chuỗi:`; tự
viết trước khi xem đáp án.

Đáp án (`we_do_conversions.py`):

```python
age_text = "12"
age = int(age_text)
print("Năm tuổi:", age)
print("Sang năm:", age + 1)
score_text = "9.5"
score = float(score_text)
print("Điểm:", score + 0.5)
number_text = str(age)
print("Thành chuỗi:", number_text + "!")
```

Kết quả:

```text
Năm tuổi: 12
Sang năm: 13
Điểm: 10.0
Thành chuỗi: 12!
```

Điểm cần thấy: `age` là `int` nên `age + 1` cộng được; `score` là `float`
nên `score + 0.5` ra `10.0` (có `.0`); dòng cuối chỉ nối được chuỗi với
chuỗi, nên phải `str(age)` trước khi cộng `"!"`.

## Tự làm (You Do)

1. **`you_do_1_types.py`** — tạo bốn biến `count = 5`, `length = 2.5`,
   `label = "hộp"`, `ready = False`; in `type()` của từng biến trên bốn dòng
   theo thứ tự `<class 'int'>`, `<class 'float'>`, `<class 'str'>`,
   `<class 'bool'>`.

2. **`you_do_2_receipt.py`** — một hóa đơn có `quantity = 3` (số nguyên),
   `price = 12.5` (số thực), `total = quantity * price`. In ba dòng:
   `Số lượng: 3`, `Đơn giá: 12.5`, `Tổng: 37.5`.

3. **`you_do_3_bool_values.py`** — in `bool(0)`, `bool(1)`, `bool("")`,
   `bool("0")`, mỗi cái một dòng, theo thứ tự `False`, `True`, `False`, `True`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Cộng chuỗi với số

Sai (`broken_concat.py`):

```python
age = 20
print("Tuổi: " + age)
```

Lỗi thật:

```text
TypeError: can only concatenate str (not "int") to str
```

Vì sao: dấu `+` nối được hai chuỗi, hoặc cộng hai số, nhưng không nối chuỗi
với số. Cách sửa: dùng dấu phẩy `print("Tuổi:", age)` hoặc đổi số thành
chuỗi `print("Tuổi: " + str(age))`.

## 2. Đổi chuỗi có dấu chấm sang `int`

Sai (`broken_int_text.py`):

```python
age = int("12.5")
print(age)
```

Lỗi thật:

```text
ValueError: invalid literal for int() with base 10: '12.5'
```

Vì sao: `int()` chỉ nhận chuỗi là số nguyên; dấu chấm làm nó không hiểu.
Cách sửa: nếu muốn số thực, dùng `float("12.5")`; nếu chắc chắn muốn cắt
phần lẻ, đổi qua `float` rồi `int`: `int(float("12.5"))` cho `12`. (Với số
thực `int(12.5)` cũng cắt thành `12`.)

## 3. Viết `true` thay vì `True`

Sai (`broken_bool_case.py`):

```python
flag = true
print(flag)
```

Lỗi thật:

```text
NameError: name 'true' is not defined. Did you mean: 'True'?
```

Vì sao: Python phân biệt chữ hoa chữ thường; giá trị đúng/sai phải viết
`True` và `False`. Cách sửa: `flag = True`.

# Tóm tắt

- Bốn kiểu cơ bản: `int` (số nguyên), `float` (số có dấu chấm), `str` (văn
  bản trong nháy), `bool` (`True`/`False`). `type(x)` cho biết kiểu.
- `42` và `"42"` khác nhau: số làm toán được, chuỗi thì nối chữ; `+` không
  nối chuỗi với số.
- `int()`, `float()`, `str()` đổi kiểu; `int("12.5")` bị `ValueError`, còn
  `int(12.5)` cắt thành `12`.
- `bool(0)` và `bool("")` là `False`; số khác 0 và chuỗi khác rỗng (kể cả
  `"0"`) là `True`.
- Sai kiểu thường báo `TypeError` hoặc `ValueError`; đọc dòng lỗi để biết
  giá trị nào sai kiểu.

Bài tiếp theo: `004-operators` — dùng toán tử số học, so sánh và logic để
tính toán và ra quyết định.
