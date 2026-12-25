---
title: "Lớp và đối tượng"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/016-exceptions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes  # class, __init__, self, biến lớp và biến đối tượng
  - https://docs.python.org/3/reference/datamodel.html#object.__str__  # __str__
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết lớp có `__init__` và vài phương thức, rồi tạo nhiều đối tượng từ nó.
- Giải thích `self` là gì và vì sao mỗi đối tượng có dữ liệu riêng.
- Đặt quy tắc dữ liệu trong phương thức để đối tượng không rơi vào trạng thái sai.
- Nói được khi nào dict là đủ và khi nào nên viết lớp.

# Giải thích

Bài 018 lưu danh bạ trong một dict và đưa nó vào từng hàm. Với dữ liệu nhiều quy
tắc hơn, cách này lộ điểm yếu: ai cũng viết được `product["stock"] = -5`, và
không có gì ngăn lại. **Lớp** (class) gom dữ liệu và các hàm được phép thay đổi
nó vào một chỗ.

## 1. Lớp là khuôn, đối tượng là sản phẩm

**Lớp** mô tả một loại thứ: có những dữ liệu gì, làm được gì. **Đối tượng**
(object) là một thứ cụ thể tạo từ lớp. Giống như một mẫu đơn in sẵn và từng tờ
đơn đã điền: chung các ô, khác nội dung. `list` cũng là một lớp; `[1, 2]` là một
đối tượng của nó.

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


pen = Product("bút", 5000)
print(pen.name)
```

Tên lớp viết hoa chữ đầu mỗi từ: `Product`, `ShoppingCart`.

## 2. `__init__` và `self`

`Product("bút", 5000)` tạo một đối tượng trống rồi gọi `__init__` để điền dữ liệu
ban đầu. Tham số đầu tiên `self` chính là đối tượng đang được xử lý; Python tự đưa
vào, bạn không truyền khi gọi.

`self.name = name` cất giá trị vào đối tượng. `name` không có `self.` chỉ là biến
cục bộ, hết hàm là mất. Giá trị cất trong đối tượng gọi là **thuộc tính**
(attribute).

## 3. Phương thức

Hàm viết trong lớp gọi là **phương thức** (method). `pen.sell(2)` nghĩa là gọi
`sell` của lớp `Product` với `self` là `pen`. Bạn đã dùng phương thức từ lâu:
`scores.append(10)`.

Đặt quy tắc vào phương thức: `sell` kiểm tra số lượng trước khi trừ. Mọi nơi bán
hàng đều đi qua đó, nên quy tắc chỉ viết một lần.

## 4. `__str__`: đối tượng khi in ra

`print(pen)` mặc định hiện thứ như `<__main__.Product object at 0x7f...>`. Viết
phương thức `__str__` trả về một chuỗi thì `print` dùng chuỗi đó.

## Khi nào chưa cần lớp?

Dữ liệu chỉ đọc rồi in, không có quy tắc: dict hoặc tuple là đủ. Có dữ liệu **và**
các thao tác luôn đi cùng nó: viết lớp.

## Dễ nhầm

- Hai đối tượng cùng nội dung so bằng `==` vẫn ra `False` khi lớp chưa định nghĩa
  phép so: Python chỉ hỏi có phải cùng một đối tượng không. Muốn so nội dung thì so
  từng thuộc tính, ví dụ `a.size == b.size`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `product.py`

```python
class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("số lượng nhập phải lớn hơn 0")
        self.stock = self.stock + quantity

    def sell(self, quantity):
        if quantity > self.stock:
            raise ValueError(f"chỉ còn {self.stock} {self.name}")
        self.stock = self.stock - quantity
        return self.price * quantity

    def __str__(self):
        return f"{self.name}: còn {self.stock}"


pen = Product("bút", 5000, stock=10)
notebook = Product("vở", 12000)
notebook.restock(3)

print("Thu:", pen.sell(4))
try:
    notebook.sell(5)
except ValueError as error:
    print("Không bán được:", error)
print(pen)
print(notebook)
```

Kết quả:

```text
Thu: 20000
Không bán được: chỉ còn 3 vở
bút: còn 6
vở: còn 3
```

Vì sao viết thế này?

- `stock` có mặc định 0 vì món mới chưa nhập hàng. Quy tắc tham số mặc định giống
  hàm thường (bài 012).
- `pen.sell(4)` chỉ trừ hàng của `pen`. `notebook` có `stock` riêng vì mỗi đối
  tượng giữ thuộc tính của mình.
- `sell` kiểm tra trước, sửa sau. Bán không được thì kho vẫn là 3.
- `sell` trả về tiền thu chứ không in, để chỗ gọi cộng dồn được.

## Cùng làm (We Do): `we_do_playlist.py`

Yêu cầu: lớp `Playlist` có tên và danh sách bài. `add(title, seconds)` thêm bài,
`total_minutes()` trả về tổng số phút làm tròn xuống.

Điền các chỗ trống. Gợi ý: dữ liệu cần dùng ở phương thức khác thì phải cất vào
đâu?

```python
class Playlist:
    def __init__(____, name):
        self.name = name
        ____ = []

    def add(self, title, seconds):
        self.songs.append((title, seconds))

    def total_minutes(self):
        total = 0
        for title, seconds in ____:
            total = total + seconds
        return total // 60


focus = Playlist("Tập trung")
relax = Playlist("Thư giãn")
focus.add("Mưa", 200)
focus.add("Suối", 250)
print(focus.name, focus.total_minutes())
print(relax.name, ____)
```

Đáp án (`we_do_playlist.py`):

```python
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title, seconds):
        self.songs.append((title, seconds))

    def total_minutes(self):
        total = 0
        for title, seconds in self.songs:
            total = total + seconds
        return total // 60


focus = Playlist("Tập trung")
relax = Playlist("Thư giãn")
focus.add("Mưa", 200)
focus.add("Suối", 250)
print(focus.name, focus.total_minutes())
print(relax.name, relax.total_minutes())
```

Kết quả:

```text
Tập trung 7
Thư giãn 0
```

`self.songs = []` nằm trong `__init__` nên mỗi playlist có một list riêng. Lỗi số
3 bên dưới cho thấy điều gì xảy ra nếu đặt nó ở ngoài.

## Tự làm (You Do)

1. **`you_do_1_book.py`** — lớp `Book(title, pages)` có phương thức `is_long()`
   trả về `True` khi trên 300 trang. Thử với 120 và 450 trang. Kết quả: `False`,
   `True`.
2. **`you_do_2_counter.py`** — lớp `Counter` bắt đầu từ 0, có `increase()` và
   `reset()`. Tạo hai bộ đếm, tăng bộ thứ nhất hai lần, bộ thứ hai một lần, đặt
   lại bộ thứ nhất. Kết quả: `0`, `1`.
3. **`you_do_3_temperature.py`** — lớp `Thermostat(target)`; `change(delta)` đổi
   nhiệt độ đặt nhưng luôn trong khoảng 16 đến 30, ra ngoài thì báo `ValueError`
   và giữ nguyên giá trị. Từ 28, gọi `change(1)` rồi `change(5)`. Kết quả: `29`,
   `Lỗi: nhiệt độ phải từ 16 đến 30`, `29`.
4. **`you_do_4_cart.py`** — lớp `Cart` chứa nhiều món `(tên, giá, số lượng)`, có
   `add(...)`, `total()` và `__str__` trả về `2 món, 46000 đồng`. Thêm bút 5000 ×
   2 và vở 12000 × 3 rồi `print`. "Món" ở đây là số dòng trong giỏ.

# Lỗi hay gặp

## 1. Quên `self` trong phương thức

Sai (`broken_no_self.py`):

```python
class Lamp:
    def turn_on():
        print("sáng")


lamp = Lamp()
lamp.turn_on()
```

Lỗi thật:

```text
TypeError: Lamp.turn_on() takes 0 positional arguments but 1 was given
```

Vì sao: `lamp.turn_on()` tự đưa `lamp` vào làm đối số đầu tiên, còn hàm khai báo
không nhận gì. Cách sửa: `def turn_on(self):`.

## 2. Quên `self.` khi cất hoặc đọc

Sai (`broken_missing_attribute.py`):

```python
class Lamp:
    def __init__(self, color):
        color = color


print(Lamp("vàng").color)
```

Lỗi thật:

```text
AttributeError: 'Lamp' object has no attribute 'color'
```

Vì sao: `color = color` gán biến cục bộ cho chính nó, đối tượng không giữ gì. Cách
sửa: `self.color = color`.

## 3. Đặt list ở mức lớp

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_shared_list.py`):

```python
class Playlist:
    songs = []

    def add(self, title):
        self.songs.append(title)


focus = Playlist()
relax = Playlist()
focus.add("Mưa")
print(relax.songs)
```

Kết quả:

```text
['Mưa']
```

Vì sao: tên gán ngay dưới `class`, ngoài mọi phương thức, là **thuộc tính của
lớp**, mọi đối tượng dùng chung. Cách sửa: `self.songs = []` trong `__init__`.
Thuộc tính lớp chỉ nên dùng cho giá trị chung không đổi, như `TAX_PERCENT = 8`.

# Tóm tắt

- Lớp là khuôn; `Product(...)` tạo đối tượng và gọi `__init__`.
- `self` là đối tượng đang xử lý; dữ liệu cất ở `self.tên` thì phương thức khác
  mới thấy.
- Phương thức là nơi đặt quy tắc: kiểm tra trước, sửa sau.
- List và dict của từng đối tượng phải tạo trong `__init__`.
- `__str__` quyết định `print` hiện gì.

Bài tiếp theo: `028-inheritance` — viết lớp mới dựa trên lớp đã có.
