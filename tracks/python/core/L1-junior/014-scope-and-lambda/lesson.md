---
title: "Phạm vi biến, closure và lambda"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/012-functions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces  # phạm vi local, enclosing, global, built-in
  - https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions  # lambda
  - https://docs.python.org/3/faq/programming.html#why-am-i-getting-an-unboundlocalerror-when-the-variable-has-a-value  # UnboundLocalError
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Chỉ ra một biến là cục bộ hay toàn cục và chỗ nào đọc được nó.
- Giải thích vì sao gán biến trong hàm không đổi biến cùng tên bên ngoài.
- Đưa một hàm vào hàm khác làm đối số, và viết hàm ngắn bằng `lambda`.
- Viết một closure đơn giản: hàm trả về hàm và còn nhớ giá trị đã nhận.

# Giải thích

Bài 012 dạy viết hàm có tham số và `return`. Khi chương trình có nhiều hàm, sẽ
có lúc hai hàm cùng dùng tên `total`. Python phải có quy tắc để chúng không ghi
đè lên nhau. Quy tắc đó là **phạm vi** (scope): vùng code mà một tên có hiệu
lực.

## 1. Biến cục bộ và biến toàn cục

Biến được gán bên trong hàm là **biến cục bộ** (local). Nó sinh ra khi hàm chạy
và mất đi khi hàm kết thúc; bên ngoài không thấy. Tham số cũng là biến cục bộ.
Biến gán ở ngoài mọi hàm là **biến toàn cục** (global).

Khi gặp một tên, Python tìm lần lượt: trong hàm hiện tại, trong hàm bao ngoài
(nếu có), ở mức file, rồi trong các tên có sẵn như `print`. Tìm thấy ở đâu
trước thì dùng ở đó.

## 2. Đọc được, nhưng gán thì tạo biến mới

```python
rate = 10


def show():
    print(rate)


def change():
    rate = 99


show()
change()
show()
```

Cả hai lần đều in `10`. `show` không có `rate` riêng nên đọc biến ở ngoài. Còn
dòng `rate = 99` tạo một biến cục bộ mới, chỉ sống trong `change`.

Python có từ khóa `global` để gán thẳng ra biến ngoài, nhưng khi đó bất kỳ hàm
nào cũng có thể đổi biến và rất khó lần ra hàm nào đã đổi. Cách nên dùng: nhận
giá trị qua tham số, trả giá trị mới bằng `return`.

## 3. Hàm cũng là một giá trị; `lambda` viết hàm ngắn

Tên hàm không kèm ngoặc chính là bản thân hàm. Ta gán được nó cho biến và đưa
được vào hàm khác. `change(price)` là gọi; `change` là đưa hàm đi.

Khi hàm cần đưa chỉ là một biểu thức ngắn, dùng **lambda**:
`lambda price: price + 2000` là một hàm nhận `price` và trả về
`price + 2000`. Trước dấu `:` là tham số, sau dấu `:` là đúng một biểu thức,
kết quả tự được trả về nên không viết `return`. Cần nhiều dòng hoặc cần đặt
tên thì dùng `def`.

## 4. Closure: hàm nhớ giá trị nơi nó sinh ra

Hàm có thể định nghĩa bên trong hàm khác rồi được trả về. Hàm bên trong vẫn đọc
được biến của hàm bao ngoài, kể cả khi hàm ngoài đã chạy xong. Hàm kèm theo
những biến nó còn nhớ gọi là **closure**. Nó giúp tạo ra nhiều hàm giống nhau,
chỉ khác một con số.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `price_changes.py`

Cửa hàng có một danh sách giá và nhiều cách đổi giá: giảm cho sinh viên, giảm
cho thành viên, cộng phí gói quà.

```python
def apply_to_all(prices, change):
    result = []
    for price in prices:
        result.append(change(price))
    return result


def make_discount(percent):
    def discount(price):
        return price * (100 - percent) // 100

    return discount


prices = [50000, 120000, 80000]
student = make_discount(20)

print("Sinh viên:", apply_to_all(prices, student))
print("Thành viên:", apply_to_all(prices, make_discount(5)))
print("Gói quà:", apply_to_all(prices, lambda price: price + 2000))
print("Giá gốc:", prices)
```

Kết quả:

```text
Sinh viên: [40000, 96000, 64000]
Thành viên: [47500, 114000, 76000]
Gói quà: [52000, 122000, 82000]
Giá gốc: [50000, 120000, 80000]
```

Vì sao viết thế này?

- Vòng lặp chỉ viết một lần trong `apply_to_all`. Cách đổi giá là phần thay
  đổi nên được nhận qua tham số `change`.
- `return discount` không có ngoặc: ta trả về hàm, chưa gọi nó. `student` giờ
  là một hàm, gọi `student(50000)` cho `40000`.
- `student` vẫn nhớ `percent` bằng 20 dù `make_discount(20)` đã chạy xong. Hàm
  tạo từ `make_discount(5)` nhớ số 5 riêng của nó.
- Phí gói quà chỉ dùng một lần và gọn trong một biểu thức nên viết bằng
  `lambda`.
- `result` là biến cục bộ nên `prices` không bị đổi.

## Cùng làm (We Do): `we_do_filter.py`

Yêu cầu: viết `keep_if(numbers, test)` giữ lại các số mà hàm `test` trả về
`True`. Viết `make_at_least(minimum)` tạo ra hàm kiểm tra "từ `minimum` trở
lên". Rồi lọc điểm từ 5 trở lên và lọc số chẵn.

Điền các chỗ trống. Gợi ý: chỗ nào cần **gọi** hàm thì có ngoặc, chỗ nào **đưa
hàm đi** thì không.

```python
def keep_if(numbers, test):
    kept = []
    for number in numbers:
        if ____:
            kept.append(number)
    return kept


def make_at_least(minimum):
    def check(number):
        return ____

    ____


scores = [4, 9, 6, 3, 8]
print("Đạt:", keep_if(scores, make_at_least(5)))
print("Số chẵn:", keep_if(scores, lambda ____))
```

Đáp án (`we_do_filter.py`):

```python
def keep_if(numbers, test):
    kept = []
    for number in numbers:
        if test(number):
            kept.append(number)
    return kept


def make_at_least(minimum):
    def check(number):
        return number >= minimum

    return check


scores = [4, 9, 6, 3, 8]
print("Đạt:", keep_if(scores, make_at_least(5)))
print("Số chẵn:", keep_if(scores, lambda number: number % 2 == 0))
```

Kết quả:

```text
Đạt: [9, 6, 8]
Số chẵn: [4, 6, 8]
```

`make_at_least(5)` có ngoặc vì ta gọi nó để **lấy về** hàm `check`; chính
`check` mới được đưa vào `keep_if`.

## Tự làm (You Do)

1. **`you_do_1_no_global.py`** — viết `add_point(score)` trả về điểm tăng thêm
   1, không dùng `global`. Bắt đầu với `score = 0`, gọi hai lần sao cho in ra
   `2`.
2. **`you_do_2_twice.py`** — viết `apply_twice(change, value)` áp dụng hàm
   `change` hai lần liên tiếp. In kết quả với `lambda n: n * 3` và `2`. Kết
   quả: `18`.
3. **`you_do_3_greeter.py`** — viết `make_greeter(greeting)` trả về hàm nhận
   tên và trả về câu chào. Tạo `hello` và `bye`, in kết quả. Kết quả:
   `Xin chào, Lan!`, `Tạm biệt, Lan!`.
4. **`you_do_4_converter.py`** — viết `make_converter(factor, unit)` trả về hàm
   đổi một số thành chuỗi. Tạo `km_to_m` với `1000`, `"m"` và `hour_to_min` với
   `60`, `"phút"`. In `km_to_m(3)` và `hour_to_min(2)`. Kết quả: `3000 m`,
   `120 phút`.

# Lỗi hay gặp

## 1. Dùng biến cục bộ ở ngoài hàm

Sai (`broken_local_outside.py`):

```python
def compute_total():
    total = 100


compute_total()
print(total)
```

Lỗi thật:

```text
NameError: name 'total' is not defined
```

Vì sao: `total` chỉ tồn tại trong lúc `compute_total` chạy. Cách sửa: thêm
`return total` vào hàm rồi nhận kết quả, `total = compute_total()`.

## 2. Vừa đọc vừa gán biến toàn cục

Sai (`broken_unbound.py`):

```python
score = 0


def add_point():
    score = score + 1


add_point()
```

Lỗi thật:

```text
UnboundLocalError: cannot access local variable 'score' where it is not associated with a value
```

Vì sao: trong hàm có phép gán `score = ...` nên Python coi `score` là biến cục
bộ ở **mọi dòng** của hàm. Vế phải `score + 1` vì vậy đọc biến cục bộ khi nó
chưa có giá trị. Cách sửa: nhận `score` qua tham số, `return score + 1`, và gọi
`score = add_point(score)`.

## 3. Gọi hàm trong khi cần đưa hàm đi

Sai (`broken_called_too_early.py`):

```python
def add_fee(price):
    return price + 2000


def apply_to_all(prices, change):
    result = []
    for price in prices:
        result.append(change(price))
    return result


print(apply_to_all([50000, 80000], add_fee(50000)))
```

Lỗi thật:

```text
TypeError: 'int' object is not callable
```

Vì sao: `add_fee(50000)` chạy trước và cho `52000`. `change` trở thành số
`52000`, mà số thì không gọi được. Cách sửa: bỏ ngoặc,
`apply_to_all([50000, 80000], add_fee)`.

## 4. Đặt tên biến trùng tên hàm có sẵn

Sai (`broken_shadow_builtin.py`):

```python
sum = 0
for number in [1, 2, 3]:
    sum = sum + number

print(sum([4, 5]))
```

Lỗi thật:

```text
TypeError: 'int' object is not callable
```

Vì sao: Python tìm tên ở mức file trước các tên có sẵn. Từ dòng đầu, `sum` là
số chứ không còn là hàm tính tổng. Cách sửa: đổi tên biến, ví dụ `total`. Các
tên hay bị trùng là `list`, `str`, `max`, `min`, `sum`, `input`.

# Tóm tắt

- Biến gán trong hàm là cục bộ; ngoài hàm không thấy.
- Trong hàm đọc được biến ngoài, nhưng gán thì tạo biến cục bộ mới. Hãy dùng
  tham số và `return` thay cho `global`.
- `f` là bản thân hàm, `f(x)` là kết quả gọi hàm.
- `lambda x: biểu_thức` là hàm ngắn một biểu thức, không có `return`.
- Closure là hàm còn nhớ biến của hàm bao ngoài, dùng để tạo nhiều hàm chỉ khác
  một giá trị.

Bài tiếp theo: `015-sorting-with-key` — đưa hàm vào `sorted` để sắp xếp theo
tiêu chí riêng.
