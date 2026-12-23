title: Biểu thức chính quy: mô tả hình dạng của chuỗi
+ https://docs.python.org/3/library/re.html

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

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

- `DH-\d+`: chữ `DH-` cố định, rồi một chữ số trở lên.
- Có nhóm thì `findall` trả về **các nhóm** thay vì cả đoạn khớp.
- Trong `sub`, `\3` là nhóm thứ ba, nên ngày được đổi từ năm-tháng-ngày sang ngày/tháng/năm.

### Nhóm có tên, mẫu có chú thích

Mẫu dài rất khó đọc lại. `named_groups.py` dùng `re.VERBOSE` để xuống dòng và viết chú thích, và `(?P<tên>...)` để đặt tên nhóm:

@@code named_groups.py

@@out named_groups.py

`re.compile` giữ mẫu thành một đối tượng có tên. Luôn kiểm tra `match` trước khi dùng, vì dữ liệu thật thế nào cũng có dòng sai dạng.

### Tham lam và lười

@@code greedy.py

Kết quả của `greedy.py`:

@@out greedy.py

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

@@code we_do.py

@@out we_do.py

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `hashtags(text)`: lấy các nhãn sau dấu `#`, không kèm dấu `#`.
2. `mask_cards(text)`: che số thẻ 16 chữ số, chừa 4 số cuối. Số thẻ có thể viết liền, cách bằng khoảng trắng hoặc `-`.
3. `slugify(title)`: `"Hello, World!"` thành `"hello-world"`.
4. `parse_duration(text)`: `"1h30m"` thành 90. Cẩn thận: mẫu gồm toàn phần tùy chọn sẽ khớp cả chuỗi rỗng.

@@code you_do.py

`(?:...)` là nhóm chỉ để gom, không lấy ra. `\w` trong Python khớp cả chữ tiếng Việt có dấu, nên `#tiếng_việt` được lấy đủ.

## Khi nào không cần regex

- Kiểm tra đầu hoặc cuối chuỗi: `startswith`, `endswith`.
- Tách theo dấu cố định: `split(",")`; với CSV thì dùng module `csv`.
- JSON, HTML, URL, ngày tháng: dùng parser có sẵn. Regex kiểm tra được `2026-02-31` đúng **dạng**, nhưng không biết ngày đó không tồn tại.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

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
=====QUIZ
# Quiz: Biểu thức chính quy

Trả lời mà không mở lại bài.

1. Viết mẫu cho biển số dạng `51F-123.45`: hai chữ số, một chữ hoa, gạch ngang, ba chữ số, dấu chấm, hai chữ số.
2. Khác nhau giữa `re.search` và `re.fullmatch`? Dùng cái nào để kiểm tra ô nhập liệu?
3. Đoán kết quả: `re.findall(r"\d+", "a1b22c333")`.
4. Đoán kết quả: `re.findall(r"(\w)\d", "a1 b2")`. Vì sao không có chữ số?
5. Với `'"một" và "hai"'`, mẫu `r'"(.*)"'` cho gì? Sửa để lấy riêng từng từ.
6. Vì sao nên viết `r"\bcat\b"` với tiền tố `r`? Không có thì `\b` thành gì?
7. Tìm lỗi: `name = re.search(r"name=(\w+)", line).group(1)`.
8. Với mỗi việc, chọn regex hay cách khác: (a) kiểm tra file có đuôi `.csv`; (b) lấy mọi số tiền trong một email; (c) đọc một file JSON.

<details><summary>Đáp án gợi ý</summary>

1. `r"\d{2}[A-Z]-\d{3}\.\d{2}"`. Hay quên thoát dấu chấm.
2. `search` tìm ở bất kỳ đâu; `fullmatch` đòi cả chuỗi khớp. Kiểm tra ô nhập dùng `fullmatch`.
3. `['1', '22', '333']`.
4. `['a', 'b']`: có nhóm thì `findall` chỉ trả về nhóm.
5. `['một" và "hai']`. Dùng `r'"(.*?)"'` hoặc `r'"([^"]*)"'`.
6. Trong chuỗi thường, `\b` là ký tự backspace, không phải ranh giới từ.
7. Không khớp thì `search` trả về `None` và `.group` báo `AttributeError`.
8. (a) `endswith(".csv")`; (b) regex; (c) module `json`.

</details>
