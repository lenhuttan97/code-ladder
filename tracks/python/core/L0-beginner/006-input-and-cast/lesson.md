---
title: "Nhập dữ liệu với input() và ép kiểu"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/004-operators
  - tracks/python/core/L0-beginner/005-strings
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/functions.html#input  # input() luôn trả về str, bỏ newline cuối
  - https://docs.python.org/3/library/functions.html#int  # int() và ValueError
  - https://docs.python.org/3/library/functions.html#float  # float() và ValueError
  - https://docs.python.org/3/tutorial/inputoutput.html  # in biểu thức, f-string
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 6 Strings, int/float parsing (pp. 68–69); ch. 4 type conversions (pp. 43–44)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 1 Python Basics, str/int/float conversion (pp. 16–17, 25–27)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng `input()` để đọc một dòng người dùng nhập và giải thích vì sao kết quả
  luôn là chuỗi.
- Ép chuỗi sang số nguyên bằng `int()` và sang số thực bằng `float()`.
- Tính toán và in kết quả bằng f-string sau khi đã ép kiểu.
- Nhận biết và sửa lỗi `ValueError` khi dữ liệu nhập không phải số, và
  `TypeError` khi quên ép kiểu.

# Giải thích

Bài 005 dạy cắt, nối và định dạng chuỗi bằng f-string. Bài 006 dùng chuỗi đó
để nhận dữ liệu từ bàn phím: `input()` đọc người dùng gõ gì, nhưng luôn đưa
lại một chuỗi. Muốn cộng trừ với số vừa nhập, ta phải **ép kiểu** (chuyển từ
kiểu này sang kiểu khác). Hầu hết chương trình thực tế đều bắt đầu bằng việc
đọc dữ liệu vào và đổi nó về đúng kiểu.

## 1. `input()` đọc một dòng thành chuỗi

**Hàm** `input()` tạm dừng chương trình, chờ người dùng gõ một dòng rồi nhấn
Enter. Nó trả về nội dung dòng đó dưới dạng `str`, đã bỏ ký tự xuống dòng ở
cuối. Có thể truyền một chuỗi làm **lời nhắc** (prompt) để hiện lên màn hình
trước khi chờ, ví dụ `input("Tên bạn: ")`.

Điểm quan trọng: kể cả khi người dùng gõ `20`, `input()` vẫn trả về chuỗi
`"20"`, không phải số `20`. Vì vậy `age + 1` với `age` lấy từ `input()` báo
`TypeError`: phép cộng không nối chuỗi với số được (đã học ở bài 003).

## 2. Ép kiểu bằng `int()` và `float()`

- `int(x)` đổi `x` thành số nguyên. `int("20")` cho `20`, sau đó cộng trừ
  được.
- `float(x)` đổi `x` thành số thực. `float("12.5")` cho `12.5`, cần khi dữ
  liệu có phần thập phân như giá tiền, điểm số.
- `int("12.5")` báo `ValueError` vì `int()` chỉ nhận chuỗi là số nguyên;
  muốn cắt phần lẻ thì đổi qua `float` trước: `int(float("12.5"))` cho `12`.

Nếu người dùng gõ chữ như `hai mươi` khi chương trình gọi `int()`, Python
báo `ValueError`. Lỗi này xảy ra lúc chạy vì chỉ khi đó mới biết nội dung
người dùng nhập. Với dữ liệu thật, chương trình cần kiểm tra dữ liệu nhập;
bài sau (`if`) dạy cách ra quyết định khi dữ liệu đúng hay sai.

## 3. Dùng số sau khi ép kiểu

Sau khi ép kiểu, biến giữ số thật nên dùng được với mọi toán tử số học ở bài
004 và với f-string ở bài 005. Ví dụ `age = int(input("Tuổi: "))` rồi
`f"Năm sau bạn {age + 1} tuổi."` tính `age + 1` trước khi in. Chỉ cần ép
kiểu một lần lúc nhập, các dòng sau dùng số trực tiếp.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Khi
chạy `run.sh`, dữ liệu được truyền sẵn vào chương trình nên dấu nhắc không tự
xuống dòng; kết quả trong bài ghi như lúc bạn gõ trực tiếp (phần sau dấu hai
chấm là bạn gõ).

## Ví dụ mẫu (I Do): `input_demo.py`

```python
name = input("Tên bạn: ")
age_text = input("Tuổi của bạn: ")
age = int(age_text)
print(f"Chào {name}!")
print(f"Năm sau bạn {age + 1} tuổi.")
```

Chạy thật (gõ `Lan` rồi `20`):

```text
Tên bạn: Lan
Tuổi của bạn: 20
Chào Lan!
Năm sau bạn 21 tuổi.
```

Vì sao viết thế này?

- `name` nhận chuỗi `"Lan"` và chỉ cần in lại, không cần ép kiểu.
- `age_text` nhận chuỗi `"20"`; đặt tên có chữ `_text` để nhớ đây vẫn là
  chuỗi, chưa phải số.
- `age = int(age_text)` đổi sang số `20`; từ đây `age + 1` tính được.
- Hai dòng `print` dùng f-string để chèn `name` và `age + 1` vào câu.

## Cùng làm (We Do): `we_do_bill.py`

Yêu cầu: hỏi số lượng và đơn giá, rồi in `Tổng: <số tiền>`. Với số lượng 3
và đơn giá 12.5, kết quả cần đạt:

```text
Số lượng: 3
Đơn giá: 12.5
Tổng: 37.5
```

Gợi ý: số lượng là số nguyên nên dùng `int(input(...))`; đơn giá có số lẻ nên
dùng `float(input(...))`; in tổng bằng f-string `{quantity * price}`. Hãy tự
viết vào file trước khi xem đáp án.

Đáp án (`we_do_bill.py`):

```python
quantity = int(input("Số lượng: "))
price = float(input("Đơn giá: "))
print(f"Tổng: {quantity * price}")
```

Kết quả:

```text
Số lượng: 3
Đơn giá: 12.5
Tổng: 37.5
```

Điểm cần nhớ: `int` và `float` bọc ngay quanh `input(...)` để rút gọn hai
dòng thành một. `quantity * price` cho `3 * 12.5 = 37.5`; nếu quên `float`,
`int("12.5")` sẽ báo `ValueError`.

## Tự làm (You Do)

1. **`you_do_1_greet.py`** — hỏi tên rồi in `Chào <tên>!`. Với tên `Minh`,
   kết quả cần đạt: `Chào Minh!`.

2. **`you_do_2_age.py`** — hỏi tuổi bằng `int(input(...))`, in tuổi năm sau.
   Với tuổi `20`, kết quả cần đạt: `Năm sau bạn 21 tuổi.`.

3. **`you_do_3_sum.py`** — hỏi hai số nguyên, in tổng và tích trên hai dòng.
   Với hai số `4` và `5`, kết quả cần đạt: `Tổng: 9` rồi `Tích: 20`.

4. **`you_do_4_score.py`** — hỏi điểm bằng `float(...)`, in điểm sau khi cộng
   `0.5`. Với điểm `7.5`, kết quả cần đạt: `Điểm sau cộng: 8.0`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Quên ép kiểu sau `input()`

Sai (`broken_no_cast.py`):

```python
age = input("Tuổi: ")
print(age + 1)
```

Lỗi thật (khi nhập `20`):

```text
TypeError: can only concatenate str (not "int") to str
```

Vì sao: `age` là chuỗi `"20"`, không phải số; `+` không nối chuỗi với số
nguyên. Cách sửa: `age = int(input("Tuổi: "))` trước khi tính `age + 1`.

## 2. Dùng `int()` cho số có dấu chấm

Sai (`broken_int_decimal.py`):

```python
price = int(input("Giá: "))
print(price)
```

Lỗi thật (khi nhập `12.5`):

```text
ValueError: invalid literal for int() with base 10: '12.5'
```

Vì sao: `int()` chỉ nhận chuỗi biểu diễn số nguyên, không nhận dấu chấm.
Cách sửa: đổi sang `float(input("Giá: "))` nếu cần giữ phần thập phân.

## 3. Nhập chữ khi chương trình chờ số

Sai (`broken_text_number.py`):

```python
age = int(input("Tuổi: "))
print(age)
```

Lỗi thật (khi nhập `hai mươi`):

```text
ValueError: invalid literal for int() with base 10: 'hai mươi'
```

Vì sao: `int()` không hiểu chữ tiếng Việt là số. Cách sửa: nhập chữ số (ví
dụ `20`), và trong chương trình thật nên kiểm tra dữ liệu trước khi ép kiểu;
bài `if` sẽ dạy cách kiểm tra.

# Tóm tắt

- `input()` đọc một dòng thành `str` (bỏ ký tự xuống dòng cuối); chuỗi truyền
  vào là lời nhắc hiện ra trước khi chờ.
- `int()` đổi chuỗi số nguyên sang `int`; `float()` đổi chuỗi số thập phân
  sang `float`. Quên ép kiểu thường gây `TypeError` khi tính toán.
- Dữ liệu không đúng dạng số (chữ, hoặc `int("12.5")`) gây `ValueError` lúc
  chạy; cần kiểm tra dữ liệu nhập.
- Ép kiểu một lần lúc nhập rồi dùng số trực tiếp với toán tử và f-string.

Bài tiếp theo: `007-conditionals` — dùng `if`, `elif`, `else` để chương trình
chọn hướng đi theo điều kiện.
