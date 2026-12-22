---
title: "Tuple, dict và set: chọn đúng chỗ chứa dữ liệu"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L0-beginner/010-lists
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences  # tuple, tách tuple
  - https://docs.python.org/3/tutorial/datastructures.html#sets  # set, set rỗng, phép toán tập hợp
  - https://docs.python.org/3/tutorial/datastructures.html#dictionaries  # dict, thứ tự chèn, khóa bất biến
  - https://docs.python.org/3/library/stdtypes.html#mapping-types-dict  # get, items, del
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo tuple và tách nó thành nhiều biến trong một dòng.
- Thêm, đọc, sửa, xóa và duyệt các cặp khóa–giá trị trong dict; dùng `get()`
  khi khóa có thể không tồn tại.
- Dùng set để bỏ giá trị trùng và so hai nhóm.
- Chọn list, tuple, dict hay set cho một tình huống và nói được lý do.

# Giải thích

List (bài 010) giữ một dãy có thứ tự và tìm phần tử theo vị trí. Nhưng muốn
biết giá món "phở", ta có tên món chứ không có vị trí. Python có thêm ba kiểu
chứa dữ liệu, mỗi kiểu trả lời một loại câu hỏi khác nhau.

## 1. Tuple: một nhóm cố định

**Tuple** viết như list nhưng dùng ngoặc tròn: `point = (3, 5)`. Đọc bằng chỉ
số như list (`point[0]` là `3`), nhưng không thêm, xóa hay thay phần tử được.

Tuple hợp với vài giá trị đi liền nhau mà mỗi vị trí mang một nghĩa, ví dụ
(tên, năm sinh). **Tách tuple** (unpacking) gán từng phần tử cho một biến:

```python
name, year = ("Lan", 2005)
```

Sau dòng này `name` là `"Lan"`, `year` là `2005`. Số biến phải bằng số phần tử.

## 2. Dict: tra giá trị theo khóa

**Dict** (từ điển) lưu các cặp **khóa: giá trị** trong ngoặc nhọn:

```python
prices = {"phở": 45000, "bún": 40000}
```

- `prices["phở"]` đọc giá trị; khóa không có thì báo `KeyError`.
- `prices["cơm"] = 35000` thêm cặp mới; nếu khóa đã có thì ghi đè giá trị cũ.
- `del prices["bún"]` xóa cặp.
- `"phở" in prices` kiểm tra **khóa**, không kiểm tra giá trị.
- `prices.get("chè", 0)` trả về `0` khi không có khóa `"chè"`, không báo lỗi.

Mỗi khóa chỉ xuất hiện một lần. Khi duyệt, dict giữ đúng thứ tự đã thêm vào.
`for dish, price in prices.items():` lấy từng cặp; mỗi cặp là một tuple được
tách ra hai biến.

Khóa phải là giá trị không sửa được như chuỗi, số, hoặc tuple chứa chuỗi và
số. List không làm khóa được.

## 3. Set: các giá trị không trùng

**Set** (tập hợp) giữ mỗi giá trị một lần và không có vị trí:

- `set(["a", "b", "a"])` cho một set gồm `"a"` và `"b"`.
- `a & b`: phần tử có ở cả hai. `a | b`: có ở ít nhất một bên. `a - b`: có ở
  `a` mà không có ở `b`.
- `s.add(x)` thêm một phần tử.

Set không có thứ tự, nên khi in, các phần tử có thể hiện theo thứ tự bất kỳ.
Set rỗng viết là `set()`; `{}` là dict rỗng.

## 4. Chọn kiểu nào?

| Cần gì | Dùng |
|---|---|
| Dãy có thứ tự, sẽ thêm bớt | list |
| Vài giá trị cố định đi cùng nhau | tuple |
| Tra giá trị theo tên hoặc mã | dict |
| Bỏ trùng, so hai nhóm | set |

Hỏi "có `x` trong này không?" trên set và dict nhanh hơn trên list nhiều khi
dữ liệu lớn: list phải dò lần lượt từng phần tử, còn set và dict tìm thẳng tới
chỗ cần.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `order_bill.py`

Bếp nhận danh sách món theo thứ tự khách gọi, có món lặp lại. Cần đếm từng
món, tính tiền và biết có bao nhiêu món khác nhau.

```python
orders = ["phở", "bún", "phở", "cơm", "phở", "bún"]
prices = {"phở": 45000, "bún": 40000, "cơm": 35000}

counts = {}
for dish in orders:
    counts[dish] = counts.get(dish, 0) + 1

total = 0
for dish, quantity in counts.items():
    cost = prices[dish] * quantity
    total = total + cost
    print(f"{dish}: {quantity} x {prices[dish]} = {cost}")

print("Tổng:", total)
print("Số món khác nhau:", len(set(orders)))
```

Kết quả:

```text
phở: 3 x 45000 = 135000
bún: 2 x 40000 = 80000
cơm: 1 x 35000 = 35000
Tổng: 250000
Số món khác nhau: 3
```

Vì sao viết thế này?

- `orders` là list vì món lặp lại và thứ tự gọi có ý nghĩa.
- `prices` là dict vì ta có tên món và cần giá.
- `counts.get(dish, 0) + 1`: lần đầu gặp món thì chưa có khóa, `get` cho `0`
  rồi cộng 1. Viết `counts[dish] + 1` sẽ báo `KeyError` ngay món đầu tiên.
- `prices[dish]` lại không dùng `get`: món không có giá là dữ liệu sai, báo lỗi
  tốt hơn là âm thầm tính 0 đồng.
- `set(orders)` bỏ món trùng, `len` đếm phần còn lại.

## Cùng làm (We Do): `we_do_attendance.py`

Yêu cầu: có dict sinh viên theo mã, và list mã đã quét thẻ (có người quét hai
lần). In số người có mặt và tên những người vắng.

Điền các chỗ trống. Gợi ý: `set(students)` cho tập các **khóa** của dict; nhìn
lại ba phép toán ở mục 3 xem phép nào cho "có ở đây mà không có ở kia".

```python
students = {
    "SV01": ("Lan", 2005),
    "SV02": ("Minh", 2004),
    "SV03": ("Hoa", 2005),
}
checked_in = ["SV03", "SV01", "SV03"]

absent = ____
print("Số người có mặt:", ____)
for student_id in absent:
    ____ = students[student_id]
    print(f"Vắng: {name} ({year})")
```

Đáp án (`we_do_attendance.py`):

```python
students = {
    "SV01": ("Lan", 2005),
    "SV02": ("Minh", 2004),
    "SV03": ("Hoa", 2005),
}
checked_in = ["SV03", "SV01", "SV03"]

absent = set(students) - set(checked_in)
print("Số người có mặt:", len(set(checked_in)))
for student_id in absent:
    name, year = students[student_id]
    print(f"Vắng: {name} ({year})")
```

Kết quả:

```text
Số người có mặt: 2
Vắng: Minh (2004)
```

`len(checked_in)` sẽ cho 3 vì `SV03` quét hai lần; đổi sang set mới đếm đúng số
người. Nếu có nhiều người vắng, thứ tự in ra không cố định vì `absent` là set.

## Tự làm (You Do)

1. **`you_do_1_swap.py`** — cho `point = (3, 8)`. Tách thành `x`, `y`, rồi in
   tuple mới có hai giá trị đổi chỗ. Kết quả: `(8, 3)`.
2. **`you_do_2_stock.py`** — cho `stock = {"bút": 10, "vở": 5}`. Bán 3 cây bút,
   nhập mới 20 cục tẩy, xóa `"vở"`, rồi in dict. In tiếp số lượng `"thước"`,
   không có thì là `0`. Kết quả: `{'bút': 7, 'tẩy': 20}`, `0`.
3. **`you_do_3_hobbies.py`** — cho `lan = {"đọc sách", "bơi", "vẽ"}` và
   `minh = {"bơi", "cờ vua"}`. In số sở thích chung, số sở thích khác nhau của
   cả hai người, và `"vẽ" in minh`. Kết quả: `1`, `4`, `False`.
4. **`you_do_4_min_max.py`** — viết `min_max(numbers)` trả về tuple (nhỏ nhất,
   lớn nhất) bằng một vòng lặp, không dùng `min()` hay `max()`. Tách kết quả
   với `[4, 9, 2, 7]` rồi in. Kết quả: `Nhỏ nhất: 2, lớn nhất: 9`. Bài này dùng
   hàm ở bài 012.

# Lỗi hay gặp

## 1. Đọc khóa không có trong dict

Sai (`broken_missing_key.py`):

```python
prices = {"phở": 45000, "bún": 40000}
print(prices["cơm"])
```

Lỗi thật:

```text
KeyError: 'cơm'
```

Vì sao: dict không có khóa `"cơm"`, và thông báo ghi lại đúng khóa đó. Cách
sửa: kiểm tra `if "cơm" in prices:` trước, hoặc dùng `prices.get("cơm", 0)`
nếu có giá trị thay thế hợp lý.

## 2. Sửa phần tử của tuple

Sai (`broken_tuple_assign.py`):

```python
point = (3, 5)
point[0] = 4
```

Lỗi thật:

```text
TypeError: 'tuple' object does not support item assignment
```

Vì sao: tuple không sửa được sau khi tạo. Cách sửa: tạo tuple mới rồi gán lại,
`point = (4, point[1])`. Nếu phải sửa thường xuyên thì nên dùng list.

## 3. Tạo set rỗng bằng `{}`

Sai (`broken_empty_set.py`):

```python
seen = {}
seen.add("Lan")
```

Lỗi thật:

```text
AttributeError: 'dict' object has no attribute 'add'
```

Vì sao: `{}` là dict rỗng. Dict có trước và đã dùng cách viết này. Cách sửa:
`seen = set()`.

## 4. Dùng list làm khóa

Sai (`broken_list_key.py`):

```python
seats = {}
seats[["A", 5]] = "Lan"
```

Lỗi thật:

```text
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

Vì sao: dict tìm chỗ của khóa dựa vào nội dung khóa. List có thể đổi nội dung
sau đó, nên Python không cho làm khóa. "Unhashable" là cách Python gọi những
giá trị không dùng làm khóa được. Cách sửa: dùng tuple, `seats[("A", 5)] = "Lan"`.

# Tóm tắt

- Tuple `(a, b)` là nhóm cố định, không sửa được; tách bằng `x, y = pair`.
- Dict tra giá trị theo khóa; `d[k]` báo `KeyError` khi thiếu khóa, còn
  `d.get(k, mặc_định)` thì không. Duyệt cặp bằng `d.items()`.
- Mẫu đếm: `counts[x] = counts.get(x, 0) + 1`.
- Set giữ mỗi giá trị một lần, không có thứ tự; `&`, `|`, `-` so hai nhóm.
- `{}` là dict rỗng, `set()` là set rỗng.

Bài tiếp theo: `014-scope-and-lambda` — tên biến sống ở đâu và cách đưa một hàm
vào hàm khác.
