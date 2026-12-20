---
title: "Biến và in ra màn hình"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/001-install-and-run
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/introduction.html
  - https://docs.python.org/3/library/functions.html#print
  - https://peps.python.org/pep-0008/#naming-conventions
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 4 The absolute basics, indentation, comments, assignment, names (pp. 35–39); ch. 6 Strings, print options (p. 79)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 1 Python Basics, variables, variable names, print (pp. 18–25)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo biến bằng phép gán `=`, đọc giá trị biến, và gán lại giá trị mới cho
  biến đó.
- Đặt tên biến hợp lệ theo ba quy tắc và giải thích vì sao tên biến phân biệt
  chữ hoa chữ thường.
- In nhiều giá trị bằng `print()` với dấu phẩy, dùng `sep=` và `end=` để đổi
  cách in.
- Sửa lỗi `NameError` khi dùng biến chưa gán hoặc gõ sai tên biến.

# Giải thích

Ở bài 001, bạn đã chạy được file `.py` bằng `python3 ten_file.py`, biết
`print()` in chuỗi và đọc được `SyntaxError`, `NameError`. Bài này thêm
**biến** để chương trình nhớ giá trị và dùng lại nhiều lần.

Ví dụ bạn cần in tên mình ba lần. Nếu viết chuỗi `"Lan"` ba lần, lúc đổi tên
thành `"Minh"` bạn phải sửa cả ba chỗ. Biến cho phép viết `name = "Lan"` một
lần rồi dùng `name` ở cả ba chỗ; chỉ cần sửa một dòng khi đổi tên.

## 1. Biến và phép gán

**Biến** (variable) là một cái tên để trỏ tới một giá trị. **Phép gán**
(assignment) dùng dấu `=`: `age = 20` nghĩa là "từ giờ tên `age` trỏ tới giá
trị 20". Không cần khai báo kiểu trước như một số ngôn ngữ khác.

```python
age = 20
print(age)
```

Kết quả: `20`.

Phép gán tạo biến ngay lần đầu nếu biến chưa có. Gán lần sau thì
**ghi đè** (overwrite): giá trị cũ bị quên, giá trị mới thay vào. Vì vậy
`age = age + 1` chạy được: Python đọc giá trị cũ của `age` (20), cộng 1 thành
21, rồi gán 21 lại cho `age`. Dấu `=` không phải "bằng nhau" trong toán học
như bạn quen; nó là mệnh lệnh "đặt giá trị bên phải vào tên bên trái".

Biến đổi được giá trị mọi lúc. Ví dụ `x = 5` rồi `x = "năm"` là hợp lệ: tên
`x` chỉ đơn giản trỏ sang giá trị khác.

## 2. Quy tắc đặt tên biến

Tên biến chỉ được chứa chữ cái, chữ số và dấu gạch dưới `_`; **không được bắt
đầu bằng chữ số**; không được trùng với **từ khóa** của Python như `class`,
`if`, `for`. Tên có phân biệt hoa thường: `name`, `Name`, `NAME` là ba biến khác
nhau.

Theo quy ước PEP 8, tên biến viết thường và nối bằng gạch dưới:
`pet_name`, `total_price`. Hãy đặt tên mô tả nội dung: `price` dễ đọc hơn
`x`. Tên biến giống như nhãn dán trên từng ngăn tủ: nhãn rõ thì sau này tìm
lại mới nhanh.

## 3. In nhiều giá trị với `print()`

Khi truyền nhiều giá trị cách nhau bằng dấu phẩy, `print()` in chúng trên một
dòng, tự chèn **một dấu cách** giữa các giá trị, rồi xuống dòng:

```python
name = "Lan"
age = 20
print("Tên:", name, "tuổi:", age)
```

Kết quả: `Tên: Lan tuổi: 20`.

Hai tham số đặc biệt giúp đổi cách in:

- `sep="-"` đổi ký tự nằm giữa các giá trị (mặc định là dấu cách).
- `end=" "` đổi ký tự in sau giá trị cuối (mặc định là xuống dòng `\n`).

Ví dụ `print("A", "B", sep="-")` in `A-B`. `print("A", end="")` in `A` mà
không xuống dòng, nên lệnh `print()` kế tiếp viết tiếp ngay trên cùng dòng.

## 4. Đọc lỗi về biến

Hai lỗi hay gặp nhất:

- Dùng biến trước khi gán, hoặc gõ sai tên → `NameError: name '...' is not
  defined`.
- Đặt tên bắt đầu bằng số hoặc dùng từ khóa → `SyntaxError`, phát hiện trước
  khi chạy.

Khi gặp `NameError`, hãy tìm dòng được chỉ và kiểm tra: biến đã được gán chưa?
Tên có gõ đúng cả chữ hoa lẫn chữ thường không?

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `hello_variables.py`

```python
name = "Lan"
age = 20
city = "Hà Nội"
print("Tên:", name)
print("Tuổi:", age)
print("Thành phố:", city)
age = age + 1
print("Sang năm, tuổi:", age)
```

Kết quả:

```text
Tên: Lan
Tuổi: 20
Thành phố: Hà Nội
Sang năm, tuổi: 21
```

Vì sao viết thế này?

- Ba dòng đầu tạo ba biến để giữ dữ liệu, thay vì viết lại chuỗi ở mỗi lệnh.
- Mỗi lệnh `print()` có một chuỗi nhãn và một biến; dấu phẩy tự thêm dấu cách.
- Dòng `age = age + 1` đọc tuổi cũ (20), cộng 1, rồi ghi đè `age` thành 21;
  `print()` cuối in giá trị mới. Thử bỏ dòng gán lại: tuổi vẫn là 20.
- Tên biến viết thường, không dấu, dễ đọc.

## Cùng làm (We Do): `we_do_swap.py`

Yêu cầu: viết chương trình có hai biến `left = "trái"`, `right = "phải"`,
in ra trước khi đổi chỗ, đổi giá trị hai biến cho nhau, rồi in ra sau khi đổi
chỗ. Kết quả cần đạt: `Trước: trái phải` rồi `Sau: phải trái`. Gợi ý: nếu gán thẳng `left = right` thì giá trị cũ của `left` mất trước khi
kịp chép sang `right`. Hãy dùng một biến tạm để giữ `left` lại. Tự viết phần
đổi chỗ vào file trước rồi so với đáp án.

Đáp án (`we_do_swap.py`):

```python
left = "trái"
right = "phải"
print("Trước:", left, right)
tam = left
left = right
right = tam
print("Sau:", left, right)
```

Kết quả:

```text
Trước: trái phải
Sau: phải trái
```

Thứ tự ba dòng rất quan trọng: `tam = left` giữ giá trị cũ, `left = right` gán
giá trị bên phải, rồi `right = tam` trả giá trị cũ về bên phải. Thử bỏ dòng
`tam = left` để thấy kết quả sai.

## Tự làm (You Do)

1. **`you_do_1.py`** — tạo hai biến `pet_name` và `pet_age` cho một con thú
   cưng, in chúng với nhãn. Kết quả mong đợi: `Tên thú cưng: Miu` rồi `Tuổi: 2`.

2. **`you_do_2.py`** — in `A-B-C` bằng một lệnh `print()` với `sep="-"`, rồi
   in `không xuống dòng cùng dòng` bằng hai lệnh `print()` trong đó lệnh đầu
   dùng `end=" "`. Kết quả mong đợi: `A-B-C` rồi
   `không xuống dòng cùng dòng`.

3. **`you_do_3.py`** — tạo hai biến `price = 15000`, `quantity = 4`, in
   `Giá: 15000 đồng` rồi `Số lượng: 4`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra rằng
chúng báo đúng lỗi.

## 1. Dùng biến chưa được gán

Sai (`broken_undefined_var.py`):

```python
print("Thành phố:", city)
```

Lỗi thật:

```text
NameError: name 'city' is not defined
```

Vì sao: chưa có dòng gán nào tạo biến `city` trước lệnh `print()`. Cách sửa:
gán `city = "Hà Nội"` trước khi in. Chú ý: xóa dòng gán cũng gây lỗi tương tự.

## 2. Đặt tên biến bắt đầu bằng số

Sai (`broken_bad_name.py`):

```python
2nd_name = "Lan"
print(2nd_name)
```

Lỗi thật:

```text
SyntaxError: invalid decimal literal
```

Vì sao: tên biến không được phép bắt đầu bằng chữ số. Python đọc `2` như một
số rồi bối rối vì thấy chữ `nd_name` theo sau. Cách sửa: đổi thành
`second_name = "Lan"` và sửa cả hai dòng.

## 3. Gõ sai chữ hoa chữ thường

Sai (`broken_case.py`):

```python
Name = "Lan"
print(name)
```

Lỗi thật:

```text
NameError: name 'name' is not defined
```

Vì sao: `Name` và `name` là hai biến khác nhau. Bạn đã gán cho `Name` nhưng
lại in `name`. Cách sửa: dùng đúng một tên thống nhất, ví dụ viết `name =
"Lan"` rồi `print(name)`.

# Tóm tắt

- Biến là cái tên trỏ tới giá trị; `=` là phép gán, không phải dấu bằng toán
  học. Gán lần sau sẽ ghi đè giá trị cũ.
- Tên biến dùng chữ cái, chữ số, `_`, không bắt đầu bằng số, không trùng từ
  khóa, và phân biệt hoa thường. Quy ước PEP 8: viết thường nối bằng `_`.
- `print(a, b, c)` tự thêm dấu cách giữa các giá trị; `sep=` đổi dấu phân
  cách, `end=` đổi ký tự cuối dòng.
- Dùng biến trước khi gán hoặc gõ sai tên gây `NameError`. Đặt tên sai luật
  gây `SyntaxError`.

Bài tiếp theo: `003-data-types` — mỗi giá trị có một kiểu (`int`, `float`,
`str`, `bool`) và cách đổi qua lại giữa chúng.
