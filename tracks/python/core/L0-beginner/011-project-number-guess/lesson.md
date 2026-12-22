---
title: "Mini-project: trò chơi đoán số"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/006-input-and-cast
  - tracks/python/core/L0-beginner/007-conditionals
  - tracks/python/core/L0-beginner/008-match-case
  - tracks/python/core/L0-beginner/009-loops
  - tracks/python/core/L0-beginner/010-lists
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/random.html#random.seed  # seed tạo dãy ngẫu nhiên lặp lại được
  - https://docs.python.org/3/library/random.html#random.randint  # randint(a, b) trả số nguyên trong [a, b]
  - https://docs.python.org/3/library/functions.html#input  # input trả về str
  - https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements  # while True và break
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng module `random` với `random.seed()` và `random.randint()` để tạo số
  bí mật, và giải thích vì sao seed cố định giúp kiểm tra chương trình.
- Viết vòng lặp `while True` đọc dự đoán bằng `int(input(...))`, so sánh, in
  gợi ý và thoát bằng `break` khi đoán đúng.
- Lưu các lần đoán trong list, đếm bằng `len()`, in lại lịch sử; giới hạn số
  lượt, bỏ qua số đã đoán, và sửa lỗi `import`, ép kiểu, thứ tự `randint`.

# Giải thích

Bài 006 dạy `input()` và ép kiểu, bài 007 dạy `if/elif/else`, bài 009 dạy
`while`/`break`, bài 010 dạy list. Bài 011 là **mini-project** ghép tất cả
thành trò chơi đoán số: chương trình chọn số bí mật, người chơi đoán đến khi
đúng, chương trình báo lớn hơn hay nhỏ hơn.

## 1. Tạo số bí mật bằng `random`

**Module** là một file code có sẵn của Python; `import random` nạp module
chuẩn tạo số ngẫu nhiên (bài 017 học kỹ về module). `random.seed(a)` khởi tạo bộ sinh số với **seed**
(hạt giống) `a`: cùng seed thì dãy số sinh ra giống nhau. `random.randint(1,
100)` trả về số nguyên ngẫu nhiên từ 1 đến 100, **tính cả hai đầu** `1` và `100`.

Vì sao chọn `random.seed(2026)`? Đặt seed cố định làm kết quả lặp lại giống
nhau nên `run.sh` biết trước số bí mật để kiểm tra; khi chơi thật, bỏ dòng
`random.seed(...)` để mỗi ván ra số khác. Với seed 2026, số bí mật là 16.

## 2. Vòng lặp trò chơi

Dùng `while True:` để lặp không biết trước số lần. Mỗi lần lặp:

1. Đọc dự đoán và ép kiểu: `guess = int(input("Bạn đoán (1-100): "))`. Quên
   `int()` thì `guess` là chuỗi, so sánh với số sẽ báo `TypeError`.
2. So sánh: `guess < secret` báo `Số bí mật lớn hơn`; `guess > secret` báo
   `Số bí mật nhỏ hơn`; còn lại là đoán đúng.
3. Khi đúng, in thông báo rồi `break` để thoát vòng lặp. Không có `break`,
   chương trình hỏi mãi.

## 3. Ghi lại lịch sử đoán bằng list

Tạo `guesses = []` trước vòng lặp. Mỗi lần đoán, gọi `guesses.append(guess)`
để thêm vào cuối list. Số lần đoán là `len(guesses)`, các số đã đoán là
`guesses`; in lịch sử sau khi thoát vòng lặp. `if guess in guesses:` báo đã
đoán số này rồi và `continue` để bỏ qua lượt đó.

## 4. Thêm giới hạn lượt và thông báo thua

Thay `while True:` bằng `while len(guesses) < 5:` để chỉ cho tối đa 5 lượt;
đoán đúng thì `break` thoát sớm. Sau vòng lặp, kiểm tra `if secret not in
guesses:` để in thông báo hết lượt kèm số bí mật; nếu số bí mật đã có trong
`guesses` thì người chơi đã thắng, không in thông báo thua.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Kết
quả ghi như lúc gõ trực tiếp; khi chạy `run.sh`, dấu nhắc và thông báo nằm
cùng dòng nhưng nội dung giống nhau.

## Ví dụ mẫu (I Do): `guess_demo.py`

```python
import random

random.seed(2026)
secret = random.randint(1, 100)
while True:
    guess = int(input("Bạn đoán (1-100): "))
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print("Đúng rồi!")
        break
```

Chạy thật (gõ lần lượt `50`, `10`, `16`):

```text
Bạn đoán (1-100): 50
Số bí mật nhỏ hơn
Bạn đoán (1-100): 10
Số bí mật lớn hơn
Bạn đoán (1-100): 16
Đúng rồi!
```

Vì sao viết thế này?

- `import random` phải đặt trước khi gọi `random.seed` và `random.randint`.
- `random.seed(2026)` rồi `randint(1, 100)` cho số bí mật 16 ở mọi lần chạy;
  đổi số trong `seed` để ra số khác.
- `int(input(...))` vừa hiện lời nhắc vừa đổi chuỗi thành số nguyên; nhánh
  `else` in `Đúng rồi!` rồi `break` để không hỏi tiếp.

## Cùng làm (We Do): `number_guess.py`

Yêu cầu: thêm lịch sử đoán vào `guess_demo.py`. Khi đúng, in kèm số lần đoán;
sau vòng lặp, in các số đã đoán. Gõ `50`, `10`, `16` phải ra
`Đúng rồi! Bạn đoán đúng sau 3 lần.` và `Các lần đã đoán: [50, 10, 16]`.

Chép khung dưới đây vào một file mới và điền các chỗ trống. Gợi ý: list phải
có trước vòng lặp, và mỗi lần đoán (kể cả lần đúng) đều được thêm vào list.

```python
import random

random.seed(2026)
secret = random.randint(1, 100)
guesses = ____
while True:
    guess = int(input("Bạn đoán (1-100): "))
    ____
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print(f"Đúng rồi! Bạn đoán đúng sau {____} lần.")
        ____
print("Các lần đã đoán:", ____)
```

Đáp án (`number_guess.py`):

```python
import random

random.seed(2026)
secret = random.randint(1, 100)
guesses = []
while True:
    guess = int(input("Bạn đoán (1-100): "))
    guesses.append(guess)
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print(f"Đúng rồi! Bạn đoán đúng sau {len(guesses)} lần.")
        break
print("Các lần đã đoán:", guesses)
```

Kết quả: như trên, dòng cuối đổi thành `Đúng rồi! Bạn đoán đúng sau 3 lần.`,
rồi in thêm `Các lần đã đoán: [50, 10, 16]`.

Điểm cần nhớ: `append` chạy trước `if` để số vừa đoán (kể cả lần đúng) luôn
có trong lịch sử. `len(guesses)` là số lần đã đoán, không phải số bí mật.

## Tự làm (You Do)

1. **`you_do_1_fixed.py`** — số bí mật cố định `secret = 7` (không dùng
   `random`), lặp `while True` hỏi `Bạn đoán: `, in gợi ý lớn hơn/nhỏ hơn và
   `Đúng rồi!` rồi thoát. Với `5`, `9`, `7`: `Số bí mật lớn hơn`,
   `Số bí mật nhỏ hơn`, `Đúng rồi!`.

2. **`you_do_2_count.py`** — dùng `random.seed(7)`, `random.randint(1, 10)`
   (số bí mật 6), đếm bằng `attempts = 0` tăng mỗi lần đoán (không dùng list);
   khi đúng in `Đúng rồi! Bạn đoán <số lần> lần.`. Với `3`, `8`, `6`:
   `Đúng rồi! Bạn đoán 3 lần.`.

3. **`you_do_3_history.py`** — `random.seed(2026)`, `randint(1, 100)`; lưu
   lịch sử vào list, nếu số đã đoán có trong list thì in `Bạn đã đoán số này
   rồi` và `continue` (không thêm trùng, không tính lượt). Khi đúng in
   `Đúng rồi! Các số đã đoán: <list>`. Với `50`, `50`, `10`, `16`:
   `Bạn đã đoán số này rồi` và `Đúng rồi! Các số đã đoán: [50, 10, 16]`.

4. **`you_do_4_limit.py`** — `random.seed(42)`, `randint(1, 50)` (số bí mật
   41), tối đa 5 lượt bằng `while len(guesses) < 5:`. Khi đúng in
   `Đúng rồi! Bạn đoán đúng sau <số lần> lần.` và `break`; hết lượt mà chưa
   đúng (`if secret not in guesses:`) in `Hết lượt! Số bí mật là 41.`. Thử
   `25`, `41` → thắng sau 2 lần; `10`, `20`, `30`, `40`, `50` → thua.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Quên `import random`

Sai (`broken_no_import.py`):

```python
random.seed(2026)
secret = random.randint(1, 100)
print(secret)
```

Lỗi thật:

```text
NameError: name 'random' is not defined. Did you forget to import 'random'?
```

Vì sao: Python chưa biết `random` là gì nếu chưa nạp module. Cách sửa: thêm
`import random` ở đầu file, trước khi dùng `random.seed` và `random.randint`.

## 2. So sánh chuỗi từ `input()` với số bí mật

Sai (`broken_int_compare.py`):

```python
secret = 16
guess = input("Bạn đoán: ")
if guess < secret:
    print("Số bí mật lớn hơn")
```

Lỗi thật (khi nhập `20`):

```text
TypeError: '<' not supported between instances of 'str' and 'int'
```

Vì sao: `input()` trả về chuỗi `"20"`, không phải số; không so sánh được với
`secret` kiểu `int`. Cách sửa: `guess = int(input("Bạn đoán: "))`.

## 3. Truyền sai thứ tự hai đầu cho `randint`

Sai (`broken_randint_order.py`):

```python
import random

random.seed(2026)
secret = random.randint(100, 1)
print(secret)
```

Lỗi thật:

```text
ValueError: empty range in randint(100, 1)
```

Vì sao: `randint(a, b)` cần `a <= b`; viết `100, 1` là khoảng rỗng. Cách sửa:
viết `random.randint(1, 100)` (từ nhỏ đến lớn).

# Tóm tắt

- `import random` nạp module chuẩn; `random.seed(a)` làm dãy ngẫu nhiên lặp
  lại được, `random.randint(1, 100)` trả số nguyên từ 1 đến 100, gồm cả hai
  đầu. Seed cố định giúp `run.sh` kiểm tra được; chơi thật thì bỏ dòng seed.
- Trò chơi dùng `while True:`, `guess = int(input(...))`, `if/elif/else` in
  gợi ý `lớn hơn`/`nhỏ hơn`, và `break` khi đúng.
- List `guesses` lưu lịch sử bằng `append`; `len(guesses)` đếm số lần đoán;
  `in guesses` kiểm tra trùng hoặc kiểm tra đã thắng.
- Giới hạn lượt bằng `while len(guesses) < 5:`; sau vòng lặp `if secret not
  in guesses:` báo thua. Lỗi hay gặp: quên `import` (`NameError`), quên
  `int()` (`TypeError`), đảo đầu `randint` (`ValueError`).

Đây là bài cuối L0 của `python/core`. Tiếp theo là L1: `012-functions`.
