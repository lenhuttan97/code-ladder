---
title: "Mini-project: sổ liên lạc trên dòng lệnh"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/013-tuples-dicts-sets
  - tracks/python/core/L1-junior/015-sorting-with-key
  - tracks/python/core/L1-junior/016-exceptions
  - tracks/python/core/L1-junior/017-modules-and-stdlib
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/modules.html  # tách module
  - https://docs.python.org/3/library/stdtypes.html#str.isdecimal  # kiểm tra chuỗi chữ số
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tách chương trình thành phần xử lý dữ liệu và phần giao tiếp với người dùng.
- Lưu danh bạ trong dict và kiểm tra dữ liệu trước khi lưu.
- Báo lỗi bằng ngoại lệ riêng và bắt nó ở một chỗ duy nhất.
- Viết file kiểm tra nhanh cho phần xử lý mà không phải gõ tay.

# Giải thích

Bài này ghép các bài 012–017: hàm, dict, sắp xếp, ngoại lệ và module. Kết quả là
một sổ liên lạc chạy trong terminal: thêm người, tìm số, xóa, liệt kê.

## 1. Chia việc trước khi viết

| File | Việc | Không làm |
|---|---|---|
| `contacts.py` | thêm, tìm, kiểm tra số điện thoại | không `input`, không `print` |
| `contact_app.py` | hỏi người dùng, in kết quả, in lỗi | không tự kiểm tra số điện thoại |

Chia như vậy vì hai phần đổi theo lý do khác nhau. Mai này đổi giao diện dòng
lệnh thành trang web thì `contacts.py` giữ nguyên. Và phần không có `input` thì
kiểm tra tự động được.

## 2. Dữ liệu

Một dict `{tên: số điện thoại}`. Tên là khóa vì người dùng tìm theo tên. Số điện
thoại lưu bằng **chuỗi**: nó bắt đầu bằng `0` và ta không bao giờ cộng trừ nó.
`int("0901234567")` làm mất số 0 đầu.

## 3. Lỗi đi theo một đường

Các hàm trong `contacts.py` gặp dữ liệu sai thì `raise ContactError(...)`. Vòng
lặp trong `contact_app.py` có đúng một `except ContactError` để in lỗi rồi hỏi
lệnh tiếp theo. Thêm lệnh mới không phải viết lại phần báo lỗi.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do), bước 1: phần xử lý

File `contacts.py`:

```python
class ContactError(Exception):
    pass


def add_contact(contacts, name, phone):
    name = name.strip()
    if name == "":
        raise ContactError("tên không được để trống")
    if len(phone) != 10 or not phone.isdecimal():
        raise ContactError("số điện thoại phải gồm đúng 10 chữ số")
    if name in contacts:
        raise ContactError(f"{name} đã có trong danh bạ")
    contacts[name] = phone


def find_phone(contacts, name):
    if name not in contacts:
        raise ContactError(f"không tìm thấy {name}")
    return contacts[name]
```

Vì sao viết thế này?

- `contacts` là tham số chứ không phải biến toàn cục, nên file kiểm tra tạo được
  một danh bạ riêng, trống.
- Kiểm tra hết rồi mới gán `contacts[name] = phone` ở dòng cuối. Có lỗi thì danh
  bạ không bị sửa dở.
- `isdecimal()` trả về `True` khi chuỗi chỉ gồm chữ số.
- `add_contact` cắt khoảng trắng ở tên còn `find_phone` thì chưa, nên tìm `"Lan "`
  sẽ báo không tìm thấy. Muốn chịu được lỗi gõ này, thêm `name = name.strip()` vào
  đầu `find_phone`: thêm và tìm phải làm sạch tên theo cùng một cách.
- Hàm không trả về gì: dict sửa được tại chỗ nên chỗ gọi thấy ngay thay đổi.

## Bước 2: kiểm tra phần xử lý

Chưa cần giao diện đã biết phần lõi đúng hay sai. File `check_contacts.py`:

```python
from contacts import ContactError, add_contact, find_phone

contacts = {}
add_contact(contacts, " Lan ", "0901234567")
print(find_phone(contacts, "Lan"))

for name, phone in [("", "0901234567"), ("Minh", "12ab"), ("Lan", "0909999999")]:
    try:
        add_contact(contacts, name, phone)
    except ContactError as error:
        print("Từ chối:", error)

print("Số người:", len(contacts))
```

Kết quả:

```text
0901234567
Từ chối: tên không được để trống
Từ chối: số điện thoại phải gồm đúng 10 chữ số
Từ chối: Lan đã có trong danh bạ
Số người: 1
```

Dòng cuối quan trọng: ba lần thêm sai không để lại gì trong danh bạ.

## Bước 3: phần giao tiếp

File `contact_app.py`:

```python
from contacts import ContactError, add_contact, find_phone


def run():
    contacts = {}
    while True:
        command = input("Lệnh (thêm/tìm/thoát): ").strip().lower()
        if command == "thoát":
            print("Tạm biệt!")
            break
        try:
            if command == "thêm":
                add_contact(contacts, input("Tên: "), input("Số: "))
                print("Đã lưu")
            elif command == "tìm":
                print("Số:", find_phone(contacts, input("Tên: ")))
            else:
                print("Không có lệnh này")
        except ContactError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    run()
```

Một phiên chạy thật:

```console
Lệnh (thêm/tìm/thoát): thêm
Tên: Lan
Số: 0901234567
Đã lưu
Lệnh (thêm/tìm/thoát): tìm
Tên: Minh
Lỗi: không tìm thấy Minh
Lệnh (thêm/tìm/thoát): tìm
Tên: Lan
Số: 0901234567
Lệnh (thêm/tìm/thoát): thoát
Tạm biệt!
```

Vì sao viết thế này?

- `try` bọc phần xử lý một lệnh, nằm trong vòng lặp. Lỗi ở lệnh này không làm
  dừng chương trình.
- Chỉ bắt `ContactError`. Nếu code có lỗi gõ sai tên biến, `NameError` vẫn hiện
  ra để bạn sửa.

## Cùng làm (We Do): lệnh xóa, `we_do_remove.py`

Yêu cầu: viết `remove_contact(contacts, name)` xóa một người và **trả về** số
điện thoại đã xóa để có thể in lại. Tên không có thì báo lỗi như lúc tìm.

Điền các chỗ trống. Gợi ý: đã có sẵn một hàm vừa kiểm tra tên vừa trả về số.

```python
from contacts import ContactError, find_phone


def remove_contact(contacts, name):
    phone = ____
    ____ contacts[name]
    return phone


contacts = {"Lan": "0901234567", "Minh": "0907654321"}
print("Đã xóa số:", remove_contact(contacts, "Lan"))
print(contacts)
try:
    remove_contact(contacts, "Lan")
except ____ as error:
    print("Lỗi:", error)
```

Đáp án (`we_do_remove.py`):

```python
from contacts import ContactError, find_phone


def remove_contact(contacts, name):
    phone = find_phone(contacts, name)
    del contacts[name]
    return phone


contacts = {"Lan": "0901234567", "Minh": "0907654321"}
print("Đã xóa số:", remove_contact(contacts, "Lan"))
print(contacts)
try:
    remove_contact(contacts, "Lan")
except ContactError as error:
    print("Lỗi:", error)
```

Kết quả:

```text
Đã xóa số: 0901234567
{'Minh': '0907654321'}
Lỗi: không tìm thấy Lan
```

Dùng lại `find_phone` nên không phải viết lại phần kiểm tra, và thông báo lỗi ở
hai lệnh luôn giống nhau.

## Tự làm (You Do)

Dùng danh bạ
`{"Minh": "0907654321", "lan": "0901234567", "Lan Anh": "0912345678"}` cho cả ba
bài đầu.

1. **`you_do_1_list.py`** — viết `list_contacts(contacts)` trả về list các tuple
   `(tên, số)` xếp theo tên, không phân biệt hoa thường. In mỗi người một dòng.
   Kết quả: `lan: 0901234567`, `Lan Anh: 0912345678`, `Minh: 0907654321`.
2. **`you_do_2_search.py`** — viết `search(contacts, text)` trả về list các tên
   có chứa `text`, không phân biệt hoa thường. Tìm `"LAN"`. Kết quả:
   `['lan', 'Lan Anh']`.
3. **`you_do_3_update.py`** — viết `update_phone(contacts, name, phone)`: tên
   không có hoặc số sai thì báo `ContactError`. Đổi số của Minh thành
   `0999999999`, rồi thử đổi thành `123`. Kết quả: `0999999999`,
   `Lỗi: số điện thoại phải gồm đúng 10 chữ số`.
4. **`you_do_4_app.py`** — chép `contact_app.py`, thêm lệnh `xóa` và `xem` (gọi
   các hàm đã viết). Gõ `thêm`, `Lan`, `0901234567`, `xem`, `xóa`, `Lan`, `xem`,
   `thoát`. Danh bạ trống thì `xem` in `Danh bạ trống`.

# Lỗi hay gặp

## 1. Lưu số điện thoại bằng `int`

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_int_phone.py`):

```python
contacts = {"Lan": int("0901234567")}
print(contacts["Lan"])
```

Kết quả:

```text
901234567
```

Vì sao: với số nguyên, số 0 ở đầu không có ý nghĩa nên bị bỏ. Cách sửa: giữ
nguyên chuỗi. Mã sinh viên, mã bưu chính, số tài khoản cũng vậy.

## 2. Vừa duyệt dict vừa xóa

Sai (`broken_delete_in_loop.py`):

```python
contacts = {"Lan": "0901234567", "Minh": "0907654321"}
for name in contacts:
    if name.startswith("L"):
        del contacts[name]
```

Lỗi thật:

```text
RuntimeError: dictionary changed size during iteration
```

Vì sao: vòng lặp đang đi trên chính dict bị thay đổi. Cách sửa: duyệt trên bản
sao các khóa, `for name in list(contacts):`.

## 3. Bắt lỗi ở sai chỗ

Sai (`broken_uncaught.py`):

```python
from contacts import ContactError, find_phone

contacts = {}
phone = find_phone(contacts, "Lan")
try:
    print(phone)
except ContactError as error:
    print("Lỗi:", error)
```

Lỗi thật:

```text
contacts.ContactError: không tìm thấy Lan
```

Vì sao: lời gọi có thể gây lỗi nằm **trước** `try`. Cách sửa: đưa dòng
`phone = find_phone(...)` vào trong `try`. Tên lỗi có thêm `contacts.` ở đầu vì
nó được định nghĩa trong module đó.

# Tóm tắt

- Phần xử lý không `input`, không `print`; phần giao tiếp không chứa quy tắc dữ
  liệu.
- Kiểm tra hết điều kiện trước, sửa dữ liệu sau cùng.
- Một loại ngoại lệ riêng và một chỗ bắt giúp thêm lệnh mới dễ dàng.
- Mã số bắt đầu bằng 0 thì lưu bằng chuỗi.

Tắt chương trình là mất hết danh bạ. Bài tiếp theo, `019-file-io`, lưu dữ liệu
ra file.
