---
title: "Kế thừa và đa hình"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/027-classes
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/classes.html#inheritance  # lớp con, ghi đè, isinstance
  - https://docs.python.org/3/library/functions.html#super  # super()
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết lớp con dùng lại dữ liệu và phương thức của lớp cha.
- Ghi đè một phương thức và gọi bản của lớp cha bằng `super()`.
- Dùng đa hình để thay một chuỗi `if` kiểm tra loại.
- Nhận ra trường hợp không nên kế thừa.

# Giải thích

Bài 027 viết một lớp cho một loại thứ. Bãi giữ xe có xe máy và ô tô: cả hai đều có
biển số và giờ vào, nhưng tính phí khác nhau. Viết hai lớp riêng thì phần chung bị
chép đôi. **Kế thừa** (inheritance) cho lớp mới nhận sẵn mọi thứ của lớp cũ, chỉ
viết phần khác.

## 1. Lớp cha và lớp con

`class Car(Vehicle):` nói rằng `Car` là một loại `Vehicle`. `Vehicle` là **lớp
cha**, `Car` là **lớp con**. Khi gọi `car.label()`, Python tìm `label` trong `Car`
trước, không có thì lên `Vehicle`.

Bạn đã kế thừa ở bài 016: `class NotEnoughMoneyError(Exception)`.

## 2. Ghi đè

Lớp con viết một phương thức **trùng tên** với lớp cha thì bản của lớp con được
dùng. Đó là **ghi đè** (override).

## 3. `super()`: dùng lại phần của lớp cha

`super().fee(hours)` gọi bản `fee` của lớp cha. Hay gặp nhất là trong `__init__`:
lớp con có thêm dữ liệu riêng thì vẫn phải để lớp cha điền phần của nó bằng
`super().__init__(plate)`.

## 4. Đa hình

Vòng lặp gọi `vehicle.fee(3)` cho từng xe mà không cần biết đó là xe gì; mỗi đối
tượng tự dùng bản `fee` của lớp mình. Đó là **đa hình** (polymorphism). Thêm xe
buýt thì viết thêm một lớp, vòng lặp giữ nguyên.

## Khi nào không nên kế thừa?

Thử nói câu "A **là một** B". "Ô tô là một phương tiện": đúng. "Bãi xe là một danh
sách xe": không ổn, bãi xe **có** danh sách xe. Trường hợp sau thì cất list vào một
thuộc tính, đừng kế thừa `list`; nếu không, ai cũng gọi được `parking.clear()`.

## Dễ nhầm

- Sửa `hourly_rate` ở `Vehicle` thì `Motorbike` đổi theo, còn `Car` thì không, vì
  `Car` đã ghi đè giá.
- Ghi đè mà gõ sai tên (`fees` thay vì `fee`) thì không có lỗi nào: bản của lớp cha
  vẫn chạy. Viết xong hãy chạy thử một lần.
- `type(car) == Vehicle` là `False`, còn `isinstance(car, Vehicle)` là `True`: chỉ
  `isinstance` tính cả lớp cha.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `parking.py`

```python
class Vehicle:
    hourly_rate = 5000

    def __init__(self, plate):
        self.plate = plate

    def fee(self, hours):
        return self.hourly_rate * hours

    def label(self):
        return f"Xe {self.plate}"


class Motorbike(Vehicle):
    pass


class Car(Vehicle):
    hourly_rate = 20000

    def __init__(self, plate, seats):
        super().__init__(plate)
        self.seats = seats

    def fee(self, hours):
        base = super().fee(hours)
        if self.seats > 7:
            return base + 10000
        return base


vehicles = [Motorbike("59A-111"), Car("51G-222", 5), Car("50B-333", 16)]
total = 0
for vehicle in vehicles:
    fee = vehicle.fee(3)
    total = total + fee
    print(vehicle.label(), fee)
print("Tổng:", total)
```

Kết quả:

```text
Xe 59A-111 15000
Xe 51G-222 60000
Xe 50B-333 70000
Tổng: 145000
```

Vì sao viết thế này?

- `Motorbike` không thêm gì (`pass`) nhưng vẫn có đủ `plate`, `fee`, `label`.
- `Car` chỉ đổi `hourly_rate`; công thức `giá × giờ` nằm một chỗ ở lớp cha.
  `self.hourly_rate` lấy giá trị của lớp con trước.
- `Car.__init__` gọi `super().__init__(plate)` để lớp cha tự lo phần `plate`. Mai
  này `Vehicle` lưu thêm giờ vào, `Car` không phải sửa.
- `label` không bị ghi đè nên cả ba xe dùng chung một bản.
- Vòng lặp không có `if` nào hỏi loại xe.

## Cùng làm (We Do): `we_do_notifications.py`

Yêu cầu: gửi thông báo qua nhiều kênh. SMS chỉ được 20 ký tự nên phải cắt bớt;
email có thêm dòng tiêu đề.

Điền các chỗ trống. Gợi ý: phương thức nào của lớp cha đã làm sẵn phần ghép người
nhận với nội dung?

```python
class Notification:
    def __init__(self, receiver):
        self.receiver = receiver

    def render(self, message):
        return f"Tới {self.receiver}: {message}"


class SmsNotification(____):
    def render(self, message):
        return super().render(____)


class EmailNotification(Notification):
    def __init__(self, receiver, subject):
        ____
        self.subject = subject

    def render(self, message):
        return f"[{self.subject}] {____}"


channels = [SmsNotification("0901"), EmailNotification("lan@example.com", "Lịch học")]
for channel in channels:
    print(channel.render("Lớp Python bắt đầu lúc 19 giờ"))
```

Đáp án (`we_do_notifications.py`):

```python
class Notification:
    def __init__(self, receiver):
        self.receiver = receiver

    def render(self, message):
        return f"Tới {self.receiver}: {message}"


class SmsNotification(Notification):
    def render(self, message):
        return super().render(message[:20])


class EmailNotification(Notification):
    def __init__(self, receiver, subject):
        super().__init__(receiver)
        self.subject = subject

    def render(self, message):
        return f"[{self.subject}] {super().render(message)}"


channels = [SmsNotification("0901"), EmailNotification("lan@example.com", "Lịch học")]
for channel in channels:
    print(channel.render("Lớp Python bắt đầu lúc 19 giờ"))
```

Kết quả:

```text
Tới 0901: Lớp Python bắt đầu l
[Lịch học] Tới lan@example.com: Lớp Python bắt đầu lúc 19 giờ
```

`SmsNotification` không có `__init__` nên dùng luôn bản của lớp cha. Cả hai lớp con
chỉ viết phần khác biệt.

## Tự làm (You Do)

1. **`you_do_1_animals.py`** — lớp `Animal` có `sound()` trả về `"..."`. `Dog` trả
   về `"gâu"`, `Cat` trả về `"meo"`, `Fish` không ghi đè. Duyệt một list có cả ba
   và in. Kết quả: `gâu`, `meo`, `...`.
2. **`you_do_2_employee.py`** — `Employee(name, salary)` có `monthly_pay()`.
   `Salesperson` thêm `commission`, lương bằng lương cơ bản cộng hoa hồng, dùng
   `super()`. Thử lương 10 triệu, hoa hồng 2 triệu. Kết quả: `12000000`.
3. **`you_do_3_replace_if.py`** — hàm `price(kind)` đang dùng `if`: `"adult"` trả
   về 50000, `"child"` trả về 25000, còn lại 0. Thay bằng ba lớp có chung phương
   thức `price()`, rồi in giá cả ba. Kết quả: `50000`, `25000`, `0`.
4. **`you_do_4_has_a.py`** — lớp `ParkingLot(capacity)` **có** một list xe chứ
   không kế thừa `list`. `park(plate)` báo `ValueError` khi đầy. Sức chứa 1, gửi
   hai xe. Kết quả: `Đã gửi 59A-111`, `Lỗi: bãi đã đầy`.

# Lỗi hay gặp

## 1. Quên gọi `super().__init__`

Sai (`broken_no_super.py`):

```python
class Vehicle:
    def __init__(self, plate):
        self.plate = plate


class Car(Vehicle):
    def __init__(self, plate, seats):
        self.seats = seats


print(Car("51G-222", 5).plate)
```

Lỗi thật:

```text
AttributeError: 'Car' object has no attribute 'plate'
```

Vì sao: `Car` ghi đè `__init__` nên bản của `Vehicle` không chạy, `plate` chưa bao
giờ được cất. Cách sửa: `super().__init__(plate)` ở dòng đầu.

## 2. Ghi đè nhưng đổi tham số

Sai (`broken_changed_signature.py`):

```python
class Vehicle:
    def fee(self, hours):
        return 5000 * hours


class Truck(Vehicle):
    def fee(self, hours, weight):
        return 5000 * hours + 1000 * weight


for vehicle in [Vehicle(), Truck()]:
    print(vehicle.fee(2))
```

Lỗi thật:

```text
TypeError: Truck.fee() missing 1 required positional argument: 'weight'
```

Vì sao: chỗ gọi chỉ biết `fee(hours)`. Lớp con đòi thêm tham số thì không thay thế
được cho lớp cha. Cách sửa: đưa `weight` vào `__init__` của `Truck`, giữ
`fee(self, hours)`.

## 3. Kiểm tra loại bằng `if` thay vì đa hình

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_type_check.py`):

```python
class Motorbike:
    pass


class Car:
    pass


class Bus:
    pass


def fee(vehicle):
    if isinstance(vehicle, Car):
        return 20000
    return 5000


print(fee(Bus()))
```

Kết quả:

```text
5000
```

Vì sao: `isinstance(x, Car)` hỏi `x` có phải đối tượng của `Car` không. Thêm lớp
`Bus` mà quên sửa hàm `fee`, xe buýt bị tính giá xe máy. Cách sửa: đưa `fee` vào
từng lớp.

# Tóm tắt

- `class Con(Cha):` nhận sẵn thuộc tính và phương thức của `Cha`.
- Trùng tên là ghi đè; `super()` gọi bản của lớp cha.
- Lớp con có `__init__` riêng thì gọi `super().__init__(...)`.
- Đa hình: gọi cùng một tên phương thức, mỗi loại làm theo cách của mình.
- Chỉ kế thừa khi "A là một B"; còn "A có B" thì dùng thuộc tính.

Bài tiếp theo: `029-project-bank-accounts` — ghép lớp, kế thừa và ngoại lệ.
