---
title: "Mini-project: tài khoản ngân hàng"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/026-debugging
  - tracks/python/core/L1-junior/027-classes
  - tracks/python/core/L1-junior/028-inheritance
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/classes.html  # lớp, kế thừa, tên bắt đầu bằng gạch dưới
  - https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions  # ngoại lệ tự định nghĩa
  - https://docs.python.org/3/tutorial/floatingpoint.html  # vì sao không dùng float cho tiền
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Mô hình hóa bài toán thành vài lớp, mỗi lớp giữ quy tắc của mình.
- Dùng một họ ngoại lệ riêng để chỗ gọi bắt chung hoặc bắt riêng.
- Viết chuyển khoản sao cho hỏng giữa chừng không làm mất tiền.
- Kiểm tra lớp bằng một file chạy lại được, có cả trường hợp sai.

# Giải thích

Bài này khép lại L1, ghép các bài 016, 017 và 026–028. Ta xây phần lõi của một ngân
hàng nhỏ: tài khoản thường, tài khoản tiết kiệm, chuyển khoản, lịch sử.

## 1. Từ yêu cầu tới lớp

Gạch chân danh từ và động từ trong yêu cầu: "*Tài khoản* có số dư, *gửi* và *rút*
được. *Tài khoản tiết kiệm* phải giữ tối thiểu 50000 và được *cộng lãi*. *Ngân
hàng* *chuyển tiền* giữa hai tài khoản."

| Lớp | Giữ gì | Quy tắc |
|---|---|---|
| `Account` | chủ, số dư, lịch sử | không rút quá số dư, số tiền phải dương |
| `SavingsAccount(Account)` | thêm lãi suất | giữ tối thiểu 50000 |

Chuyển tiền dùng hai tài khoản, không thuộc riêng bên nào, nên viết thành hàm
`transfer`. Không phải thứ gì cũng cần là lớp.

## 2. Tiền là số nguyên

`0.1 + 0.2` trong Python cho `0.30000000000000004`, vì `float` không ghi chính xác
được nhiều số thập phân. Sai số nhỏ cộng dồn qua nhiều giao dịch thành sai sổ. Tiền
Việt không có phần lẻ nên dùng `int` với đơn vị đồng.

## 3. Họ ngoại lệ

```python
class BankError(Exception):
    pass


class NotEnoughMoneyError(BankError):
    pass
```

`NotEnoughMoneyError` là một `BankError`. Chỗ gọi muốn xử lý riêng "không đủ tiền"
thì bắt loại con; muốn báo chung thì bắt `BankError` và được cả họ.

## 4. Dấu gạch dưới ở đầu tên

`self._balance` là lời nhắn "chỉ dùng bên trong lớp". Python không cấm truy cập từ
ngoài, nhưng người đọc biết là phải đi qua `deposit` và `withdraw`. Để ngoài đọc
được số dư, ta viết phương thức `balance()`.

## Dễ nhầm

- `transfer(lan, lan, 100000)` không đổi số dư nhưng thêm hai dòng vô nghĩa vào lịch
  sử, và phép kiểm tổng tiền không phát hiện ra. Không muốn cho phép thì kiểm nguồn
  trùng đích ở đầu `transfer` rồi `raise BankError(...)`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do), bước 1: các lớp

File `bank.py`:

```python
class BankError(Exception):
    pass


class InvalidAmountError(BankError):
    pass


class NotEnoughMoneyError(BankError):
    pass


class Account:
    min_balance = 0

    def __init__(self, owner):
        self.owner = owner
        self.history = []
        self._balance = 0

    def balance(self):
        return self._balance

    def deposit(self, amount):
        check_amount(amount)
        self._balance = self._balance + amount
        self.history.append(("gửi", amount))

    def withdraw(self, amount):
        check_amount(amount)
        available = self._balance - self.min_balance
        if amount > available:
            raise NotEnoughMoneyError(f"{self.owner} chỉ rút được {max(available, 0)}")
        self._balance = self._balance - amount
        self.history.append(("rút", amount))


class SavingsAccount(Account):
    min_balance = 50000

    def __init__(self, owner, yearly_percent):
        super().__init__(owner)
        self.yearly_percent = yearly_percent

    def add_monthly_interest(self):
        interest = self._balance * self.yearly_percent // 100 // 12
        if interest > 0:
            self.deposit(interest)


def check_amount(amount):
    if amount <= 0:
        raise InvalidAmountError("số tiền phải lớn hơn 0")


def transfer(source, target, amount):
    source.withdraw(amount)
    target.deposit(amount)
```

Vì sao viết thế này?

- `withdraw` viết một lần ở `Account`. `SavingsAccount` chỉ đổi `min_balance`; cách
  này giống `hourly_rate` ở bài 028.
- `add_monthly_interest` gọi `self.deposit` chứ không tự cộng `_balance`, nên lãi
  cũng vào lịch sử.
- `//` làm tròn xuống để kết quả là số nguyên.
- Trong `transfer`, `withdraw` đứng **trước**. Nó có thể báo lỗi vì thiếu tiền; khi
  đó `deposit` không chạy và không ai mất gì. Sau khi rút được, `amount` đã qua
  kiểm tra nên `deposit` không còn lý do để báo lỗi.

## Bước 2: chạy thử cả trường hợp đúng lẫn sai

File `check_bank.py`:

```python
from bank import Account, BankError, SavingsAccount, transfer

lan = Account("Lan")
minh = SavingsAccount("Minh", yearly_percent=6)
lan.deposit(300000)
transfer(lan, minh, 200000)
minh.add_monthly_interest()
print("Lan:", lan.balance())
print("Minh:", minh.balance())

for source, target, amount in [(lan, minh, 500000), (minh, lan, 180000), (lan, minh, -1)]:
    try:
        transfer(source, target, amount)
    except BankError as error:
        print("Từ chối:", error)

assert lan.balance() + minh.balance() == 301000
print("Lịch sử của Minh:", minh.history)
```

Kết quả:

```text
Lan: 100000
Minh: 201000
Từ chối: Lan chỉ rút được 100000
Từ chối: Minh chỉ rút được 151000
Từ chối: số tiền phải lớn hơn 0
Lịch sử của Minh: [('gửi', 200000), ('gửi', 1000)]
```

Vì sao viết thế này?

- Lãi một tháng của 200000 với 6% một năm: 200000 × 6 / 100 / 12 = 1000. Số này
  tính tay trước.
- `assert` kiểm tra điều phải luôn đúng: chuyển khoản không tạo ra hay làm mất
  tiền, nên tổng bằng 300000 cộng 1000 lãi, dù có ba lần chuyển hỏng.
- `except BankError` bắt cả hai loại lỗi con.

## Cùng làm (We Do): tài khoản có hạn mức thấu chi

Yêu cầu: `we_do_credit.py` có lớp `CreditAccount` cho phép âm tới một hạn mức. Hạn
mức khác nhau cho từng khách.

Điền các chỗ trống. Gợi ý: `withdraw` tính `số dư - min_balance`. Muốn rút được
100000 khi số dư bằng 0 thì `min_balance` phải bằng bao nhiêu?

```python
from bank import Account, NotEnoughMoneyError


class CreditAccount(Account):
    def __init__(self, owner, limit):
        ____
        self.min_balance = ____


hoa = CreditAccount("Hoa", limit=100000)
hoa.withdraw(70000)
print("Số dư:", hoa.balance())
try:
    hoa.withdraw(50000)
except ____ as error:
    print("Từ chối:", error)
```

Đáp án (`we_do_credit.py`):

```python
from bank import Account, NotEnoughMoneyError


class CreditAccount(Account):
    def __init__(self, owner, limit):
        super().__init__(owner)
        self.min_balance = -limit


hoa = CreditAccount("Hoa", limit=100000)
hoa.withdraw(70000)
print("Số dư:", hoa.balance())
try:
    hoa.withdraw(50000)
except NotEnoughMoneyError as error:
    print("Từ chối:", error)
```

Kết quả:

```text
Số dư: -70000
Từ chối: Hoa chỉ rút được 30000
```

`self.min_balance = ...` tạo thuộc tính riêng cho đối tượng, che thuộc tính cùng
tên của lớp. Không phải sửa `withdraw`.

## Tự làm (You Do)

1. **`you_do_1_statement.py`** — viết hàm `statement(account)` trả về list chuỗi
   như `gửi 300000`, `rút 200000`, và dòng cuối `số dư 100000`. In mỗi chuỗi một
   dòng cho một tài khoản gửi 300000 rồi rút 200000.
2. **`you_do_2_find_owner.py`** — lớp `Bank` có một dict tài khoản theo tên chủ;
   `open(owner)` mở tài khoản, trùng tên thì báo `BankError`; `find(owner)` không
   có cũng báo `BankError`. Mở `Lan` hai lần, tìm `Hoa`. Kết quả:
   `Lỗi: Lan đã có tài khoản`, `Lỗi: không có tài khoản của Hoa`.
3. **`you_do_3_fee.py`** — lớp `FeeAccount` mất thêm 1000 phí mỗi lần rút. Gửi
   50000, rút 20000, in số dư; rồi thử rút 29000. Kết quả: `29000`,
   `Từ chối: Lan chỉ rút được 29000`. Lần rút hỏng không được trừ phí.
4. **`you_do_4_save.py`** — lưu số dư các tài khoản ra `bank.json` rồi đọc lại
   thành đối tượng `Account`. Kết quả: `Lan 120000`, `Minh 80000`.

# Lỗi hay gặp

## 1. Dùng `float` cho tiền

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_float_money.py`):

```python
balance = 0.0
for _ in range(3):
    balance = balance + 0.1
print(balance == 0.3)
print(balance)
```

Kết quả:

```text
False
0.30000000000000004
```

Vì sao: `0.1` không biểu diễn chính xác được dưới dạng `float`. Cách sửa: lưu số
nguyên theo đơn vị nhỏ nhất (đồng, xu). Cần phần lẻ thật sự thì có module
`decimal`.

## 2. Cộng cho người nhận trước

Đoạn này báo lỗi giữa chừng và tạo ra tiền (`wrong_transfer_order.py`):

```python
from bank import Account, BankError


def bad_transfer(source, target, amount):
    target.deposit(amount)
    source.withdraw(amount)


lan = Account("Lan")
minh = Account("Minh")
try:
    bad_transfer(lan, minh, 100000)
except BankError as error:
    print("Từ chối:", error)
print("Minh:", minh.balance())
```

Kết quả:

```text
Từ chối: Lan chỉ rút được 0
Minh: 100000
```

Vì sao: Lan không có tiền, nhưng Minh đã được cộng trước khi phát hiện. Cách sửa:
làm bước có thể hỏng trước. Khi dữ liệu nằm trong cơ sở dữ liệu thì dùng
transaction (`database/core`).

## 3. Sửa thẳng số dư

Đoạn này không báo lỗi mà phá quy tắc (`wrong_direct_balance.py`):

```python
from bank import Account

lan = Account("Lan")
lan._balance = lan._balance - 500000
print(lan.balance(), lan.history)
```

Kết quả:

```text
-500000 []
```

Vì sao: gán thẳng thì bỏ qua mọi kiểm tra và không có dấu vết trong lịch sử. Cách
sửa: chỉ đổi số dư qua `deposit` và `withdraw`; thấy `._` ở ngoài lớp là dấu hiệu
cần xem lại.

# Tóm tắt

- Danh từ gợi ý lớp, động từ gợi ý phương thức; thao tác không thuộc bên nào thì là
  hàm.
- Tiền dùng số nguyên.
- Ngoại lệ có họ: bắt loại con khi cần riêng, bắt loại cha khi xử lý chung.
- Làm bước có thể hỏng trước, thay đổi dữ liệu sau.
- `assert` một điều phải luôn đúng, như tổng tiền không đổi.

Đây là bài cuối L1 của `python/core`. L2 bắt đầu với `030-comprehensions`.
