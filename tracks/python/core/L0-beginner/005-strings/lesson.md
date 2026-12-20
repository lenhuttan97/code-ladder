---
title: "Chuỗi: cắt, nối, định dạng và so sánh"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/003-data-types
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/introduction.html#strings  # chuỗi, chỉ số, cắt chuỗi, nối, bất biến
  - https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str  # phương thức str: lower, in
  - https://docs.python.org/3/reference/lexical_analysis.html#f-strings  # f-string, dấu ngoặc nhọn
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 6 Strings, basic string operations, indexing/slicing, formatting (pp. 63–80)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 6 Manipulating Strings, indexing/slicing, in, lower/upper (pp. 123–131)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đếm ký tự bằng `len()` và lấy từng ký tự hoặc một đoạn bằng chỉ số, chỉ
  số âm và cắt chuỗi `[a:b]`.
- Nối chuỗi bằng `+`, lặp chuỗi bằng `*`, và so sánh chuỗi có phân biệt hoa
  thường.
- Viết f-string `f"...{biểu thức}..."` để chèn giá trị và phép tính vào
  chuỗi.
- Giải thích vì sao chuỗi không sửa tại chỗ được và sửa lỗi `IndexError`,
  `TypeError`.

# Giải thích

Bài 003 dạy bốn kiểu dữ liệu, trong đó `str` là chuỗi ký tự và có thể nối
bằng `+`. Bài 005 đi sâu vào chuỗi: lấy từng phần, ghép, định dạng và so
sánh. Chuỗi xuất hiện ở mọi chương trình vì `input()` (bài 006) luôn trả về
chuỗi, nên cần xử lý chuỗi thành thạo trước.

## 1. Chuỗi là dãy ký tự

Chuỗi gồm các ký tự xếp liên tiếp; mỗi ký tự có một **vị trí** (index), đếm
từ `0`. Với `name = "Lan"`, ký tự `L` ở vị trí 0, `a` ở vị trí 1, `n` ở vị
trí 2. Vị trí âm đếm từ cuối: `-1` là ký tự cuối, `-2` là ký tự kế cuối.
`len(name)` cho số ký tự (ở đây là 3).

Lấy một ký tự: `name[0]` cho `"L"`, `name[-1]` cho `"n"`. Lấy một **đoạn**
(slice) bằng `name[a:b]`: lấy từ vị trí `a` đến **trước** vị trí `b`.
`name[0:2]` cho `"La"`, còn `name[:3]` lấy từ đầu đến hết vị trí 2 (cả ba ký
tự). Nếu `b` vượt quá cuối chuỗi, Python chỉ lấy đến hết chuỗi; còn chỉ số
vượt quá cuối khi lấy **một ký tự** sẽ báo `IndexError`.

## 2. Nối, lặp và so sánh

- `+` nối hai chuỗi: `"Hà" + " Nội"` cho `"Hà Nội"`.
- `*` lặp chuỗi: `"ha" * 3` cho `"hahaha"`.
- `==` và `!=` so sánh nội dung, **có phân biệt hoa thường**:
  `"Lan" == "lan"` là `False`. Muốn so không phân biệt hoa thường, đổi cả hai
  về chữ thường bằng `.lower()`: `"Lan".lower()` cho `"lan"`.
- `in` kiểm tra một chuỗi con có nằm trong chuỗi khác không:
  `"2026" in "Python2026"` là `True`. Toán tử `in` cũng phân biệt hoa
  thường.

Các phương thức như `.lower()` được gọi bằng dấu chấm sau giá trị chuỗi;
chúng trả về **chuỗi mới**, không sửa chuỗi cũ.

## 3. Định dạng bằng f-string

**f-string** là chuỗi có chữ `f` ngay trước dấu nháy: `f"Xin chào {name}"`.
Bên trong cặp ngoặc nhọn `{}`, Python tính biểu thức rồi chèn kết quả vào
chuỗi. Ví dụ `f"{name} có {len(name)} ký tự."` chèn giá trị biến và kết quả
`len()`. f-string tiện hơn ghép bằng `+` vì không cần gọi `str()` cho số,
và nhìn rõ chỗ nào là giá trị động. Nhớ đủ cả `{` và `}`; thiếu `}` là lỗi
cú pháp.

## 4. Chuỗi bất biến

**Bất biến** (immutable) nghĩa là sau khi tạo, nội dung chuỗi không đổi được.
`name[0] = "T"` báo `TypeError`. Muốn đổi, tạo chuỗi mới rồi gán lại cho
biến: `name = "T" + name[1:]` cho `"Tan"`. Phần `name[1:]` là slice từ vị trí
1 đến hết.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `strings_demo.py`

```python
name = "Lan"
greeting = "Xin chào"
message = greeting + ", " + name + "!"
print(message)
print("Tên dài", len(name), "ký tự")
print("Chữ đầu:", name[0])
print("Chữ cuối:", name[-1])
print("Ba chữ đầu:", name[:3])
print("Lặp:", "ha" * 3)
print(f"{name} có {len(name)} ký tự.")
```

Kết quả:

```text
Xin chào, Lan!
Tên dài 3 ký tự
Chữ đầu: L
Chữ cuối: n
Ba chữ đầu: Lan
Lặp: hahaha
Lan có 3 ký tự.
```

Vì sao viết thế này?

- `greeting + ", " + name + "!"` nối bốn chuỗi; dấu phẩy và dấu chấm than là
  chuỗi riêng nên phải đặt trong nháy.
- `len(name)` trả số 3; `print()` tự chèn dấu cách nhờ các dấu phẩy.
- `name[0]` lấy ký tự đầu, `name[-1]` lấy ký tự cuối, `name[:3]` lấy ba ký
  tự đầu vì chỉ số kết thúc `3` không được tính.
- Dòng cuối dùng f-string để chèn cả biến `name` và kết quả `len(name)` mà
  không cần nối bằng `+`.

## Cùng làm (We Do): `we_do_id_card.py`

Yêu cầu: cho mã thẻ `code = "AB-2026-07"`, tên `name = "Minh"`, năm sinh
`birth_year = 2006`. Hãy in mã thẻ, hai ký tự cuối của mã, bốn chữ số năm
trong mã, rồi câu chào kèm tuổi năm 2026. Kết quả cần đạt:

```text
Mã thẻ: AB-2026-07
Nhà: 07
Năm: 2026
Chào Minh, năm 2026 bạn 20 tuổi.
```

Gợi ý: hai ký tự cuối dùng chỉ số âm `code[-2:]`; bốn chữ số năm dùng
`code[3:7]`; câu chào dùng f-string với `{2026 - birth_year}`. Hãy tự viết
vào file trước khi xem đáp án.

Đáp án (`we_do_id_card.py`):

```python
code = "AB-2026-07"
name = "Minh"
birth_year = 2006
print("Mã thẻ:", code)
print("Nhà:", code[-2:])
print("Năm:", code[3:7])
print(f"Chào {name}, năm 2026 bạn {2026 - birth_year} tuổi.")
```

Kết quả:

```text
Mã thẻ: AB-2026-07
Nhà: 07
Năm: 2026
Chào Minh, năm 2026 bạn 20 tuổi.
```

Điểm cần nhớ: `code[-2:]` nghĩa là từ ký tự áp cuối đến hết chuỗi.
`code[3:7]` bắt đầu ở vị trí 3 (`2`) và dừng trước vị trí 7, nên lấy đúng
`2026`. Trong f-string, `{}` có thể chứa cả phép tính.

## Tự làm (You Do)

1. **`you_do_1_slice.py`** — với `word = "Python"`, in ký tự đầu, ký tự
   cuối, ba ký tự đầu và độ dài, mỗi thứ một dòng. Kết quả mong đợi:
   `P`, `n`, `Pyt`, `6` (bốn dòng).

2. **`you_do_2_concat.py`** — với `first = "Hà"`, `last = "Nội"`, in
   `Hà Nội` bằng cách nối chuỗi có dấu cách ở giữa, rồi in `AbAbAb` bằng `*`.
   Kết quả mong đợi: `Hà Nội` rồi `AbAbAb`.

3. **`you_do_3_fstring.py`** — với `name = "An"`, `price = 50000`, dùng
   f-string in `An mua 2 món hết 100000 đồng.` (tính `price * 2` ngay trong
   `{}`).

4. **`you_do_4_compare.py`** — với `password = "Python2026"`, in kết quả của
   `password == "python2026"`, `password.lower() == "python2026"`,
   `"2026" in password`, `"Java" in password`. Kết quả mong đợi: `False`,
   `True`, `True`, `False` (bốn dòng).

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Lấy chỉ số vượt quá cuối chuỗi

Sai (`broken_index.py`):

```python
word = "Python"
print(word[10])
```

Lỗi thật:

```text
IndexError: string index out of range
```

Vì sao: `"Python"` dài 6 ký tự nên chỉ số hợp lệ từ `0` đến `5` (hoặc `-1`
đến `-6`); vị trí 10 không tồn tại. Cách sửa: dùng chỉ số trong phạm vi, ví
dụ `word[5]` cho `"n"` hoặc `word[-1]`.

## 2. Sửa ký tự của chuỗi tại chỗ

Sai (`broken_immutable.py`):

```python
name = "Lan"
name[0] = "T"
print(name)
```

Lỗi thật:

```text
TypeError: 'str' object does not support item assignment
```

Vì sao: chuỗi bất biến, không gán được vào một ký tự. Cách sửa: tạo chuỗi
mới, `name = "T" + name[1:]`, rồi mới in.

## 3. Quên dấu ngoặc nhọn trong f-string

Sai (`broken_fstring_brace.py`):

```python
name = "Lan"
print(f"Chào {name")
```

Lỗi thật:

```text
SyntaxError: f-string: expecting '}'
```

Vì sao: mở `{` để chèn biểu thức nhưng quên `}` đóng. Cách sửa: thêm `}` sau
`name`: `print(f"Chào {name}")`.

# Tóm tắt

- Chuỗi là dãy ký tự đánh chỉ số từ 0; chỉ số âm đếm từ cuối. `len(s)` cho
  số ký tự; `s[a:b]` lấy từ `a` đến trước `b`.
- `+` nối chuỗi, `*` lặp chuỗi; `==`, `!=`, `in` so sánh có phân biệt hoa
  thường; `.lower()` trả chuỗi chữ thường mới.
- f-string `f"...{biểu thức}..."` tính biểu thức rồi chèn vào chuỗi; cần đủ
  cặp `{}`.
- Chuỗi bất biến: không gán vào ký tự; muốn đổi thì tạo chuỗi mới. Lỗi hay
  gặp: `IndexError`, `TypeError`, thiếu `}` trong f-string.

Bài tiếp theo: `006-input-and-cast` — đọc dữ liệu người dùng nhập bằng
`input()` và ép kiểu từ chuỗi sang số.
