---
title: "Khớp mẫu với match-case"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/007-conditionals
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/controlflow.html#match-statements  # match, case, case _, gộp mẫu bằng |, guard, mẫu tuple
  - https://docs.python.org/3/reference/compound_stmts.html#the-match-statement  # ngữ pháp match-case
  - https://peps.python.org/pep-0634/  # PEP 634 Structural Pattern Matching
  - https://docs.python.org/3/whatsnew/3.10.html  # tính năng mới từ Python 3.10
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 8 Control flow (pp. 90–102); bản 2010 có if/elif, chưa có match
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 2 Flow Control (pp. 31–58); bản 2015 có if/elif, chưa có match
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết câu lệnh `match` với các nhánh `case` để chọn một nhánh theo giá trị.
- Dùng `case _:` làm nhánh mặc định, gộp nhiều giá trị bằng `|`, và thêm
  điều kiện `if` (guard) cho `case`.
- Khớp một cặp giá trị (tuple) bằng mẫu `(0, 0)` và biến giữ phần còn lại.
- Biết `match-case` cần Python 3.10 trở lên và sửa lỗi cú pháp, thụt lề, tên
  biến trong `case`.

# Giải thích

Bài 007 dạy `if/elif/else`: so sánh cùng một giá trị với nhiều hằng số làm
chuỗi `elif` dài, khó đọc. **`match`** chọn nhánh theo **mẫu** (pattern) của
một giá trị. Nó có từ **Python 3.10** (PEP 634); máy khóa học dùng Python
3.14.4 nên chạy được, máy cài 3.9 hoặc cũ hơn báo `SyntaxError`. Hãy dùng
`match` thay chuỗi `elif` dài và giữ `if` cho điều kiện phức tạp.

## 1. `match` chọn nhánh đầu tiên khớp

Cú pháp: `match <giá trị>:` rồi các dòng `case <mẫu>:` thụt vào 4 dấu cách.
Python so **bằng nhau** giữa giá trị và từng mẫu, chạy khối lệnh của mẫu khớp
đầu tiên rồi **dừng**; không cần `break` như một số ngôn ngữ khác. Không mẫu
nào khớp thì không nhánh nào chạy.

```python
choice = "2"
match choice:
    case "1":
        print("Phở bò")
    case "2":
        print("Bún chả")
```

Kết quả: `Bún chả`. Chú ý `input()` trả về chuỗi (bài 006), nên phải viết
`case "2":` với dấu nháy. Viết `case 2:` không khớp chuỗi `"2"`, vì `"2"` và
`2` khác kiểu.

## 2. `case _:` mặc định và gộp mẫu bằng `|`

`case _:` là **mẫu đại diện** (wildcard), luôn khớp. Nó thay cho `else:` của
`if`, nên đặt cuối cùng.

Dấu `|` gộp nhiều giá trị vào một `case`, giống "hoặc":

```python
case "start" | "begin":
    print("Bắt đầu")
```

Một `case` gộp sẽ khớp nếu giá trị bằng bất kỳ mẫu nào trong dãy.

## 3. Guard: thêm điều kiện cho `case`

Sau mẫu có thể viết `if <điều kiện>`, gọi là **guard**. Nhánh chỉ chạy khi
mẫu khớp **và** điều kiện đúng; ví dụ `case s if s >= 6:` với `s` giữ giá trị
đang xét. Mẫu khớp mà điều kiện sai thì Python thử `case` kế tiếp.

## 4. Khớp cặp giá trị (tuple)

**Tuple** là nhóm giá trị có thứ tự trong ngoặc đơn, ví dụ `(0, 0)` hay
`(x, y)`. Với `point = (5, 0)`, mẫu `case (0, 0):` khớp khi cả hai vị trí bằng
0; `case (x, 0):` khớp vì vị trí hai bằng 0 và gán `x = 5`. Tên biến trong
mẫu **nhận** giá trị tương ứng. Tên đứng một mình như `case other:` cũng
luôn khớp và chặn mọi `case` đặt sau.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Khi
chạy `run.sh`, dữ liệu được truyền sẵn nên dấu nhắc không tự xuống dòng; kết
quả dưới đây ghi như lúc bạn gõ trực tiếp.

## Ví dụ mẫu (I Do): `match_menu.py`

```python
choice = input("Chọn món (1-3): ")
match choice:
    case "1":
        print("Phở bò")
    case "2":
        print("Bún chả")
    case "3":
        print("Cơm tấm")
    case _:
        print("Món không có trong thực đơn")
```

Chạy thật (gõ `1`):

```text
Chọn món (1-3): 1
Phở bò
```

Vì sao viết thế này?

- `input()` trả chuỗi nên mẫu phải có dấu nháy: `"1"`; `case 1:` không khớp.
- `match choice:` ở cột 0; `case` thụt 4 dấu cách; lệnh trong `case` thêm 4.
- Chỉ nhánh khớp đầu tiên chạy rồi dừng, không cần `break`.
- `case _:` bắt lựa chọn khác; gõ `9` in `Món không có trong thực đơn`.

## Cùng làm (We Do): `we_do_traffic.py`

Yêu cầu: hỏi màu đèn: `đỏ` → `Dừng lại`, `vàng` → `Đi chậm`, `xanh` → `Đi
tiếp`, màu khác → `Màu không hợp lệ`. Với `đỏ`, kết quả cần đạt: `Dừng lại`.
Gợi ý: `match color:`, mỗi màu một `case` chuỗi, cuối cùng `case _:`. Tự
viết trước khi xem đáp án.

Đáp án (`we_do_traffic.py`):

```python
color = input("Màu đèn: ")
match color:
    case "đỏ":
        print("Dừng lại")
    case "vàng":
        print("Đi chậm")
    case "xanh":
        print("Đi tiếp")
    case _:
        print("Màu không hợp lệ")
```

Kết quả (gõ `đỏ`):

```text
Màu đèn: đỏ
Dừng lại
```

`case` so khớp đúng từng ký tự, nên `đỏ` khác `Đỏ`. Gõ `tím` để thấy
`case _:` chạy.

## Tự làm (You Do)

1. **`you_do_1_season.py`** — hỏi tháng (chuỗi số `1`–`12`), in mùa: `3`,
   `4`, `5` → `Xuân`; `6`, `7`, `8` → `Hạ`; `9`, `10`, `11` → `Thu`; `12`,
   `1`, `2` → `Đông`; còn lại → `Tháng không hợp lệ`. Dùng `|` để gộp mẫu.
   Với `4` → `Xuân`; `12` → `Đông`; `0` → `Tháng không hợp lệ`.

2. **`you_do_2_grade_match.py`** — hỏi điểm (số nguyên), dùng guard: từ 8
   trở lên → `Giỏi`, từ 6 trở lên → `Khá`, còn lại → `Cần cố gắng`. Với `9`
   → `Giỏi`; `7` → `Khá`; `4` → `Cần cố gắng`.

3. **`you_do_3_command.py`** — hỏi lệnh: `start` hoặc `begin` → `Bắt đầu`;
   `stop` hoặc `end` → `Dừng`; `help` → `Trợ giúp`; còn lại → `Lệnh lạ`.
   Với `begin` → `Bắt đầu`; `end` → `Dừng`; `help` → `Trợ giúp`; `xyz` →
   `Lệnh lạ`.

4. **`you_do_4_point.py`** — hỏi hai số nguyên `x`, `y` rồi khớp tuple
   `(x, y)`: `(0, 0)` → `Gốc tọa độ`; `(x, 0)` → `Trên trục x`; `(0, y)` →
   `Trên trục y`; còn lại → `Điểm khác`. Với `0 0` → `Gốc tọa độ`; `5 0` →
   `Trên trục x`; `0 3` → `Trên trục y`; `2 4` → `Điểm khác`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.py` trong `code/`; `run.sh` kiểm tra chúng
báo đúng thông báo.

## 1. Quên dấu hai chấm sau `match`

Sai (`broken_missing_colon.py`):

```python
choice = input("Chọn: ")
match choice
    case "1":
        print("Một")
    case _:
        print("Khác")
```

Lỗi thật:

```text
SyntaxError: expected ':'
```

Vì sao: dòng `match` phải kết thúc bằng `:`. Cách sửa: `match choice:`.

## 2. Quên thụt lề khối lệnh sau `case`

Sai (`broken_case_indent.py`):

```python
choice = input("Chọn: ")
match choice:
    case "1":
    print("Một")
    case _:
        print("Khác")
```

Lỗi thật:

```text
IndentationError: expected an indented block after 'case' statement on line 3
```

Vì sao: lệnh trong `case` phải thụt sâu hơn dòng `case`. Cách sửa: thêm 4 dấu
cách trước `print("Một")`.

## 3. Dùng tên biến làm mẫu trước các `case` khác

Sai (`broken_capture.py`):

```python
choice = input("Chọn: ")
match choice:
    case other:
        print("Đã chọn:", other)
    case "1":
        print("Một")
```

Lỗi thật:

```text
SyntaxError: name capture 'other' makes remaining patterns unreachable
```

Vì sao: `case other:` không so sánh với biến `other`; nó nhận giá trị (gán
`choice` cho `other`) và luôn khớp, nên mọi `case` sau không tới được. Muốn
so chuỗi `"1"`, đặt `case "1":` trước; nhánh mặc định dùng `case _:` ở cuối.

# Tóm tắt

- `match-case` (Python 3.10 trở lên) chạy nhánh khớp đầu tiên rồi dừng; không
  cần `break`.
- `case _:` là nhánh mặc định; `|` gộp nhiều mẫu trong một `case`.
- Guard `if` thêm điều kiện cho `case`: chỉ chạy khi mẫu khớp và điều kiện
  đúng.
- Tuple `(a, b)` khớp theo vị trí; tên trong mẫu nhận giá trị. Tên đứng một
  mình như `case other:` luôn khớp và chặn các nhánh sau.
- `input()` trả chuỗi nên viết `case "1":`, không phải `case 1:`. Lỗi hay gặp:
  thiếu `:`, thiếu thụt lề, nhầm mẫu nhận giá trị.

Bài tiếp theo: `009-loops` — lặp lại công việc với `while`, `for`, `break`,
`continue`.
