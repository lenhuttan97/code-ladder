---
title: "Ngoại lệ: bắt lỗi, báo lỗi và tự định nghĩa lỗi"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/012-functions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/errors.html  # try, except, else, finally, raise, ngoại lệ tự định nghĩa
  - https://docs.python.org/3/library/exceptions.html  # danh sách ngoại lệ có sẵn
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Bắt đúng loại ngoại lệ bằng `try`/`except` để chương trình chạy tiếp.
- Giải thích khi nào `else` và `finally` chạy.
- Báo dữ liệu sai bằng `raise` với thông báo rõ ràng.
- Tự viết một ngoại lệ đơn giản và bắt nó.

# Giải thích

Từ bài 006 ta đã gặp `ValueError` khi `int("abc")`. Lúc đó chương trình dừng
hẳn. Chương trình thật nhận dữ liệu từ người dùng, từ file, từ mạng; sai một
dòng không nên làm hỏng cả trăm dòng còn lại.

**Ngoại lệ** (exception) là tín hiệu báo rằng một thao tác không làm được. Nó
thoát khỏi dòng đang chạy, thoát khỏi hàm, đi ngược lên từng nơi đã gọi cho đến
khi có chỗ bắt. Không ai bắt thì chương trình dừng và in ra lỗi.

## 1. `try` / `except`: bắt lỗi

```python
try:
    age = int("hai mươi")
except ValueError:
    print("Tuổi phải là số")
```

Python chạy khối `try`. Gặp lỗi, nó bỏ các dòng còn lại trong `try` và nhảy tới
`except` có **đúng loại** lỗi. Loại khác thì đi tiếp ra ngoài. Viết
`except ValueError as error:` để giữ lại lỗi; in `error` ra sẽ được thông báo.

Chỉ bắt loại lỗi bạn biết cách xử lý, và để trong `try` càng ít dòng càng tốt.

## 2. `else` và `finally`

- `else` chạy khi `try` **không** có lỗi.
- `finally` **luôn** chạy, dù có lỗi hay không, kể cả khi trong hàm đã
  `return`. Dùng cho việc dọn dẹp như đóng kết nối.

## 3. `raise`: tự báo lỗi

Python không biết quy tắc của bạn, ví dụ số lượng phải lớn hơn 0. Khi hàm nhận
giá trị không dùng được, hãy báo ngay:
`raise ValueError("số lượng phải lớn hơn 0")`. Dòng `raise` dừng hàm giống
`return`, nhưng chỗ gọi nhận một lỗi chứ không nhận kết quả.

Trả về `-1` hay `None` để báo sai thì chỗ gọi rất dễ quên kiểm tra. Ngoại lệ thì
không bỏ qua được một cách im lặng.

## 4. Ngoại lệ của riêng bạn

Hai dòng sau tạo một loại lỗi mới:

```python
class NotEnoughMoneyError(Exception):
    pass
```

`class` sẽ học ở bài 027; hiện tại chỉ cần nhớ mẫu này. `Exception` trong ngoặc
nói rằng đây là một loại ngoại lệ, còn `pass` nghĩa là không thêm gì. Tên nên
kết thúc bằng `Error`. Có tên riêng, chỗ gọi phân biệt được "không đủ tiền" với
mọi `ValueError` khác.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `parse_quantities.py`

Danh sách số lượng nhập tay có dòng sai. Cần tính tổng các dòng đúng và báo rõ
dòng nào bị bỏ.

```python
def parse_quantity(text):
    quantity = int(text)
    if quantity <= 0:
        raise ValueError(f"số lượng phải lớn hơn 0, nhận được {quantity}")
    return quantity


total = 0
for text in ["3", "ba", "-2", "5"]:
    try:
        quantity = parse_quantity(text)
    except ValueError as error:
        print(f"Bỏ '{text}': {error}")
    else:
        total = total + quantity
print("Tổng:", total)
```

Kết quả:

```text
Bỏ 'ba': invalid literal for int() with base 10: 'ba'
Bỏ '-2': số lượng phải lớn hơn 0, nhận được -2
Tổng: 8
```

Vì sao viết thế này?

- `parse_quantity` không tự in lỗi. Nó chỉ báo; chỗ gọi mới biết nên bỏ dòng,
  hỏi lại hay dừng.
- `int(text)` tự báo `ValueError` với `"ba"`. Ta dùng cùng loại cho số âm nên
  một `except` bắt được cả hai.
- `try` nằm **trong** vòng lặp. Đặt ngoài thì lỗi đầu tiên kết thúc luôn vòng
  lặp và số `5` không được tính.
- Phép cộng để ở `else`: trong `try` chỉ còn đúng dòng có thể gây lỗi.

## Cùng làm (We Do): `we_do_withdraw.py`

Yêu cầu: viết `withdraw(balance, amount)` trả về số dư mới. Số tiền rút không
dương thì báo `ValueError`; vượt số dư thì báo `NotEnoughMoneyError`. Dù kết quả
thế nào cũng in `Kết thúc giao dịch`.

Điền các chỗ trống. Gợi ý: xem lại mục 2 để chọn từ khóa cho phần luôn chạy.

```python
class NotEnoughMoneyError(____):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("số tiền phải lớn hơn 0")
    if amount > balance:
        ____ NotEnoughMoneyError(f"thiếu {amount - balance} đồng")
    return balance - amount


for amount in [30000, 90000]:
    try:
        print("Còn lại:", withdraw(50000, amount))
    except ____ as error:
        print("Không rút được:", error)
    ____:
        print("Kết thúc giao dịch")
```

Đáp án (`we_do_withdraw.py`):

```python
class NotEnoughMoneyError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("số tiền phải lớn hơn 0")
    if amount > balance:
        raise NotEnoughMoneyError(f"thiếu {amount - balance} đồng")
    return balance - amount


for amount in [30000, 90000]:
    try:
        print("Còn lại:", withdraw(50000, amount))
    except NotEnoughMoneyError as error:
        print("Không rút được:", error)
    finally:
        print("Kết thúc giao dịch")
```

Kết quả:

```text
Còn lại: 20000
Kết thúc giao dịch
Không rút được: thiếu 40000 đồng
Kết thúc giao dịch
```

Gọi `withdraw(50000, -5)` ở đây thì chương trình vẫn dừng, vì `except` chỉ nhận
`NotEnoughMoneyError`. Muốn bắt cả hai, viết
`except (ValueError, NotEnoughMoneyError) as error:`.

## Tự làm (You Do)

1. **`you_do_1_divide.py`** — viết `safe_divide(a, b)` trả về `a / b`, hoặc
   `None` khi `b` bằng 0; dùng `except ZeroDivisionError`. In kết quả với
   `(6, 3)` và `(6, 0)`. Kết quả: `2.0`, `None`.
2. **`you_do_2_scores.py`** — từ `["8", "9,5", "7", ""]`, đổi từng chuỗi sang
   `float`, bỏ chuỗi sai. In list đổi được và số chuỗi bị bỏ. Kết quả:
   `[8.0, 7.0]`, `2`.
3. **`you_do_3_ask_age.py`** — hỏi `Tuổi: ` cho tới khi nhập được số nguyên.
   Nhập sai thì in `Hãy nhập một số`. Gõ `abc`, rồi `20`, kết quả cuối là
   `Bạn 20 tuổi`.
4. **`you_do_4_username.py`** — tạo `InvalidUsernameError`; viết
   `check_username(name)` báo lỗi này khi tên ngắn hơn 3 ký tự hoặc có dấu
   cách. Thử `"an"`, `"lan anh"`, `"lananh"`. Kết quả: `an: quá ngắn`,
   `lan anh: có dấu cách`, `lananh: hợp lệ`.

# Lỗi hay gặp

## 1. `except` trống che mất lỗi thật

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_bare_except.py`):

```python
def average(scores):
    try:
        return sum(scores) / len(score)
    except:
        return 0


print(average([8, 10]))
```

Kết quả:

```text
0
```

Vì sao: `score` gõ thiếu chữ `s` nên Python báo `NameError`. `except` không ghi
loại lỗi thì bắt tất cả, kể cả lỗi gõ sai này, và trả về `0`. Cách sửa: ghi
đúng loại dự đoán trước, `except ZeroDivisionError:`; khi đó `NameError` hiện ra
ngay.

## 2. Bắt sai loại lỗi

Sai (`broken_wrong_type.py`):

```python
try:
    print(int(None))
except ValueError:
    print("Không phải số")
```

Lỗi thật:

```text
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
```

Vì sao: `int("abc")` là sai **giá trị** nên báo `ValueError`; `int(None)` là sai
**kiểu** nên báo `TypeError`. `except ValueError` không nhận loại thứ hai. Cách
sửa: đọc tên lỗi ở dòng cuối thông báo rồi mới viết `except`. Ở đây nên tìm xem
vì sao có `None`, thay vì bắt thêm `TypeError`.

## 3. `raise` một chuỗi

Sai (`broken_raise_text.py`):

```python
def set_age(age):
    if age < 0:
        raise "tuổi không được âm"
    return age


set_age(-1)
```

Lỗi thật:

```text
TypeError: exceptions must derive from BaseException
```

Vì sao: `raise` cần một ngoại lệ, chuỗi chỉ là nội dung thông báo. Cách sửa:
`raise ValueError("tuổi không được âm")`.

# Tóm tắt

- Ngoại lệ đi ngược từ chỗ xảy ra lên các nơi gọi, tới khi có `except` đúng
  loại bắt nó.
- `else` chạy khi không lỗi, `finally` luôn chạy.
- Bắt loại cụ thể, để ít dòng trong `try`; không dùng `except:` trống.
- `raise ValueError("...")` báo dữ liệu sai ngay tại chỗ phát hiện.
- Ngoại lệ riêng: `class TenError(Exception): pass`.

Bài tiếp theo: `017-modules-and-stdlib` — chia code ra nhiều file và dùng thư
viện chuẩn.
