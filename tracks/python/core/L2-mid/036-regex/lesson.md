---
title: "Biểu thức chính quy: mô tả hình dạng của chuỗi"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L0-beginner/005-strings
  - tracks/python/core/L1-junior/019-file-io
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/howto/regex.html
  - https://docs.python.org/3/library/re.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc và viết mẫu có lớp ký tự, số lần lặp và nhóm.
2. Chọn đúng giữa `search`, `fullmatch`, `findall`, `sub`.
3. Trích dữ liệu bằng nhóm có tên và xử lý trường hợp không khớp.
4. Nói được khi nào phương thức chuỗi là đủ, và khi nào cần một parser thật.

# Giải thích

Bài 005 tìm chuỗi bằng `in`, `split`, `replace`. Các phương thức đó tìm **nội dung cố định**. Còn câu hỏi "có mã đơn nào dạng `DH-` rồi tới vài chữ số không?" là về **hình
dạng**. **Biểu thức chính quy** (regular expression, regex) là ngôn ngữ nhỏ để mô tả hình dạng đó.

## Bảng ký hiệu tối thiểu

| Viết | Khớp với |
|---|---|
| `\d` `\w` `\s` | chữ số; chữ cái, số hoặc `_`; khoảng trắng |
| `.` | bất kỳ ký tự nào, trừ xuống dòng |
| `[abc]` `[^abc]` | một trong các ký tự này; ký tự khác các ký tự này |
| `+` `*` `?` | một lần trở lên; không lần nào trở lên; có hoặc không |
| `{4}` `{2,5}` | đúng 4 lần; từ 2 tới 5 lần |
| `(...)` | nhóm, để lấy ra riêng |
| `a\|b` | a hoặc b |
| `\b` | ranh giới của từ |

Luôn viết mẫu bằng **raw string** `r"..."`, để dấu `\` tới được `re` nguyên vẹn.

## Bốn hàm

| Hàm | Trả lời |
|---|---|
| `re.search` | có ở **đâu đó** không? Trả về `Match` hoặc `None` |
| `re.fullmatch` | **cả chuỗi** có đúng dạng này không? |
| `re.findall` | mọi chỗ khớp, dạng danh sách |
| `re.sub` | thay mọi chỗ khớp |

Kiểm tra dữ liệu nhập thì dùng `fullmatch`; tìm trong văn bản thì dùng `search` hoặc `findall`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Mã đơn và ngày

```python
import re

text = "Đơn DH-1024 giao 2026-03-01, đơn DH-7 giao 2026-04-15."

print(re.search(r"DH-\d+", text).group())
print(re.findall(r"DH-\d+", text))
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})", text))
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", text))
```

Kết quả của `demo.py`:

```
DH-1024
['DH-1024', 'DH-7']
[('2026', '03', '01'), ('2026', '04', '15')]
Đơn DH-1024 giao 01/03/2026, đơn DH-7 giao 15/04/2026.
```

- `DH-\d+`: chữ `DH-` cố định, rồi một chữ số trở lên.
- Có nhóm thì `findall` trả về **các nhóm** thay vì cả đoạn khớp.
- Trong `sub`, `\3` là nhóm thứ ba, nên ngày được đổi từ năm-tháng-ngày sang ngày/tháng/năm.

### Nhóm có tên, mẫu có chú thích

Mẫu dài rất khó đọc lại. `named_groups.py` dùng `re.VERBOSE` để xuống dòng và viết chú thích, và `(?P<tên>...)` để đặt tên nhóm:

```python
import re

LOG_LINE = re.compile(
    r"""
    (?P<time>\d{2}:\d{2}:\d{2})   # 08:15:02
    \s+
    (?P<level>INFO|WARN|ERROR)
    \s+
    (?P<message>.+)
    """,
    re.VERBOSE,
)

for line in ("08:15:02 ERROR cannot connect", "not a log line"):
    match = LOG_LINE.fullmatch(line)
    print(match.groupdict() if match else f"skip: {line!r}")
```

```
{'time': '08:15:02', 'level': 'ERROR', 'message': 'cannot connect'}
skip: 'not a log line'
```

`re.compile` giữ mẫu thành một đối tượng có tên. Luôn kiểm tra `match` trước khi dùng, vì dữ liệu thật thế nào cũng có dòng sai dạng.

### Tham lam và lười

```python
import re

html = "<b>một</b> và <b>hai</b>"
print("greedy:", re.findall(r"<b>(.*)</b>", html))
print("lazy:  ", re.findall(r"<b>(.*?)</b>", html))
print("class: ", re.findall(r"<b>([^<]*)</b>", html))
```

Kết quả của `greedy.py`:

```
greedy: ['một</b> và <b>hai']
lazy:   ['một', 'hai']
class:  ['một', 'hai']
```

`*` và `+` mặc định lấy **nhiều nhất có thể**, nên dòng đầu nuốt từ thẻ đầu tới thẻ cuối. Thêm `?` thì lấy ít nhất có thể. Cách thứ ba, "mọi ký tự trừ `<`", nói rõ ý định nhất.
Để đọc HTML thật thì dùng thư viện đọc HTML, không dùng regex.

## Cùng làm (We Do): số điện thoại

Số hợp lệ bắt đầu bằng 0 và có đúng 10 chữ số:

```python
PHONE = re.compile(r"____")

def is_phone(text):
    return PHONE.____(text) is not None
```

Gợi ý: sau số 0 còn mấy chữ số? Hàm nào từ chối `"0901234567x"`?

Đáp án (`we_do.py`):

```python
import re

PHONE = re.compile(r"0\d{9}")


def is_phone(text):
    return PHONE.fullmatch(text) is not None


print([is_phone(text) for text in ("0901234567", "090123456", "0901234567x", "1901234567")])
```

```
[True, False, False, False]
```

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `hashtags(text)`: lấy các nhãn sau dấu `#`, không kèm dấu `#`.
2. `mask_cards(text)`: che số thẻ 16 chữ số, chừa 4 số cuối. Số thẻ có thể viết liền, cách bằng khoảng trắng hoặc `-`.
3. `slugify(title)`: `"Hello, World!"` thành `"hello-world"`.
4. `parse_duration(text)`: `"1h30m"` thành 90. Cẩn thận: mẫu gồm toàn phần tùy chọn sẽ khớp cả chuỗi rỗng.

```python
"""Solutions for the exercises."""
import re


def hashtags(text):
    return re.findall(r"#(\w+)", text)


def mask_cards(text):
    """Keep only the last four digits of 16-digit card numbers."""
    return re.sub(r"\b(?:\d{4}[ -]?){3}(\d{4})\b", r"**** **** **** \1", text)


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def parse_duration(text):
    """Turn '1h30m', '45m' or '2h' into minutes."""
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?", text)
    if not text or match is None:
        raise ValueError(f"bad duration: {text!r}")
    hours, minutes = (int(part or 0) for part in match.groups())
    return hours * 60 + minutes
```

`(?:...)` là nhóm chỉ để gom, không lấy ra. `\w` trong Python khớp cả chữ tiếng Việt có dấu, nên `#tiếng_việt` được lấy đủ.

## Khi nào không cần regex

- Kiểm tra đầu hoặc cuối chuỗi: `startswith`, `endswith`.
- Tách theo dấu cố định: `split(",")`; với CSV thì dùng module `csv`.
- JSON, HTML, URL, ngày tháng: dùng parser có sẵn. Regex kiểm tra được `2026-02-31` đúng **dạng**, nhưng không biết ngày đó không tồn tại.

# Lỗi hay gặp

```python
import re

print("match only checks the start:", bool(re.match(r"\d{4}", "2026abc")), bool(re.fullmatch(r"\d{4}", "2026abc")))
print("unescaped dot:", bool(re.fullmatch(r"a.vn", "axvn")), bool(re.fullmatch(r"a\.vn", "axvn")))
print("findall with a group:", re.findall(r"(ab)+", "ababab"), re.findall(r"(?:ab)+", "ababab"))
try:
    re.search(r"\d+", "no digits").group()
except AttributeError as error:
    print("AttributeError:", error)
print("user text as a pattern:", re.findall("1+1", "1+1 = 11"), re.findall(re.escape("1+1"), "1+1 = 11"))
```

Kết quả của `misconceptions.py`:

```
match only checks the start: True False
unescaped dot: True False
findall with a group: ['ab'] ['ababab']
AttributeError: 'NoneType' object has no attribute 'group'
user text as a pattern: ['11'] ['1+1']
```

1. **Dùng `match` để kiểm tra cả chuỗi.** `match` chỉ kiểm tra phần đầu, nên `"2026abc"` lọt qua. Dùng `fullmatch`.
2. **Quên thoát dấu chấm.** `.` khớp mọi ký tự. Viết `\.` khi cần đúng dấu chấm.
3. **`findall` trả về nhóm.** Có ngoặc thường thì chỉ nhận nội dung nhóm. Dùng `(?:...)` nếu ngoặc chỉ để lặp.
4. **Gọi `.group()` khi không khớp.** `search` trả về `None`. Kiểm tra trước.
5. **Dùng chữ người dùng gõ làm mẫu.** `1+1` nghĩa là "một hay nhiều số 1, rồi số 1". Bọc bằng `re.escape`.

# Tóm tắt

- Regex mô tả hình dạng chuỗi; luôn dùng raw string.
- `fullmatch` để kiểm tra, `search` và `findall` để tìm, `sub` để thay.
- Nhóm có tên và `re.VERBOSE` giúp mẫu dài đọc được.
- `*`, `+` tham lam; thêm `?` hoặc dùng `[^...]` để giới hạn.
- Có parser sẵn thì đừng viết regex.

Bài tiếp theo: `037-project-text-pipeline`, ghép generator và regex để đọc file log lớn.
