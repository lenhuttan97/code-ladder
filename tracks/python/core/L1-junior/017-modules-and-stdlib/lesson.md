---
title: "Module: chia code thành nhiều file và dùng thư viện chuẩn"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/012-functions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/modules.html  # module, import, from, __name__, đường dẫn tìm module
  - https://docs.python.org/3/library/math.html  # ceil, sqrt, pi
  - https://docs.python.org/3/library/statistics.html  # mean, median
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tách các hàm ra một file riêng và dùng lại bằng `import`.
- Chọn giữa `import module` và `from module import tên`.
- Dùng `if __name__ == "__main__":` để một file vừa chạy được vừa import được.
- Tìm và dùng một hàm trong thư viện chuẩn (`math`, `statistics`).

# Giải thích

Bài 012 gom code thành hàm. Khi có vài chục hàm, một file dài vài trăm dòng trở
nên khó tìm, và chương trình khác muốn dùng lại một hàm thì phải chép. **Module**
giải quyết cả hai: mỗi file `.py` là một module, và file khác lấy được hàm của
nó bằng `import`.

## 1. Mỗi file `.py` là một module

File `pricing.py` là module tên `pricing` (bỏ đuôi `.py`). Hai cách lấy nội
dung của nó:

| Cách viết | Cách gọi | Dùng khi |
|---|---|---|
| `import pricing` | `pricing.add_tax(100)` | muốn thấy rõ hàm từ đâu ra |
| `from pricing import add_tax` | `add_tax(100)` | dùng nhiều lần, tên đã rõ nghĩa |

Tránh `from pricing import *`: nó đổ mọi tên vào file của bạn, đọc code không
biết tên nào từ đâu và dễ đè lên nhau.

Một tên chỉ trỏ tới một thứ: lấy `add_tax` bằng `from`, rồi tự viết thêm một hàm
`add_tax` thì hàm viết sau được dùng, Python không nhắc gì. Cần cả hai thì viết
`import pricing` và gọi `pricing.add_tax`.

## 2. Python tìm module ở đâu

Khi chạy `python3 app.py`, Python tìm trong thư mục chứa `app.py` trước (trừ vài
module nạp sẵn cùng Python), rồi tới thư viện chuẩn và các package đã cài. Đặt
hai file cạnh nhau là `import` được. Nơi bạn đứng gõ lệnh không được tính: chạy
`python3 shop/shop_app.py` trong khi `pricing.py` nằm ngoài thư mục `shop/` thì báo
`ModuleNotFoundError`.

## 3. `import` chạy cả file

Lần `import` đầu tiên, Python chạy module từ trên xuống, kể cả các lệnh `print`
nằm ngoài hàm. Các lần sau trong cùng chương trình dùng lại kết quả đó.

Vậy đặt phần chạy thử ở đâu để không hiện ra khi bị import? Python gán biến
`__name__` cho mỗi file: file được chạy trực tiếp có `__name__` bằng
`"__main__"`, file được import có `__name__` bằng tên module. Do đó:

```python
if __name__ == "__main__":
    print("Chỉ hiện khi chạy trực tiếp file này")
```

## 4. Thư viện chuẩn

Cài Python là có sẵn hàng trăm module, gọi chung là **thư viện chuẩn**. Vài cái
hay dùng: `math` (toán), `random` (số ngẫu nhiên), `statistics` (thống kê),
`datetime` (bài 021), `json` và `csv` (bài 020). Trước khi tự viết một hàm phổ
biến, hãy tra https://docs.python.org/3/library/ xem đã có chưa.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): một module, một chương trình

Module tính giá, file `pricing.py`:

```python
import math

TAX_PERCENT = 8


def add_tax(price):
    return price + price * TAX_PERCENT // 100


def boxes_needed(items, box_size):
    return math.ceil(items / box_size)


if __name__ == "__main__":
    print("Thử add_tax:", add_tax(100000))
    print("Thử boxes_needed:", boxes_needed(13, 6))
```

Chạy trực tiếp `python3 pricing.py`:

```text
Thử add_tax: 108000
Thử boxes_needed: 3
```

Chương trình dùng module đó, file `shop_app.py`:

```python
import pricing
from pricing import boxes_needed

total = pricing.add_tax(250000)
print("Phải trả:", total)
print("Số hộp:", boxes_needed(20, 6))
print("Thuế:", pricing.TAX_PERCENT, "%")
```

Chạy `python3 shop_app.py`:

```text
Phải trả: 270000
Số hộp: 4
Thuế: 8 %
```

Vì sao viết thế này?

- `math.ceil` làm tròn lên: 13 món chia 6 được hơn 2 hộp thì phải dùng 3 hộp.
  Hàm này có sẵn nên không tự viết.
- `TAX_PERCENT` viết hoa theo quy ước cho giá trị không đổi. Thuế đổi thì sửa
  một chỗ, mọi chương trình import đều nhận giá trị mới.
- Hai dòng `Thử ...` không hiện khi chạy `shop_app.py`, vì lúc đó `__name__`
  trong `pricing.py` là `"pricing"`.
- `import` đặt ở đầu file để người đọc thấy ngay file này cần gì.

## Cùng làm (We Do): module xử lý tên

Yêu cầu: `text_tools.py` có hàm `clean_name(name)` bỏ khoảng trắng thừa và viết
hoa chữ đầu mỗi từ. `we_do_guests.py` dùng nó để in danh sách khách.

Module `text_tools.py`:

```python
def clean_name(name):
    words = name.split()
    return " ".join(words).title()


if __name__ == "__main__":
    print(clean_name("  lan   anh "))
```

Chạy trực tiếp:

```text
Lan Anh
```

`split()` không đối số cắt chuỗi theo mọi khoảng trắng và bỏ phần rỗng;
`" ".join(words)` nối lại bằng một dấu cách.

Điền các chỗ trống trong chương trình chính. Gợi ý: nhìn cách gọi `clean_name`
ở dòng `print` để chọn kiểu import.

```python
____ text_tools ____ clean_name

for guest in ["  lan   anh ", "MINH"]:
    print("Khách:", clean_name(guest))
print("Tên module:", ____)
```

Đáp án (`we_do_guests.py`):

```python
from text_tools import clean_name

for guest in ["  lan   anh ", "MINH"]:
    print("Khách:", clean_name(guest))
print("Tên module:", __name__)
```

Kết quả:

```text
Khách: Lan Anh
Khách: Minh
Tên module: __main__
```

Dòng cuối in `__main__` vì `we_do_guests.py` là file được chạy trực tiếp.

## Tự làm (You Do)

1. **`you_do_1_math.py`** — dùng `math.sqrt` tính cạnh huyền của tam giác vuông
   có hai cạnh 3 và 4; dùng `math.floor` làm tròn xuống `7.9`. Kết quả: `5.0`,
   `7`.
2. **`you_do_2_statistics.py`** — import `mean` và `median` từ `statistics`, in
   trung bình và trung vị của `[4, 8, 9]`. Kết quả: `7`, `8`.
3. **`temperature.py`** và **`you_do_3_weather.py`** — module có hàm
   `to_fahrenheit(celsius)` tính `celsius * 9 / 5 + 32`, kèm phần chạy thử không
   hiện khi import. Chương trình chính in nhiệt độ 30 độ C. Kết quả của
   chương trình chính: `86.0`.
4. **`you_do_4_leap.py`** — tra docs module `calendar`, tìm hàm kiểm tra năm
   nhuận, rồi in các năm nhuận từ 2020 đến 2030. Kết quả: `2020`, `2024`,
   `2028`.

# Lỗi hay gặp

## 1. Đặt tên file trùng module có sẵn

Trong thư mục `shadow/` có một file bạn tự tạo tên `random.py` (nội dung chỉ là
`print` hay để trống), và `shadow/broken_shadow.py`:

```python
import random

print(random.randint(1, 6))
```

Lỗi thật (phần đầu dòng):

```text
AttributeError: module 'random' has no attribute 'randint'
```

Vì sao: thư mục của chương trình được tìm trước, nên Python nạp `random.py` của
bạn chứ không phải của thư viện chuẩn. Phần sau của thông báo gợi ý đổi tên file.
Cách sửa: đổi tên, ví dụ `dice_game.py`. Đừng đặt file là `random.py`,
`math.py`, `json.py`, `test.py`...

## 2. Quên tên module khi gọi

Sai (`broken_no_prefix.py`):

```python
import math

print(ceil(2.1))
```

Lỗi thật:

```text
NameError: name 'ceil' is not defined
```

Vì sao: `import math` chỉ đưa tên `math` vào file. Cách sửa: `math.ceil(2.1)`,
hoặc `from math import ceil`.

## 3. Import file không có

Sai (`broken_missing_module.py`):

```python
import pricng

print(pricng.add_tax(1000))
```

Lỗi thật:

```text
ModuleNotFoundError: No module named 'pricng'
```

Vì sao: gõ sai tên, hoặc file nằm ở thư mục khác, hoặc package chưa cài. Cách
sửa: so từng chữ với tên file, và nhớ không viết đuôi `.py` trong `import`.

# Tóm tắt

- Mỗi file `.py` là một module; `import ten` rồi gọi `ten.ham()`, hoặc
  `from ten import ham` rồi gọi `ham()`.
- `import` chạy toàn bộ file một lần. Phần chạy thử để trong
  `if __name__ == "__main__":`.
- Python tìm trong thư mục của chương trình trước, nên đừng đặt tên file trùng
  thư viện chuẩn.
- Tra thư viện chuẩn trước khi tự viết.

Bài tiếp theo: `018-project-contact-book` — ghép hàm, dict, ngoại lệ và module
thành sổ liên lạc.
