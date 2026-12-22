---
title: "Comprehension: tạo danh sách, dict và set trong một biểu thức"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L1-junior/013-tuples-dicts-sets
  - tracks/python/core/L1-junior/028-inheritance
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/datastructures.html
  - https://docs.python.org/3/reference/expressions.html#displays-for-lists-sets-and-dictionaries
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi một vòng lặp "tạo danh sách rỗng rồi `append`" thành comprehension, và đổi ngược lại.
2. Viết list, dict và set comprehension có điều kiện lọc.
3. Phân biệt `if` lọc phần tử với `if ... else` chọn giá trị.
4. Quyết định khi nào vòng `for` thường dễ đọc hơn.

# Giải thích

Bài 013 đã dùng `list`, `dict`, `set`. Phần lớn code tạo ra chúng có chung một khuôn: danh sách rỗng, vòng lặp, điều kiện, `append`.
**Comprehension** viết khuôn đó thành một biểu thức.

## Từ vòng lặp sang comprehension

```text
result = []
for order in orders:            [ order["total"]          <- giá trị giữ lại
    if order["paid"]:             for order in orders     <- lặp qua đâu
        result.append(...)        if order["paid"] ]      <- giữ phần tử nào
```

Đọc theo thứ tự: "lấy `total`, với mỗi đơn trong `orders`, nếu đơn đã trả tiền". Ba phần này có mặt trong cả hai cách viết. Khác biệt là
comprehension nói **kết quả là gì**, còn vòng lặp mô tả từng bước tạo ra nó.

## Bốn dạng

| Viết | Tạo ra |
|---|---|
| `[x for ...]` | list |
| `{x for ...}` | set |
| `{k: v for ...}` | dict |
| `(x for ...)` | generator, bài 031 |

## Hai loại `if`

- `if` ở **cuối** lọc bỏ phần tử, và không có `else`.
- `a if điều_kiện else b` ở **đầu** chọn giá trị, và không bỏ phần tử nào.

# Ví dụ

## Ví dụ mẫu (I Do): đơn hàng

```python
orders = [
    {"customer": "Lan", "total": 120, "paid": True},
    {"customer": "Minh", "total": 80, "paid": False},
    {"customer": "Lan", "total": 45, "paid": True},
    {"customer": "Hoa", "total": 200, "paid": True},
]

paid_totals = []
for order in orders:
    if order["paid"]:
        paid_totals.append(order["total"])
print("loop:         ", paid_totals)

print("comprehension:", [order["total"] for order in orders if order["paid"]])
print("set:          ", sorted({order["customer"] for order in orders}))

prices = {"tea": 30, "coffee": 45, "cake": 60}
print("dict:         ", {name: price * 2 for name, price in prices.items() if price < 50})
```

Kết quả của `demo.py`:

```
loop:          [120, 45, 200]
comprehension: [120, 45, 200]
set:           ['Hoa', 'Lan', 'Minh']
dict:          {'tea': 60, 'coffee': 90}
```

- Hai dòng đầu giống nhau: comprehension chỉ là cách viết khác của vòng lặp.
- Set bỏ khách trùng. Set không có thứ tự, nên ta `sorted` trước khi in.
- Dict comprehension đi qua `.items()` để có cả tên lẫn giá.

## Hai vòng `for`, và `if ... else`

```python
rows = [[1, 2, 3], [4, 5, 6]]

print("flatten:  ", [value for row in rows for value in row])
print("transpose:", [[row[i] for row in rows] for i in range(3)])
print("label:    ", ["even" if value % 2 == 0 else "odd" for value in rows[0]])
```

Kết quả của `nested.py`:

```
flatten:   [1, 2, 3, 4, 5, 6]
transpose: [[1, 4], [2, 5], [3, 6]]
label:     ['odd', 'even', 'odd']
```

Trong dòng `flatten`, hai `for` đứng theo **đúng thứ tự** như khi viết vòng lặp lồng nhau: vòng ngoài trước. Dòng `transpose` thì khác: đó là
một comprehension nằm **bên trong** một comprehension khác.

Hai `for` là mức tối đa còn dễ đọc. Cần ba vòng, hoặc vừa lồng vừa lọc phức tạp, thì viết vòng lặp thường hoặc tách thành hàm.

## Cùng làm (We Do): làm sạch email

Bỏ khoảng trắng, đổi sang chữ thường, bỏ email rỗng và email trùng. Điền chỗ trống:

```python
unique = ____ email.____ for email in emails ____ ____
```

Gợi ý: kiểu nào tự bỏ phần tử trùng? Chuỗi chỉ có khoảng trắng có được coi là rỗng không?

Đáp án (`we_do.py`):

```python
emails = [" Lan@Example.com", "minh@example.com ", "", "LAN@example.com"]

unique = {email.strip().lower() for email in emails if email.strip()}
print(sorted(unique))
```

```
['lan@example.com', 'minh@example.com']
```

## Tự làm (You Do)

Viết các hàm rồi so với `you_do.py`; `test_you_do.py` kiểm tra chúng.

1. `long_words(text, minimum)`: các từ dài từ `minimum` ký tự trở lên.
2. `index_by_id(users)`: đổi danh sách người dùng thành `dict` tra theo `id`.
3. `common_tags(posts)`: các nhãn xuất hiện ở ít nhất hai bài viết. Một bài ghi trùng nhãn thì chỉ tính một lần.

```python
"""Solutions for the exercises."""


def long_words(text, minimum):
    return [word for word in text.split() if len(word) >= minimum]


def index_by_id(users):
    return {user["id"]: user for user in users}


def common_tags(posts):
    """Tags used by at least two posts."""
    tags = [tag for post in posts for tag in set(post["tags"])]
    return {tag for tag in tags if tags.count(tag) >= 2}
```

Ở bài 3, `tags.count(tag)` duyệt cả danh sách cho từng nhãn, tức O(n²). Dữ liệu lớn thì dùng `collections.Counter`.

# Lỗi hay gặp

`misconceptions.py` chạy cả bốn trường hợp:

```python
print("else without position:")
try:
    compile("[n for n in range(5) if n % 2 else 0]", "example", "exec")
except SyntaxError as error:
    print("  SyntaxError:", error.msg)

rows = [[1, 2], [3, 4]]
print("wrong order of for:")
try:
    print([value for value in row for row in rows])
except NameError as error:
    print("  NameError:", error)

users = [{"name": "Lan", "city": "Huế"}, {"name": "Lan", "city": "Đà Nẵng"}]
print("duplicate keys:", {user["name"]: user["city"] for user in users})

names = ["Lan", "Minh"]
print("side effect:", [print(" ", name) for name in names])
```

```
else without position:
  SyntaxError: invalid syntax
wrong order of for:
  NameError: name 'row' is not defined
duplicate keys: {'Lan': 'Đà Nẵng'}
  Lan
  Minh
side effect: [None, None]
```

1. **Viết `else` ở phần lọc.** `if` cuối chỉ trả lời giữ hay bỏ. Muốn thay giá trị thì đưa lên đầu: `[n if n % 2 else 0 for n in range(5)]`.
2. **Đảo thứ tự hai `for`.** Vòng nào tạo ra biến thì phải đứng trước vòng dùng biến đó: `for row in rows for value in row`.
3. **Khóa trùng trong dict.** Giá trị sau ghi đè giá trị trước mà không báo gì. Kiểm tra khóa có duy nhất không trước khi dùng.
4. **Dùng comprehension để gọi `print`.** Nó tạo ra một danh sách `None` vô ích. Chỉ cần tác dụng phụ thì dùng `for`.

# Tóm tắt

- Comprehension gồm: giá trị giữ lại, lặp qua đâu, giữ phần tử nào.
- Ngoặc vuông cho list; ngoặc nhọn cho set, thêm `k: v` thì thành dict.
- `if` cuối để lọc, `if ... else` đầu để chọn giá trị.
- Quá hai vòng `for`, hoặc cần tác dụng phụ, thì dùng vòng lặp thường.

Bài tiếp theo: `031-iterators-generators`, xử lý từng phần tử mà không tạo cả danh sách.
