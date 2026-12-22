---
title: "Sắp xếp theo tiêu chí riêng với key"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/013-tuples-dicts-sets
  - tracks/python/core/L1-junior/014-scope-and-lambda
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/howto/sorting.html  # sorted, list.sort, key, reverse, tính ổn định
  - https://docs.python.org/3/library/functions.html#sorted  # sorted trả về list mới
  - https://docs.python.org/3/library/stdtypes.html#list.sort  # sort tại chỗ, trả về None
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Chọn giữa `sorted()` và `list.sort()`, và giải thích mỗi cái trả về gì.
- Viết hàm `key` để sắp xếp theo điểm, độ dài hay một cột bất kỳ.
- Sắp theo nhiều tiêu chí, kể cả khi một tiêu chí giảm và một tiêu chí tăng.
- Giải thích sắp xếp ổn định và dùng nó để sắp hai lượt.

# Giải thích

Bài 010 dùng `sort()` để xếp số tăng dần. Dữ liệu thật thường là các dòng nhiều
cột, ví dụ (tên, điểm, năm sinh), và ta muốn xếp theo điểm. Bài 014 đã dạy đưa
một hàm vào hàm khác; đó chính là cách nói với Python "hãy so theo cột này".

## 1. `sorted()` tạo list mới, `sort()` sửa tại chỗ

- `sorted(data)` nhận list, tuple, set, dict... và trả về một **list mới**. Dữ
  liệu gốc giữ nguyên.
- `data.sort()` chỉ có ở list, đổi thứ tự ngay trong list đó và trả về `None`.

Khi chưa chắc, dùng `sorted()`: bản gốc vẫn còn nếu cần lại.

## 2. `key`: so theo cái gì

`key` nhận một hàm. Python gọi hàm này một lần cho mỗi phần tử rồi xếp theo kết
quả nhận được; bản thân phần tử không bị đổi.

```python
words = ["chuối", "ổi", "cam"]
print(sorted(words, key=len))
```

In `['ổi', 'cam', 'chuối']`, vì độ dài lần lượt là 2, 3, 5. Thêm
`reverse=True` để xếp giảm dần.

## 3. Nhiều tiêu chí: `key` trả về tuple

Python so hai tuple từ trái sang phải: phần tử đầu khác nhau thì xong, bằng
nhau mới xét phần tử sau. Vì thế `key=lambda s: (s[1], s[0])` nghĩa là xếp theo
cột 1, trùng nhau thì theo cột 0.

`reverse=True` đảo chiều **tất cả** tiêu chí. Muốn điểm giảm nhưng tên tăng, đổi
dấu phần số: `key=lambda s: (-s[1], s[0])`. Điểm 9.5 thành -9.5, nhỏ hơn -8.0,
nên đứng trước.

## 4. Sắp xếp ổn định

Sắp xếp của Python **ổn định** (stable): hai phần tử có `key` bằng nhau giữ
nguyên thứ tự trước đó. Điều này được bảo đảm, kể cả khi dùng `reverse=True`.

Nhờ vậy có thể sắp nhiều lượt: xếp theo tiêu chí **phụ** trước, rồi xếp theo
tiêu chí **chính**. Cách này cần khi tiêu chí phải giảm là chuỗi, vì chuỗi
không đổi dấu được.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `rank_students.py`

```python
def names(rows):
    result = []
    for name, score, year in rows:
        result.append(name)
    return result


students = [
    ("Minh", 8.0, 2005),
    ("An", 9.5, 2006),
    ("Hoa", 8.0, 2004),
    ("Bình", 9.5, 2005),
]

by_year = sorted(students, key=lambda s: s[2])
by_score = sorted(students, key=lambda s: s[1], reverse=True)
ranking = sorted(students, key=lambda s: (-s[1], s[0]))

print("Theo năm sinh:", names(by_year))
print("Điểm cao trước:", names(by_score))
print("Điểm cao trước, trùng thì theo tên:", names(ranking))
print("Danh sách gốc:", names(students))
```

Kết quả:

```text
Theo năm sinh: ['Hoa', 'Minh', 'Bình', 'An']
Điểm cao trước: ['An', 'Bình', 'Minh', 'Hoa']
Điểm cao trước, trùng thì theo tên: ['An', 'Bình', 'Hoa', 'Minh']
Danh sách gốc: ['Minh', 'An', 'Hoa', 'Bình']
```

Vì sao viết thế này?

- Dùng `sorted` vì ta cần ba cách xếp từ cùng một danh sách; `sort()` sẽ làm
  mất thứ tự gốc sau lần đầu.
- `lambda s: s[2]` nhận một sinh viên và đưa ra năm sinh. `key` chỉ dùng một
  lần nên viết bằng `lambda`.
- Dòng 1: Minh và Bình cùng sinh năm 2005. Minh đứng trước trong danh sách gốc
  nên vẫn đứng trước.
- Dòng 2: Minh và Hoa cùng 8.0 nên cũng giữ thứ tự gốc. Muốn thứ tự này có chủ
  đích thì phải nêu tiêu chí phụ, như `ranking`.
- `-s[1]` đảo chiều riêng điểm, còn `s[0]` vẫn xếp theo tên từ A.

## Cùng làm (We Do): `we_do_price_list.py`

Yêu cầu: từ dict giá, in bảng giá từ rẻ tới đắt; cùng giá thì theo tên. Sau đó
in món đắt nhất.

Điền các chỗ trống. Gợi ý: `prices.items()` cho các tuple `(tên, giá)`; giá là
tiêu chí chính nên phải đứng ở đâu trong tuple `key`?

```python
prices = {"sữa": 32000, "trà": 15000, "bánh": 15000, "cà phê": 45000}

menu = sorted(prices.items(), key=lambda item: ____)
for name, price in menu:
    print(f"{name}: {price}")

most_expensive = menu[____]
print("Đắt nhất:", ____)
```

Đáp án (`we_do_price_list.py`):

```python
prices = {"sữa": 32000, "trà": 15000, "bánh": 15000, "cà phê": 45000}

menu = sorted(prices.items(), key=lambda item: (item[1], item[0]))
for name, price in menu:
    print(f"{name}: {price}")

most_expensive = menu[-1]
print("Đắt nhất:", most_expensive[0])
```

Kết quả:

```text
bánh: 15000
trà: 15000
sữa: 32000
cà phê: 45000
Đắt nhất: cà phê
```

`item[1]` là giá nên đứng đầu tuple; `item[0]` chỉ được xét khi giá bằng nhau.
Nếu chỉ viết `sorted(prices)`, ta nhận list các tên món, vì duyệt dict cho ra
khóa.

## Tự làm (You Do)

1. **`you_do_1_descending.py`** — cho `numbers = [5, 2, 9]`. In list giảm dần,
   rồi in `numbers` để chứng tỏ bản gốc không đổi. Kết quả: `[9, 5, 2]`,
   `[5, 2, 9]`.
2. **`you_do_2_ignore_case.py`** — xếp `["banana", "Cherry", "apple"]` theo bảng
   chữ cái, không phân biệt hoa thường. Gợi ý: `str.lower` là một hàm, đưa thẳng
   vào `key` được. Kết quả: `['apple', 'banana', 'Cherry']`.
3. **`you_do_3_tasks.py`** — mỗi việc là `(tên, mức ưu tiên, số phút)`:
   `("báo cáo", 2, 60)`, `("email", 1, 10)`, `("họp", 1, 45)`. Xếp mức ưu tiên
   tăng dần, cùng mức thì việc lâu hơn đứng trước, rồi in từng tên. Kết quả:
   `họp`, `email`, `báo cáo`.
4. **`you_do_4_two_passes.py`** — mỗi dòng là `(thành phố, tên)`:
   `("Vinh", "Lan")`, `("Hà Nội", "Minh")`, `("Vinh", "Bình")`,
   `("Hà Nội", "An")`. Xếp thành phố **giảm dần**, trong mỗi thành phố tên
   **tăng dần**, bằng hai lượt sắp xếp. In mỗi dòng dạng `Vinh - Bình`. Kết
   quả: `Vinh - Bình`, `Vinh - Lan`, `Hà Nội - An`, `Hà Nội - Minh`.

# Lỗi hay gặp

## 1. Gán kết quả của `sort()`

Sai (`broken_sort_result.py`):

```python
numbers = [5, 2, 9]
ordered = numbers.sort()
print(ordered[0])
```

Lỗi thật:

```text
TypeError: 'NoneType' object is not subscriptable
```

Vì sao: `sort()` xếp ngay trong `numbers` và trả về `None`. `ordered` vì vậy là
`None`, không lấy phần tử được. Cách sửa: `ordered = sorted(numbers)`, hoặc gọi
`numbers.sort()` rồi dùng `numbers`.

## 2. Gọi hàm khi truyền vào `key`

Sai (`broken_key_called.py`):

```python
words = ["chuối", "ổi", "cam"]
print(sorted(words, key=len(words)))
```

Lỗi thật:

```text
TypeError: 'int' object is not callable
```

Vì sao: `len(words)` chạy trước và cho `3`, nên `key` là một số. Cách sửa: đưa
bản thân hàm, `key=len`. Đây cũng là lỗi số 3 của bài 014.

## 3. Xếp lẫn số và chuỗi

Sai (`broken_mixed_types.py`):

```python
values = [3, "10", 2]
print(sorted(values))
```

Lỗi thật:

```text
TypeError: '<' not supported between instances of 'str' and 'int'
```

Vì sao: để xếp, Python phải so từng cặp, mà số với chuỗi thì không so được.
Cách sửa: đưa về một kiểu khi so, `sorted(values, key=int)` cho `[2, 3, '10']`.

## 4. Xếp các số đang ở dạng chuỗi

Đoạn này không báo lỗi mà cho thứ tự sai (`wrong_text_numbers.py`):

```python
ages = ["10", "9", "2"]
print(sorted(ages))
print(sorted(ages, key=int))
```

Kết quả:

```text
['10', '2', '9']
['2', '9', '10']
```

Vì sao: dòng đầu so chuỗi theo từng ký tự, `"1"` đứng trước `"2"` nên `"10"`
đứng đầu. Dữ liệu đọc từ `input()` hay từ file đều là chuỗi nên rất dễ gặp.
`key=int` so theo giá trị số mà vẫn giữ phần tử là chuỗi.

Chuỗi tiếng Việt cũng so theo mã ký tự: `"Đ"` đứng sau `"Z"`, không theo bảng
chữ cái tiếng Việt.

# Tóm tắt

- `sorted(x)` trả về list mới; `x.sort()` sửa tại chỗ và trả về `None`.
- `key` nhận một **hàm**, không nhận kết quả gọi hàm; `reverse=True` xếp giảm
  dần.
- Nhiều tiêu chí: `key` trả về tuple, tiêu chí chính đứng trước; thêm dấu `-`
  trước số để đảo chiều riêng tiêu chí đó.
- Sắp xếp ổn định: `key` bằng nhau thì giữ thứ tự cũ. Sắp hai lượt thì tiêu chí
  phụ trước, tiêu chí chính sau.

Bài tiếp theo: `016-exceptions` — xử lý lỗi lúc chạy để chương trình không dừng
giữa chừng.
