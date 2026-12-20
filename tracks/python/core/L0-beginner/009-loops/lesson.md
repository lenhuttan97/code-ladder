---
title: "Vòng lặp: while, for, break, continue"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/007-conditionals
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/controlflow.html#for-statements  # for, range, break, continue
  - https://docs.python.org/3/tutorial/controlflow.html#the-range-function  # range(start, stop, step), stop không được tính
  - https://docs.python.org/3/reference/compound_stmts.html#while  # câu lệnh while
  - https://docs.python.org/3/library/stdtypes.html#range  # range, step bằng 0 báo ValueError
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 8 Control flow, while/for/range/break/continue (pp. 90–94)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 2 Flow Control, while/break/continue/for/range (pp. 41–55)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết vòng lặp `while` có điều kiện dừng và giải thích vì sao cần thay đổi
  biến trong vòng lặp.
- Dùng `for` với `range(stop)`, `range(start, stop)` và bước nhảy
  `range(start, stop, step)`.
- Dùng `break` để thoát vòng lặp và `continue` để bỏ qua một lần lặp.
- Đọc và sửa lỗi `TypeError` khi lặp qua số, lỗi `SyntaxError` thiếu `:`, và
  `ValueError` khi bước nhảy bằng 0.

# Giải thích

Bài 007 dạy `if` chọn chạy hay không một khối lệnh. Nhưng nếu muốn in 3 dòng
hoặc cộng 5 số, viết lặp lại code nhiều lần rất dài và dễ sai. **Vòng lặp**
(loop) cho phép chạy lại cùng một khối lệnh nhiều lần. Mỗi lần chạy khối lệnh
gọi là một **lần lặp** (iteration).

## 1. `while`: lặp khi điều kiện còn đúng

`while <điều kiện>:` kiểm tra điều kiện trước mỗi lần lặp. Điều kiện đúng thì
chạy khối lệnh thụt vào, rồi quay lại kiểm tra điều kiện; khi điều kiện sai
thì dừng. Điều kiện dùng cùng quy tắc như `if` (bài 007).

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
```

Kết quả: in `3`, `2`, `1`. Bắt buộc phải có dòng làm `count` giảm dần, nếu
không `count` luôn bằng 3 và điều kiện luôn đúng, vòng lặp chạy mãi không
dừng. Khi bị kẹt, nhấn Ctrl-C trong terminal để dừng chương trình. Dòng sau
vòng lặp (không thụt lề) chỉ chạy khi vòng lặp kết thúc.

## 2. `for` và `range()`: lặp qua một dãy số

`for <biến> in range(...):` lần lượt gán từng số của `range` cho biến rồi chạy
khối lệnh. `range` nhận tối đa ba đối số:

- `range(5)` cho `0, 1, 2, 3, 4` — không có 5.
- `range(1, 6)` cho `1, 2, 3, 4, 5` — bắt đầu ở 1, dừng **trước** 6.
- `range(10, 0, -3)` cho `10, 7, 4, 1` — tham số thứ ba là bước nhảy (ở đây
  là -3); bước nhảy 0 báo lỗi.

Thông dụng nhất là mẫu **cộng dồn**: tạo `total = 0` trước vòng lặp, rồi mỗi
lần lặp gán `total = total + số_hạng`. Sau vòng lặp, `total` là tổng các số
đã cộng.

## 3. `break` và `continue`

- `break` thoát khỏi vòng lặp ngay lập tức, bỏ luôn các lần lặp còn lại.
- `continue` bỏ phần còn lại của **lần lặp hiện tại**, nhảy sang lần lặp kế
  tiếp (với `while` là quay lại kiểm tra điều kiện).

Cả hai chỉ dùng được bên trong vòng lặp. Mẫu `while True:` kết hợp `break` hữu
ích khi chưa biết trước số lần lặp — ví dụ lặp đến khi người dùng nhập đúng,
rồi `break` để dừng.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `loops_demo.py`

```python
count = 3
while count > 0:
    print("Đếm ngược:", count)
    count = count - 1
print("Hết!")

total = 0
for number in range(1, 6):
    total = total + number
print("Tổng 1..5:", total)

for number in range(10, 0, -3):
    print("Bước nhảy:", number)
```

Kết quả:

```text
Đếm ngược: 3
Đếm ngược: 2
Đếm ngược: 1
Hết!
Tổng 1..5: 15
Bước nhảy: 10
Bước nhảy: 7
Bước nhảy: 4
Bước nhảy: 1
```

Vì sao viết thế này?

- Trong `while`, dòng `count = count - 1` làm điều kiện `count > 0` cuối cùng
  thành sai, nên vòng lặp dừng sau 3 lần.
- `print("Hết!")` không thụt lề nên nằm ngoài `while`, chỉ chạy một lần sau
  khi đếm xong.
- `for number in range(1, 6)` lặp với `number` lần lượt là `1, 2, 3, 4, 5`;
  `total` cộng dồn thành `15`.
- `range(10, 0, -3)` bắt đầu ở 10, mỗi lần giảm 3, còn lớn hơn 0: `10, 7, 4,
  1`.

## Cùng làm (We Do): `we_do_skip_break.py`

Yêu cầu: lặp `number` trong `range(1, 11)`. Nếu `number == 4` thì bỏ qua bằng
`continue`. Nếu `number > 7` thì dừng bằng `break`. Với các số còn lại, in
`Cộng: <số>` rồi cộng vào `total`. Cuối cùng in `Tổng: <total>`. Kết quả cần
đạt: `Cộng: 1`, `Cộng: 2`, `Cộng: 3`, `Cộng: 5`, `Cộng: 6`, `Cộng: 7`, rồi
`Tổng: 24`. Gợi ý: đặt `total = 0` trước vòng lặp; đọc kỹ `continue` bỏ 4 còn
`break` chặn từ 8 trở đi. Tự viết trước khi xem đáp án.

Đáp án (`we_do_skip_break.py`):

```python
total = 0
for number in range(1, 11):
    if number == 4:
        continue
    if number > 7:
        break
    print("Cộng:", number)
    total = total + number
print("Tổng:", total)
```

Kết quả:

```text
Cộng: 1
Cộng: 2
Cộng: 3
Cộng: 5
Cộng: 6
Cộng: 7
Tổng: 24
```

Điểm cần nhớ: `continue` không thoát vòng lặp, chỉ bỏ lần lặp đó nên 4 không
được cộng. `break` kết thúc hẳn vòng lặp nên 8, 9, 10 không được xét.

## Tự làm (You Do)

1. **`you_do_1_sum_range.py`** — cộng các số từ 1 đến 10 bằng `for` và
   `range`, in `Tổng: 55`.

2. **`you_do_2_countdown.py`** — hỏi số bắt đầu (số nguyên), dùng `while` in
   đếm ngược từ số đó về 1, mỗi số một dòng, rồi in `Hết!`. Với số `3`, kết
   quả: `3`, `2`, `1`, `Hết!` (mỗi dòng một mục).

3. **`you_do_3_multiplication.py`** — dùng `for` với `range(1, 6)` in bảng
   nhân 3: `3 x 1 = 3` đến `3 x 5 = 15`, mỗi phép một dòng.

4. **`you_do_4_skip_break.py`** — lặp `range(1, 11)`: nếu chia hết cho 3 thì
   `continue`, nếu lớn hơn 8 thì `break`, còn lại thì in ra. Kết quả mong đợi:
   `1`, `2`, `4`, `5`, `7`, `8` (mỗi số một dòng).

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Lặp trực tiếp qua một số

Sai (`broken_for_int.py`):

```python
for number in 5:
    print(number)
```

Lỗi thật:

```text
TypeError: 'int' object is not iterable
```

Vì sao: `for` cần một dãy để lấy từng phần tử; số nguyên `5` không phải dãy.
Cách sửa: dùng `range(5)` (hoặc `range(1, 6)` nếu muốn 1 đến 5).

## 2. Quên dấu `:` sau `while`

Sai (`broken_while_colon.py`):

```python
count = 3
while count > 0
    print(count)
    count = count - 1
```

Lỗi thật:

```text
SyntaxError: expected ':'
```

Vì sao: giống `if` và `for`, dòng `while` phải kết thúc bằng dấu `:`. Cách
sửa: `while count > 0:`.

## 3. Bước nhảy của `range` bằng 0

Sai (`broken_range_zero.py`):

```python
for number in range(1, 5, 0):
    print(number)
```

Lỗi thật:

```text
ValueError: range() arg 3 must not be zero
```

Vì sao: bước nhảy 0 nghĩa là không bao giờ tiến tới điểm dừng, nên `range`
không tạo được dãy. Cách sửa: dùng bước nhảy khác 0, ví dụ `range(1, 5, 2)`
cho `1, 3`; muốn đếm ngược thì dùng bước âm như `range(5, 0, -1)`.

# Tóm tắt

- `while` kiểm tra điều kiện trước mỗi lần lặp; phải có dòng làm điều kiện
  thay đổi để tránh lặp mãi. Ctrl-C dừng chương trình đang kẹt.
- `for x in range(...)`: `range(stop)` lấy từ 0 và không gồm `stop`;
  `range(start, stop)` bắt đầu ở `start`; tham số thứ ba là bước nhảy khác 0.
- Mẫu cộng dồn: `total = 0` trước vòng lặp, `total = total + x` trong vòng
  lặp.
- `break` thoát vòng lặp ngay; `continue` bỏ lần lặp hiện tại; `while True:`
  với `break` dùng khi chưa biết trước số lần lặp.
- Lỗi hay gặp: lặp qua số (`TypeError`), thiếu `:` (`SyntaxError`), bước nhảy
  0 (`ValueError`).

Bài tiếp theo: `010-lists` — lưu nhiều giá trị trong một list và duyệt list
bằng `for`.
