---
title: "Toán tử: số học, so sánh và logic"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/003-data-types
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/reference/expressions.html
  - https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
  - https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
  - https://docs.python.org/3/library/stdtypes.html#comparisons
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 4 The absolute basics, expressions, / vs //, precedence (pp. 39–41); ch. 8 Control flow, Boolean operators and chained comparisons (pp. 99–101)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 1 math operators (pp. 14–15); ch. 2 comparison and Boolean operators (pp. 33–37)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng các toán tử số học `+`, `-`, `*`, `/`, `//`, `%`, `**` và phân biệt
  `/` với `//`.
- Tính đúng biểu thức có nhiều toán tử nhờ quy tắc ưu tiên và dấu ngoặc.
- Dùng toán tử so sánh để tạo giá trị `bool`, và phân biệt `=` với `==`.
- Kết hợp điều kiện bằng `and`, `or`, `not`; giải thích và sửa lỗi
  `TypeError`, `ZeroDivisionError`.

# Giải thích

Bài 003 dạy bốn kiểu dữ liệu và cách đổi kiểu. Giờ ta dùng **toán tử**
(operator) — ký hiệu như `+`, `>`, `and` — để tính toán với số, so sánh giá
trị, và tạo điều kiện đúng/sai. Đây là nguyên liệu cho câu lệnh `if` và vòng
lặp ở các bài sau.

## 1. Toán tử số học

Với hai số `a = 7`, `b = 2`:

- `a + b` cộng, `a - b` trừ, `a * b` nhân.
- `a / b` **chia lấy kết quả thực**, luôn trả về `float`: `7 / 2` là `3.5`.
  Ngay cả `4 / 2` cũng cho `2.0`.
- `a // b` **chia lấy phần nguyên** (floor): `7 // 2` là `3`.
- `a % b` lấy **phần dư**: `7 % 2` là `1` vì 7 = 2 * 3 + 1.
- `a ** b` lũy thừa: `7 ** 2` là `49`.

**Thứ tự ưu tiên** (precedence): `**` trước, rồi `*`, `/`, `//`, `%`, cuối
cùng là `+`, `-`. Phép cùng mức làm từ trái sang phải. Cặp ngoặc `()` đổi thứ
tự: `2 + 3 * 4` là `14`, còn `(2 + 3) * 4` là `20`. Khi phân vân, thêm ngoặc
cho rõ ý.

Ví dụ: chia 7 chiếc bánh cho 2 người; mỗi người `7 // 2 = 3` chiếc nguyên,
dư `7 % 2 = 1`. Chia 70 000 đồng dùng `70000 / 2 = 35000.0`.

## 2. Toán tử so sánh và `bool`

Toán tử so sánh nhận hai giá trị và trả về `True` hoặc `False`, ví dụ
`10 > 3` cho `True`. Các toán tử: `==` bằng, `!=` khác, `<` nhỏ hơn, `>` lớn hơn, `<=` nhỏ hơn
hoặc bằng, `>=` lớn hơn hoặc bằng. Chúng dùng được với số và chuỗi (chuỗi so
theo thứ tự ký tự), nhưng so chuỗi với số như `"10" > 5` sẽ báo `TypeError`.

Đừng nhầm `=` với `==`:

- `age = 18` là **gán**, đặt 18 vào biến `age`; không trả về đúng/sai.
- `age == 18` là **so sánh**, hỏi "age có bằng 18 không?", trả về
  `True`/`False`.

## 3. Toán tử logic `and`, `or`, `not`

Khi có nhiều điều kiện, ghép chúng bằng:

- `and`: đúng khi **cả hai** điều kiện đúng. `True and False` là `False`,
  `True and True` là `True`.
- `or`: đúng khi **ít nhất một** điều kiện đúng. `False or True` là `True`.
- `not`: đảo giá trị. `not True` là `False`, `not False` là `True`.

Thứ tự ưu tiên: phép toán số học trước, rồi so sánh, rồi `not`, rồi `and`,
cuối cùng là `or`. Ví dụ `age = 16`, `has_ticket = True`:
`age >= 15 and has_ticket` cho `True`. Thử đổi `has_ticket = False` để thấy
kết quả `False`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `arithmetic_demo.py`

```python
a = 7
b = 2
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)
print("Có ngoặc:", (a + b) * 3)
print("Không ngoặc:", a + b * 3)
```

Kết quả:

```text
a + b = 9
a - b = 5
a * b = 14
a / b = 3.5
a // b = 3
a % b = 1
a ** b = 49
Có ngoặc: 27
Không ngoặc: 13
```

Vì sao viết thế này?

- Cùng hai số `a = 7`, `b = 2` nhưng mỗi toán tử trả một kết quả khác nhau,
  nên so sánh trực tiếp `/` (3.5) với `//` (3) và `%` (1).
- Ở hai dòng cuối, không ngoặc thì `b * 3` làm trước rồi mới cộng `a`:
  `7 + 6 = 13`. Có ngoặc thì `a + b = 9` làm trước, rồi `* 3 = 27`.
- Mỗi lệnh `print()` in cả biểu thức dạng chữ lẫn kết quả để đối chiếu.

## Cùng làm (We Do): `we_do_total.py`

Yêu cầu: một món hàng giá `price = 120`, mua `quantity = 3`. Hãy tính
`total = price * quantity`, rồi in tổng tiền; chia đều 5 người (in cả kết quả
chia thực và phần nguyên); in số tiền còn dư khi chia cho 5. Kết quả mong
muốn:

```text
Tổng tiền: 360
Chia đều 5 người: 72.0
Chia đều 5 người, phần nguyên: 72
Còn dư: 0
```

Gợi ý: dùng `*` cho tổng, `/` cho chia thực, `//` cho phần nguyên, `%` cho
phần dư. Chú ý `360 / 5` hiện `.0` vì `/` luôn trả `float`. Tự viết trước khi
so đáp án.

Đáp án (`we_do_total.py`):

```python
price = 120
quantity = 3
total = price * quantity
print("Tổng tiền:", total)
print("Chia đều 5 người:", total / 5)
print("Chia đều 5 người, phần nguyên:", total // 5)
print("Còn dư:", total % 5)
```

Kết quả:

```text
Tổng tiền: 360
Chia đều 5 người: 72.0
Chia đều 5 người, phần nguyên: 72
Còn dư: 0
```

Thử đổi `total = 362` để thấy `//` và `%` khác nhau: `362 // 5 = 72`,
`362 % 5 = 2`.

## Tự làm (You Do)

1. **`you_do_1_c_to_f.py`** — đổi `celsius = 30` sang Fahrenheit bằng công
   thức `F = C * 9 / 5 + 32`, in đúng dòng `30 độ C bằng 86.0 độ F`.

2. **`you_do_2_comparisons.py`** — với `a = 10`, `b = 3`, in kết quả của
   `a > b`, `a < b`, `a == b`, `a != b`, `a >= 10` mỗi cái một dòng, theo
   thứ tự `True`, `False`, `False`, `True`, `True`.

3. **`you_do_3_logic.py`** — với `age = 16`, `has_ticket = True`, in kết quả
   của `age >= 15 and has_ticket`, `age >= 18 or has_ticket`, và
   `not has_ticket` mỗi cái một dòng, theo thứ tự `True`, `True`, `False`.

4. **`you_do_4_days.py`** — đổi `total_hours = 50` sang số ngày và số giờ lẻ
   bằng `//` và `%` (1 ngày = 24 giờ), in đúng dòng `50 giờ = 2 ngày 2 giờ`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng lỗi.

## 1. Chia cho 0

Sai (`broken_div_zero.py`):

```python
print(10 / 0)
```

Lỗi thật:

```text
ZeroDivisionError: division by zero
```

Vì sao: không có số nào nhân với 0 ra 10, nên phép chia cho 0 không xác định.
Cách sửa: kiểm tra mẫu số trước khi chia, ví dụ chỉ chia khi mẫu khác 0 (bài
`if` sẽ dạy cách kiểm tra).

## 2. Trừ chuỗi như trừ số

Sai (`broken_str_minus.py`):

```python
print("10" - 3)
```

Lỗi thật:

```text
TypeError: unsupported operand type(s) for -: 'str' and 'int'
```

Vì sao: `"10"` là chuỗi, `3` là số nguyên; phép trừ chỉ làm việc với số. Cách
sửa: đổi chuỗi sang số trước: `int("10") - 3` cho `7`.

## 3. So sánh chuỗi với số

Sai (`broken_compare_type.py`):

```python
print("10" > 5)
```

Lỗi thật:

```text
TypeError: '>' not supported between instances of 'str' and 'int'
```

Vì sao: Python không tự đổi `"10"` thành số để so. Cách sửa:
`int("10") > 5` cho `True`. Khi dữ liệu nhập từ bàn phím hoặc file, hãy kiểm
tra kiểu trước khi so sánh.

# Tóm tắt

- Toán tử số học: `+`, `-`, `*`, `/`, `//`, `%`, `**`. `/` luôn trả `float`;
  `//` lấy phần nguyên; `%` lấy phần dư; `**` là lũy thừa.
- Ưu tiên: `**` → `* / // %` → `+ -`; phép cùng mức làm trái sang phải; ngoặc
  đổi thứ tự.
- So sánh `==`, `!=`, `<`, `>`, `<=`, `>=` trả về `True`/`False`; `=` là gán,
  `==` mới là so sánh.
- `and` cần cả hai đúng, `or` cần ít nhất một đúng, `not` đảo giá trị; ưu tiên
  `not` → `and` → `or`.
- Chia 0 gây `ZeroDivisionError`; trộn chuỗi với số trong phép toán hoặc so
  sánh đa số gây `TypeError`.

Bài tiếp theo: `005-strings` — cắt, nối, so sánh và định dạng chuỗi chi tiết
hơn.
