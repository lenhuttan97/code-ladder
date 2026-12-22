---
title: "CSV và JSON: lưu và trao đổi dữ liệu"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/013-tuples-dicts-sets
  - tracks/python/core/L1-junior/019-file-io
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/csv.html  # DictReader, DictWriter, newline=''
  - https://docs.python.org/3/library/json.html  # load, dump, ensure_ascii, bảng đổi kiểu
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đọc file CSV thành các dict bằng `csv.DictReader` và đổi cột số về đúng kiểu.
- Ghi CSV bằng `csv.DictWriter`.
- Ghi và đọc dữ liệu lồng nhau bằng `json.dump` và `json.load`.
- Chọn CSV hay JSON cho một loại dữ liệu và nói được lý do.

# Giải thích

Bài 019 ghi mỗi dòng một giá trị. Dữ liệu thật có nhiều cột, có khi lồng nhau.
Nếu mỗi người tự nghĩ ra một cách ghi, chương trình khác sẽ không đọc được. CSV và
JSON là hai định dạng mà gần như ngôn ngữ và phần mềm nào cũng hiểu.

## 1. CSV: một bảng

```text
name,price,note
Trà,15000,"ít đá, nhiều sữa"
```

Mỗi dòng là một bản ghi, các cột cách nhau bởi dấu phẩy, dòng đầu thường là tên
cột. Ô chứa dấu phẩy được bọc trong dấu nháy kép. Vì có quy tắc này, đừng tự cắt
bằng `split(",")`; hãy dùng module `csv`.

CSV không ghi kiểu dữ liệu. Mọi ô đọc ra đều là **chuỗi**, số phải tự đổi.

## 2. Đọc và ghi CSV

- `csv.DictReader(file)`: duyệt ra từng dòng dưới dạng dict, khóa là tên cột.
- `csv.DictWriter(file, fieldnames=[...])`: `writeheader()` ghi dòng tên cột,
  `writerow(dict)` ghi một dòng.

Khi mở file cho module `csv`, luôn thêm `newline=""`. Module này tự lo việc xuống
dòng; thiếu tham số đó, trên Windows file ghi ra sẽ có dòng trống xen giữa.

## 3. JSON: dữ liệu lồng nhau

**JSON** là văn bản trông rất giống dict và list của Python:

```json
{"name": "Lan", "scores": [8, 9.5], "active": true, "email": null}
```

| Python | JSON |
|---|---|
| dict | object `{}` |
| list, tuple | array `[]` |
| str | chuỗi, bắt buộc dấu nháy kép |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

Khác CSV, JSON giữ được số, đúng/sai và cấu trúc lồng nhau. Khóa trong JSON luôn
là chuỗi.

## 4. Bốn hàm của module `json`

- `json.dump(data, file)` và `json.load(file)`: làm việc với **file**.
- `json.dumps(data)` và `json.loads(text)`: làm việc với **chuỗi** (chữ `s` cuối
  là "string").

Thêm `ensure_ascii=False` để tiếng Việt ghi ra đọc được thay vì thành `\u1ea1`,
và `indent=2` để xuống dòng thụt lề cho dễ xem.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `menu_to_json.py`

Có `menu.csv` xuất từ bảng tính. Cần lọc món còn bán, đổi giá về số rồi lưu JSON.

File `menu.csv`:

```text
name,price,available
Trà đào,35000,yes
"Bánh mì, trứng",25000,yes
Chè,20000,no
```

Chương trình `menu_to_json.py`:

```python
import csv
import json

dishes = []
with open("menu.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        if row["available"] == "yes":
            dishes.append({"name": row["name"], "price": int(row["price"])})

with open("menu.json", "w", encoding="utf-8") as file:
    json.dump({"count": len(dishes), "dishes": dishes}, file, ensure_ascii=False)

with open("menu.json", encoding="utf-8") as file:
    menu = json.load(file)

print("Số món:", menu["count"])
for dish in menu["dishes"]:
    print(dish["name"], dish["price"] + 1000)
```

Kết quả:

```text
Số món: 2
Trà đào 36000
Bánh mì, trứng 26000
```

Vì sao viết thế này?

- `row["name"]` rõ hơn `row[0]`, và vẫn đúng khi ai đó đổi thứ tự cột.
- `int(row["price"])` đổi ngay lúc đọc. Từ đây về sau `price` luôn là số, chỗ
  khác không phải nhớ đổi lại.
- Dấu phẩy trong `Bánh mì, trứng` không làm vỡ cột vì `csv` hiểu dấu nháy kép.
- Đọc lại từ JSON, `price` vẫn là số nên cộng được; với CSV thì phải đổi lần nữa.

## Cùng làm (We Do): `we_do_scores_csv.py`

Yêu cầu: ghi điểm hai học sinh ra `scores.csv` có tên cột, rồi đọc lại và tính
điểm trung bình.

Điền các chỗ trống. Gợi ý: nhớ lại kiểu dữ liệu của mọi ô khi đọc từ CSV.

```python
import csv

students = [{"name": "Lan", "score": 8.5}, {"name": "Minh", "score": 7}]

with open("scores.csv", "w", ____, encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=____)
    writer.____
    for student in students:
        writer.writerow(student)

total = 0
count = 0
with open("scores.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total = total + ____
        count = count + 1
print("Trung bình:", total / count)
```

Đáp án (`we_do_scores_csv.py`):

```python
import csv

students = [{"name": "Lan", "score": 8.5}, {"name": "Minh", "score": 7}]

with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    for student in students:
        writer.writerow(student)

total = 0
count = 0
with open("scores.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total = total + float(row["score"])
        count = count + 1
print("Trung bình:", total / count)
```

Kết quả:

```text
Trung bình: 7.75
```

Dùng `float` chứ không dùng `int`, vì `int("8.5")` báo `ValueError`. Dòng tên cột
không bị tính là dữ liệu: `DictReader` đã lấy nó làm khóa.

## Tự làm (You Do)

1. **`you_do_1_dumps.py`** — đổi `{"tên": "Hoa", "đã học": True, "lớp": None}`
   thành chuỗi JSON đọc được tiếng Việt và in ra. Kết quả:
   `{"tên": "Hoa", "đã học": true, "lớp": null}`.
2. **`you_do_2_loads.py`** — từ chuỗi `'{"items": [{"qty": 2}, {"qty": 5}]}'`,
   tính tổng `qty`. Kết quả: `7`.
3. **`you_do_3_settings.py`** — viết `load_settings(path)` đọc JSON; file không
   có thì trả về `{"theme": "light"}`. Gọi khi chưa có file, lưu
   `{"theme": "dark"}`, rồi gọi lại. Kết quả: `light`, `dark`.
4. **`you_do_4_group.py`** — tự tạo `sales.csv` có cột `city,amount` và các dòng
   `Huế,100`, `Vinh,50`, `Huế,30`. Tính tổng theo thành phố và in dưới dạng
   JSON. Kết quả: `{"Huế": 130, "Vinh": 50}`.

# Lỗi hay gặp

## 1. Quên đổi kiểu sau khi đọc CSV

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_csv_text.py`):

```python
import csv

lines = ["name,qty", "bút,2", "vở,10"]
quantities = []
for row in csv.DictReader(lines):
    quantities.append(row["qty"])
print(quantities[0] + quantities[1])
print(max(quantities))
```

Kết quả:

```text
210
2
```

Vì sao: `"2" + "10"` là nối chuỗi, và so chuỗi thì `"2"` lớn hơn `"10"`. Cách
sửa: `quantities.append(int(row["qty"]))`.

## 2. JSON viết kiểu Python

Sai (`broken_single_quotes.py`):

```python
import json

print(json.loads("{'name': 'Lan'}"))
```

Lỗi thật:

```text
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

Vì sao: JSON chỉ nhận dấu nháy kép. Chuỗi trên thường do ghi `str(data)` ra file
thay vì `json.dumps(data)`. Cách sửa: tạo file bằng `json.dump`. Thông báo có
ghi dòng và cột, hãy mở file tới đúng chỗ đó.

## 3. Nhầm `load` với `loads`

Sai (`broken_load_text.py`):

```python
import json

print(json.load('{"a": 1}'))
```

Lỗi thật:

```text
AttributeError: 'str' object has no attribute 'read'
```

Vì sao: `json.load` cần một file đang mở và gọi `read()` trên đó. Cách sửa: với
chuỗi thì dùng `json.loads`.

# Tóm tắt

- CSV là bảng phẳng, mở được bằng bảng tính, mọi ô đọc ra là chuỗi.
- JSON giữ kiểu và cấu trúc lồng nhau, hợp với cấu hình và dữ liệu từ API.
- Mở file cho `csv` với `newline=""`; dùng `DictReader` và `DictWriter`.
- `dump`/`load` cho file, `dumps`/`loads` cho chuỗi; `ensure_ascii=False` để giữ
  tiếng Việt.

Bài tiếp theo: `021-datetime-zoneinfo` — làm việc với ngày giờ và múi giờ.
