---
title: "Debug có hệ thống: traceback, breakpoint và pdb"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/016-exceptions
  - tracks/python/core/L1-junior/017-modules-and-stdlib
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/pdb.html  # breakpoint, lệnh n, s, c, p, w, q
  - https://docs.python.org/3/tutorial/errors.html  # traceback
  - https://docs.python.org/3/library/functions.html#breakpoint  # breakpoint()
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đọc traceback từ dưới lên và tìm ra dòng cần xem trong code của mình.
- Thu nhỏ một lỗi thành ví dụ vài dòng chạy lại được.
- Dừng chương trình bằng `breakpoint()`, xem biến và đi từng dòng bằng `pdb`.
- Sửa đúng nguyên nhân và kiểm tra lại, thay vì sửa chỗ báo lỗi.

# Giải thích

Bài 016 xử lý lỗi **đoán trước được**, như người dùng gõ sai. Bài này nói về lỗi
trong chính code của bạn (bug). Đổi thử lung tung có khi làm lỗi biến mất mà không
biết vì sao, rồi nó quay lại. Làm theo quy trình thì nhanh hơn.

## 1. Quy trình năm bước

1. **Lặp lại được**: tìm đầu vào làm lỗi xảy ra mỗi lần chạy.
2. **Thu nhỏ**: bớt dữ liệu, bớt code cho tới khi còn ít nhất mà vẫn lỗi.
3. **Đoán và kiểm tra**: nói rõ "tôi nghĩ `qty` là chuỗi", rồi xem giá trị thật.
4. **Sửa nguyên nhân**, không sửa triệu chứng.
5. **Chạy lại** đúng đầu vào ở bước 1.

## 2. Đọc traceback từ dưới lên

**Traceback** là danh sách lời gọi hàm dẫn tới lỗi. Dòng cuối cùng cho biết loại
lỗi và lý do. Ngay phía trên là dòng code xảy ra lỗi. Đi lên nữa là nơi đã gọi nó.

Nhiều khi dòng dưới cùng nằm trong thư viện. Hãy đi ngược lên tới dòng **đầu tiên
thuộc file của bạn**: thường chính bạn đã đưa giá trị sai vào thư viện.

## 3. Xem giá trị nhanh bằng `print`

`print(f"{qty=}")` in cả tên lẫn giá trị: `qty='2'`. Dấu nháy cho thấy ngay đây là
chuỗi. Cách này hợp với lỗi đơn giản; xong nhớ xóa.

## 4. Dừng lại bằng `breakpoint()`

Đặt `breakpoint()` vào dòng muốn xem. Chạy tới đó, chương trình dừng và mở
**pdb**, trình gỡ lỗi có sẵn của Python:

| Lệnh | Việc |
|---|---|
| `p tên` | in giá trị một biểu thức |
| `n` (next) | chạy hết dòng hiện tại, sang dòng kế |
| `s` (step) | đi vào bên trong hàm được gọi |
| `c` (continue) | chạy tiếp tới `breakpoint()` sau |
| `w` (where) | xem đang ở đâu trong chuỗi gọi hàm |
| `q` (quit) | thoát |

Dòng có mũi tên `->` là dòng **sắp** chạy, chưa chạy.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): chương trình báo lỗi

File `broken_invoice.py` tính tiền hóa đơn:

```python
def line_total(item):
    return item["price"] * item["qty"]


def invoice_total(items):
    total = 0
    for item in items:
        total = total + line_total(item)
    return total


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": "3"},
]
print(invoice_total(items))
```

Dòng cuối của traceback khi chạy:

```text
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

Lần theo năm bước:

- **Lặp lại được**: lần nào chạy cũng lỗi.
- **Đọc traceback**: lỗi ở `total = total + line_total(item)`, tức là
  `line_total` đã trả về một chuỗi. Hàm báo lỗi là `invoice_total`, nhưng giá trị
  sai đến từ chỗ khác.
- **Thu nhỏ**: bỏ món "bút" vẫn lỗi, bỏ món "vở" thì hết. Vậy lỗi nằm ở dữ liệu
  món "vở".
- **Đoán**: `qty` là chuỗi. `12000 * "3"` không báo lỗi, nó lặp chữ `"3"` 12000
  lần.
- **Sửa nguyên nhân**: đổi `qty` sang số ở nơi đọc dữ liệu vào. Thêm `int()` ở
  dòng cộng chỉ làm lỗi biến mất và cho ra một số khổng lồ.

## Ví dụ mẫu, tiếp: không báo lỗi nhưng kết quả sai

File `debug_average.py` tính giá trung bình của **một món**. Mong đợi:
(5000 × 2 + 12000 × 3) / 5 = 9200.

```python
def average_price(items):
    total = 0
    for item in items:
        total = total + item["price"] * item["qty"]
    breakpoint()
    return total / len(items)


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": 3},
]
print(average_price(items))
```

Phiên pdb, phần sau `(Pdb)` là lệnh gõ vào (đường dẫn file đã rút gọn):

```console
> debug_average.py(5)average_price()
-> breakpoint()
(Pdb) p total
46000
(Pdb) p len(items)
2
(Pdb) c
23000.0
```

`total` đúng (46000). `len(items)` là 2: số **loại** món, trong khi cần số lượng
món là 5. Nguyên nhân nằm ở mẫu số. Nhờ dừng ngay trước dòng nghi ngờ, ta loại
được nửa đầu của hàm chỉ với một lệnh `p`.

## Cùng làm (We Do): sửa `average_price`

Yêu cầu: sửa hàm theo điều vừa tìm ra, và thêm dòng kiểm tra để lỗi không quay lại.
`assert điều_kiện` không làm gì khi điều kiện đúng và báo `AssertionError` khi sai.

Điền các chỗ trống. Gợi ý: cần đếm số lượng món trong cùng vòng lặp.

```python
def average_price(items):
    total = 0
    count = 0
    for item in items:
        total = total + item["price"] * item["qty"]
        count = ____
    return total / ____


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": 3},
]
assert average_price(items) == ____
print(average_price(items))
```

Đáp án (`we_do_average_fixed.py`):

```python
def average_price(items):
    total = 0
    count = 0
    for item in items:
        total = total + item["price"] * item["qty"]
        count = count + item["qty"]
    return total / count


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": 3},
]
assert average_price(items) == 9200
print(average_price(items))
```

Kết quả:

```text
9200.0
```

Số 9200 được tính tay trước khi sửa. Nếu chép kết quả chương trình in ra vào
`assert` thì chẳng kiểm tra được gì.

## Tự làm (You Do)

Mỗi file `buggy_*.py` dưới đây chạy được nhưng cho kết quả sai. Tìm nguyên nhân
bằng `print(f"{...=}")` hoặc `breakpoint()`, rồi viết bản sửa.

1. **`buggy_1_countdown.py`** in `[3, 2, 1]`, mong đợi `[3, 2, 1, 0]`. Bản sửa:
   `you_do_1_countdown.py`.
2. **`buggy_2_longest.py`** tìm từ dài nhất nhưng in `ba`, mong đợi `chuối`. Bản
   sửa: `you_do_2_longest.py`.
3. **`buggy_3_discount.py`** giảm giá 10% cho đơn từ 100000 trở lên; đơn đúng
   100000 lại không được giảm. Mong đợi `90000`. Bản sửa:
   `you_do_3_discount.py`.
4. **`buggy_4_remove.py`** xóa các số chẵn nhưng còn sót, in `[1, 4, 5]`, mong
   đợi `[1, 5]`. Bản sửa: `you_do_4_remove.py`.

# Lỗi hay gặp

## 1. Sửa ở chỗ báo lỗi thay vì ở nguyên nhân

Đoạn này hết báo lỗi nhưng cho kết quả sai (`wrong_patch.py`):

```python
def total(items):
    result = 0
    for item in items:
        result = result + int(item["price"] * item["qty"])
    return result


print(total([{"price": 12, "qty": "3"}]))
```

Kết quả:

```text
333333333333
```

Vì sao: `12 * "3"` là chuỗi gồm 12 chữ số 3, và `int()` ngoan ngoãn đổi nó thành
số. Mong đợi 36. Cách sửa: đổi kiểu sớm, `item["price"] * int(item["qty"])`, tốt
nhất là ngay khi đọc dữ liệu.

## 2. Để quên `breakpoint()`

Chương trình chạy trên máy chủ bỗng đứng im hoặc dừng với `bdb.BdbQuit`. Vì sao:
nó đang chờ lệnh pdb mà không có ai gõ. Cách sửa: tìm `breakpoint(` trong toàn bộ
dự án trước khi commit. Lỡ quên thì chạy với `PYTHONBREAKPOINT=0` để Python bỏ qua
mọi `breakpoint()`.

## 3. Tên biến trùng lệnh pdb

Trong pdb gõ `n` để xem biến `n`, chương trình lại chạy sang dòng khác. Vì sao:
`n` là lệnh `next`. Các tên `c`, `s`, `q`, `w` cũng vậy. Cách sửa: gõ `p n`. Biến
đặt tên rõ nghĩa thì không gặp chuyện này.

# Tóm tắt

- Lặp lại được, thu nhỏ, đoán và kiểm tra, sửa nguyên nhân, chạy lại.
- Traceback đọc từ dưới lên; tìm dòng gần nhất thuộc file của mình.
- `print(f"{x=}")` cho lỗi đơn giản; `breakpoint()` với `p`, `n`, `s`, `c` khi cần
  đi từng bước.
- Thêm một `assert` với kết quả tính tay để lỗi không quay lại.

Bài tiếp theo: `027-classes` — gom dữ liệu và các hàm xử lý nó vào một chỗ.
