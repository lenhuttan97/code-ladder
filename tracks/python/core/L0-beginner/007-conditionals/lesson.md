---
title: "Rẽ nhánh với if, elif, else"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/006-input-and-cast
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/controlflow.html#if-statements  # if, elif, else, thụt lề
  - https://docs.python.org/3/reference/compound_stmts.html#if  # ngữ pháp câu lệnh if
  - https://peps.python.org/pep-0008/#indentation  # quy ước thụt lề 4 dấu cách
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 8 Control flow, if/elif/else, block structure (pp. 90–95)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 2 Flow Control, if/else/elif, truth tables (pp. 31–48)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết câu lệnh `if` với điều kiện so sánh và khối lệnh thụt lề đúng.
- Dùng `elif` và `else` để chọn đúng một nhánh trong nhiều trường hợp.
- Giải thích vì sao thứ tự kiểm tra các điều kiện quan trọng.
- Nhận biết và sửa lỗi thụt lề, dùng `=` thay cho `==`, và so sánh chuỗi
  `input()` với số.

# Giải thích

Bài 004 dạy toán tử so sánh trả về `True`/`False`, còn bài 006 dạy `input()`
luôn trả về chuỗi và `int()` đổi chuỗi sang số. Bài 007 cho chương trình
**ra quyết định**: chỉ chạy một đoạn code khi điều kiện đúng. Nhờ vậy chương
trình không còn chạy mọi dòng theo một đường cố định, mà có thể xếp loại
điểm, tính tiền vé, kiểm tra mật khẩu.

## 1. `if` và khối lệnh

**Câu lệnh `if`** kiểm tra một điều kiện. Cú pháp gồm chữ `if`, điều kiện,
dấu hai chấm `:` ở cuối dòng, rồi các dòng lệnh bên dưới **thụt vào** (thụt
lề) để tạo thành **khối lệnh**. Khối lệnh là nhóm câu lệnh chạy cùng nhau.
Theo quy ước PEP 8, thụt lề dùng 4 dấu cách.

```python
score = 9
if score >= 8:
    print("Giỏi")
```

Kết quả: `Giỏi`. Nếu điều kiện sai, Python bỏ qua cả khối lệnh thụt vào và
tiếp tục chạy dòng sau khối. `else:` là nhánh ngược lại: chạy khi điều kiện
của `if` sai. `else` không có điều kiện riêng.

```python
score = 4
if score >= 5:
    print("Đạt")
else:
    print("Chưa đạt")
```

Kết quả: `Chưa đạt`. Lưu ý `else:` thẳng hàng với `if`.

## 2. `elif` kiểm tra từ trên xuống

Khi có nhiều mức, dùng `elif` (viết tắt của "else if"). Python kiểm tra điều
kiện theo thứ tự từ trên xuống và chạy **nhánh đúng đầu tiên**, rồi bỏ qua
các nhánh còn lại. Vì vậy viết điều kiện từ hẹp đến rộng, như xếp loại:

- `score >= 8` → Giỏi
- `elif score >= 6.5` → Khá
- `elif score >= 5` → Đạt
- `else` → Chưa đạt

Nếu đảo `score >= 5` lên đầu, mọi điểm từ 5 trở lên (kể cả 9) đều dừng ở
nhánh Đạt. Không cần viết lại cận dưới ở mỗi `elif` vì nhánh trên đã loại
các trường hợp cao hơn. Chỉ có một nhánh (hoặc không nhánh nào) chạy cho mỗi
lần kiểm tra; `else:` là tùy chọn và nên đặt cuối cùng.

## 3. Thụt lề là cú pháp

Python dùng thụt lề để biết lệnh nào thuộc khối nào, không dùng cặp ngoặc
như một số ngôn ngữ khác. Mọi dòng trong cùng một khối phải thụt lề bằng
nhau. Thiếu thụt lề sau `if:` báo `IndentationError`; thụt lề lệch giữa các
dòng trong cùng khối cũng báo lỗi. Dòng thẳng hàng với `if` là dòng nằm
ngoài khối, sẽ chạy dù điều kiện đúng hay sai.

Hai nhầm lẫn hay gặp khi viết điều kiện: dùng `=` (gán) thay vì `==` (so
sánh), và so sánh chuỗi từ `input()` với số. Ví dụ `age = input("Tuổi: ")`
rồi `if age >= 18:` báo `TypeError`, vì `age` là `str`. Phải ép kiểu trước:
`age = int(input("Tuổi: "))`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Khi
chạy `run.sh`, dữ liệu được truyền sẵn nên dấu nhắc không tự xuống dòng; kết
quả dưới đây ghi như lúc bạn gõ trực tiếp.

## Ví dụ mẫu (I Do): `grade.py`

```python
score = float(input("Điểm: "))
if score >= 8:
    print("Xếp loại: Giỏi")
elif score >= 6.5:
    print("Xếp loại: Khá")
elif score >= 5:
    print("Xếp loại: Đạt")
else:
    print("Xếp loại: Chưa đạt")
print("Xong")
```

Chạy thật (gõ `9`):

```text
Điểm: 9
Xếp loại: Giỏi
Xong
```

Vì sao viết thế này?

- Dùng `float(input(...))` vì điểm có thể có phần lẻ như `6.5`.
- Bốn nhánh xếp từ điều kiện cao xuống thấp; nhánh đầu tiên đúng sẽ chạy và
  các nhánh sau bị bỏ qua.
- `else:` bắt mọi trường hợp còn lại (dưới 5), không cần điều kiện.
- Dòng `print("Xong")` không thụt lề nên nằm ngoài khối `if`; nó luôn chạy,
  dù xếp loại gì. Thử bỏ thụt lề của một dòng `print("Xếp loại: ...")` để
  thấy lỗi.

## Cùng làm (We Do): `we_do_ticket.py`

Yêu cầu: hỏi tuổi và tính loại vé: dưới 5 tuổi `Vào cửa miễn phí`, dưới 18
tuổi `Vé thiếu nhi`, còn lại `Vé người lớn`. Với tuổi `12`, kết quả cần đạt:
`Vé thiếu nhi`. Gợi ý: ép kiểu `int(input(...))`; dùng `if age < 5` trước,
rồi `elif age < 18`, cuối cùng `else`. Tự viết vào file trước khi xem đáp
án.

Đáp án (`we_do_ticket.py`):

```python
age = int(input("Tuổi: "))
if age < 5:
    print("Vào cửa miễn phí")
elif age < 18:
    print("Vé thiếu nhi")
else:
    print("Vé người lớn")
```

Kết quả (gõ `12`):

```text
Tuổi: 12
Vé thiếu nhi
```

Điểm cần nhớ: nhánh `elif age < 18` chỉ chạy khi `age < 5` đã sai, nên không
cần viết `age >= 5 and age < 18`. Thử gõ `4` và `30` để thấy hai nhánh còn
lại.

## Tự làm (You Do)

1. **`you_do_1_even_odd.py`** — hỏi một số nguyên, in `Chẵn` nếu chia hết cho
   2, ngược lại `Lẻ` (dùng `%`). Với `8` → `Chẵn`; với `7` → `Lẻ`.

2. **`you_do_2_temp.py`** — hỏi nhiệt độ (số nguyên); dưới 20 in `Lạnh`, dưới
   30 in `Mát`, còn lại `Nóng`. Với `15` → `Lạnh`; `25` → `Mát`; `32` →
   `Nóng`.

3. **`you_do_3_login.py`** — hỏi mật khẩu; nếu bằng `"python"` (phân biệt hoa
   thường) in `Đúng`, ngược lại `Sai`. Với `python` → `Đúng`; `Python` →
   `Sai`.

4. **`you_do_4_discount.py`** — hỏi tổng tiền (số nguyên); từ 100000 trở lên
   in `Giảm 10%`, ngược lại `Không giảm`. Với `120000` → `Giảm 10%`; `50000`
   → `Không giảm`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Dùng `=` thay cho `==` trong điều kiện

Sai (`broken_assign.py`):

```python
age = 18
if age = 18:
    print("Đủ tuổi")
```

Lỗi thật:

```text
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

Vì sao: `=` là phép gán, không tạo ra `True`/`False`; điều kiện phải dùng `==`
để so sánh. Cách sửa: `if age == 18:`. Đây là lỗi hay gặp vì thói quen viết
dấu bằng trong toán học.

## 2. Quên thụt lề khối lệnh sau `if:`

Sai (`broken_indent.py`):

```python
age = 15
if age >= 18:
print("Người lớn")
```

Lỗi thật:

```text
IndentationError: expected an indented block after 'if' statement on line 2
```

Vì sao: sau dấu `:` phải có khối lệnh thụt vào. Cách sửa: thêm 4 dấu cách
trước `print("Người lớn")`.

## 3. So sánh chuỗi từ `input()` với số

Sai (`broken_input_compare.py`):

```python
age = input("Tuổi: ")
if age >= 18:
    print("Đủ tuổi")
```

Lỗi thật (khi nhập `20`):

```text
TypeError: '>=' not supported between instances of 'str' and 'int'
```

Vì sao: `input()` trả về chuỗi `"20"`, còn `18` là số; Python không tự đổi
giúp. Cách sửa: ép kiểu ngay lúc nhập: `age = int(input("Tuổi: "))`.

# Tóm tắt

- `if <điều kiện>:` mở một khối lệnh thụt lề; điều kiện đúng thì khối chạy,
  sai thì bỏ qua. `else:` chạy khi `if` sai.
- `elif` kiểm tra lần lượt từ trên xuống; chỉ nhánh đúng đầu tiên chạy. Viết
  điều kiện từ hẹp đến rộng để tránh nhánh rộng che mất nhánh hẹp.
- Thụt lề 4 dấu cách (PEP 8) là cú pháp; dòng thẳng hàng với `if` nằm ngoài
  khối. Thiếu thụt lề báo `IndentationError`.
- Trong điều kiện dùng `==` để so sánh, không dùng `=`; ép kiểu `input()` trước
  khi so sánh với số.

Bài tiếp theo: `008-match-case` — thay chuỗi `elif` dài bằng `match` và khớp
mẫu đơn giản.
