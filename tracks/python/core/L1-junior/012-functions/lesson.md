---
title: "Hàm: tham số, giá trị mặc định và return"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L0-beginner/010-lists
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/controlflow.html#defining-functions  # def, return, None
  - https://docs.python.org/3/tutorial/controlflow.html#default-argument-values  # giá trị mặc định, cảnh báo với list
  - https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments  # truyền theo tên
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết hàm bằng `def` có tham số và gọi hàm với các giá trị khác nhau.
- Giải thích `return` khác `print` ở đâu, và hàm không có `return` trả về gì.
- Đặt giá trị mặc định cho tham số và truyền đối số theo tên.
- Sửa lỗi thiếu đối số, quên `return`, gọi hàm trước khi định nghĩa, và lỗi
  dùng list làm giá trị mặc định.

# Giải thích

Bài 010 dùng nhiều hàm có sẵn như `len()` và `print()`. Khi chương trình phải
tính cùng một thứ ở ba chỗ, chép lại đoạn code ba lần nghĩa là mỗi lần đổi
công thức phải sửa đủ ba chỗ. **Hàm** (function) đặt tên cho một đoạn code để
viết một lần rồi gọi nhiều lần.

## 1. Định nghĩa rồi gọi

```python
def say_hello():
    print("Xin chào!")


say_hello()
say_hello()
```

`def` **định nghĩa** hàm: Python ghi nhớ tên và phần thân thụt lề, nhưng chưa
chạy phần thân. Thân hàm chỉ chạy khi có lời **gọi**, tức là tên hàm kèm cặp
ngoặc tròn. Đoạn trên in `Xin chào!` hai lần vì có hai lời gọi. Viết
`say_hello` không có ngoặc thì không gọi gì cả.

## 2. Tham số nhận dữ liệu từ ngoài

**Tham số** (parameter) là tên đặt trong ngoặc của dòng `def`. **Đối số**
(argument) là giá trị thật đưa vào lúc gọi. Với `def area(width, height):`,
lời gọi `area(3, 5)` gán `width = 3` và `height = 5` theo đúng thứ tự, rồi mới
chạy thân hàm.

## 3. `return` đưa kết quả ra ngoài

`return <giá trị>` kết thúc hàm ngay và trả giá trị về đúng chỗ gọi. Nhờ vậy
kết quả dùng tiếp được: gán vào biến, cộng với số khác, đưa vào `if`.

`print` thì khác: nó hiện chữ lên màn hình cho người đọc, còn chương trình
không nhận lại được gì. Hàm chạy hết thân mà không gặp `return` sẽ trả về
`None`, giá trị đặc biệt có nghĩa "không có gì".

## 4. Giá trị mặc định và truyền theo tên

Tham số có thể có **giá trị mặc định**: `def ticket_price(age, base=80000):`.
Người gọi bỏ qua `base` thì hàm dùng `80000`. Tham số có mặc định phải đứng
sau các tham số không có.

Khi gọi, có thể ghi rõ tên: `ticket_price(65, base=120000)`. Cách này gọi là
**đối số theo tên** (keyword argument). Người đọc biết ngay `120000` là gì mà
không phải mở lại định nghĩa hàm.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `ticket_price.py`

Tính tiền vé xem phim: dưới 6 tuổi miễn phí, từ 60 tuổi trả nửa giá, còn lại
trả đủ. Giá gốc thường là 80000, riêng suất 3D là 120000.

```python
def ticket_price(age, base=80000):
    if age < 6:
        return 0
    if age >= 60:
        return base // 2
    return base


print("Bé 4 tuổi:", ticket_price(4))
print("Người 30 tuổi:", ticket_price(30))
print("Người 65 tuổi:", ticket_price(65))
print("Suất 3D, 65 tuổi:", ticket_price(65, base=120000))

total = ticket_price(4) + ticket_price(30) + ticket_price(65)
print(f"Cả nhà trả: {total} đồng")
```

Kết quả:

```text
Bé 4 tuổi: 0
Người 30 tuổi: 80000
Người 65 tuổi: 40000
Suất 3D, 65 tuổi: 60000
Cả nhà trả: 120000 đồng
```

Vì sao viết thế này?

- `age` không có mặc định vì mỗi khách một tuổi, người gọi buộc phải nói rõ.
  `base` có mặc định vì phần lớn suất chiếu cùng một giá.
- Không cần `elif`: `return 0` đã thoát hàm, nên dòng dưới chỉ chạy khi khách
  từ 6 tuổi trở lên.
- Dùng `//` để tiền vẫn là số nguyên; `/` sẽ cho `40000.0`.
- Hàm trả về số chứ không tự in. Vì thế dòng `total` cộng được ba kết quả;
  nếu hàm chỉ `print`, phép cộng này sẽ hỏng (xem lỗi số 2).

## Cùng làm (We Do): `we_do_shipping.py`

Yêu cầu: viết `shipping_fee(weight, express)` tính phí giao hàng. Phí cơ bản
15000 cho 2 kg đầu, mỗi kg vượt thêm 5000. Giao nhanh thì nhân đôi tổng phí.
Mặc định là không giao nhanh.

Điền các chỗ trống. Gợi ý: nghĩ xem người gọi `shipping_fee(1)` không nói gì
về giao nhanh thì `express` phải là gì, và chỗ gọi cần nhận lại thứ gì.

```python
def shipping_fee(weight, ____):
    fee = 15000
    if weight > 2:
        fee = fee + ____
    if express:
        fee = fee * 2
    ____


print("1 kg:", shipping_fee(1))
print("4 kg:", shipping_fee(4))
print("4 kg, giao nhanh:", shipping_fee(4, ____))
```

Đáp án (`we_do_shipping.py`):

```python
def shipping_fee(weight, express=False):
    fee = 15000
    if weight > 2:
        fee = fee + (weight - 2) * 5000
    if express:
        fee = fee * 2
    return fee


print("1 kg:", shipping_fee(1))
print("4 kg:", shipping_fee(4))
print("4 kg, giao nhanh:", shipping_fee(4, express=True))
```

Kết quả:

```text
1 kg: 15000
4 kg: 25000
4 kg, giao nhanh: 50000
```

Đơn 4 kg vượt 2 kg nên cộng `2 * 5000`. `shipping_fee(4, True)` cũng chạy
đúng, nhưng người đọc phải đoán `True` nghĩa là gì; `express=True` thì không.

## Tự làm (You Do)

1. **`you_do_1_even.py`** — viết `is_even(n)` trả về `True` khi `n` chẵn. In
   `is_even(4)` và `is_even(7)`. Kết quả: `True`, `False`.
2. **`you_do_2_average.py`** — viết `average(scores)` trả về trung bình của
   list. List rỗng thì trả về `0`. In kết quả với `[7, 8, 9]` và `[]`. Kết
   quả: `8.0`, `0`.
3. **`you_do_3_greet.py`** — viết `greet(name, greeting="Chào")` **trả về**
   câu chào. In `greet("Lan")` và `greet("Minh", greeting="Tạm biệt")`. Kết
   quả: `Chào Lan!`, `Tạm biệt Minh!`.
4. **`you_do_4_passed.py`** — viết `count_passed(scores, pass_mark=5)` đếm số
   điểm đạt. Với `[4, 5, 7, 9]`, in kết quả khi dùng mức mặc định và khi
   `pass_mark=8`. Kết quả: `3`, `1`.

# Lỗi hay gặp

## 1. Gọi thiếu đối số

Sai (`broken_missing_argument.py`):

```python
def ticket_price(age, base=80000):
    if age < 6:
        return 0
    return base


print(ticket_price())
```

Lỗi thật:

```text
TypeError: ticket_price() missing 1 required positional argument: 'age'
```

Vì sao: `age` không có giá trị mặc định nên lần gọi nào cũng phải đưa vào.
Thông báo ghi sẵn tên tham số còn thiếu. Cách sửa: `ticket_price(30)`.

## 2. Dùng `print` thay cho `return`

Sai (`broken_no_return.py`):

```python
def add_tax(price):
    print(price + price // 10)


total = add_tax(50000) + 1000
```

Lỗi thật:

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

Vì sao: màn hình vẫn hiện `55000` nên dễ tưởng hàm chạy đúng. Nhưng hàm không
có `return`, chỗ gọi nhận `None`, và `None + 1000` không tính được. Cách sửa:
đổi `print(...)` trong hàm thành `return price + price // 10`.

## 3. Gọi hàm trước khi định nghĩa

Sai (`broken_call_before_def.py`):

```python
print(double(4))


def double(n):
    return n * 2
```

Lỗi thật:

```text
NameError: name 'double' is not defined
```

Vì sao: Python chạy file từ trên xuống. Tới dòng đầu, dòng `def` chưa chạy nên
tên `double` chưa tồn tại. Cách sửa: đặt các hàm ở đầu file, lời gọi ở dưới.

## 4. Lấy list làm giá trị mặc định

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_default_list.py`):

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart


print(add_item("sữa"))
print(add_item("bánh"))
```

Kết quả:

```text
['sữa']
['sữa', 'bánh']
```

Vì sao: giá trị mặc định chỉ được tạo **một lần**, lúc chạy dòng `def`. Hai lần
gọi dùng chung một list, nên giỏ thứ hai có luôn hàng của giỏ thứ nhất. Cách
sửa: để mặc định là `None` rồi tạo list mới bên trong hàm
(`fixed_default_list.py`):

```python
def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print(add_item("sữa"))
print(add_item("bánh"))
```

Kết quả:

```text
['sữa']
['bánh']
```

`cart is None` kiểm tra `cart` có đúng là `None` hay không. Mặc định là số,
chuỗi hay `True`/`False` thì không gặp lỗi này, vì chúng không sửa tại chỗ được.

# Tóm tắt

- `def` chỉ ghi nhớ hàm; thân hàm chạy khi có lời gọi `tên(...)`.
- Tham số nằm ở dòng `def`, đối số là giá trị đưa vào lúc gọi.
- `return` trả giá trị về chỗ gọi và thoát hàm; `print` chỉ hiện chữ. Không
  có `return` thì nhận `None`.
- Tham số có mặc định đứng sau tham số không có; truyền theo tên giúp lời gọi
  dễ đọc.
- Không dùng list làm giá trị mặc định; dùng `None` rồi tạo list trong hàm.

Bài tiếp theo: `013-tuples-dicts-sets` — ba cách lưu dữ liệu ngoài list.
