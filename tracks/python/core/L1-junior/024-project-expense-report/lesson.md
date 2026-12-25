---
title: "Mini-project: báo cáo chi tiêu theo tháng"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/020-csv-and-json
  - tracks/python/core/L1-junior/021-datetime-zoneinfo
  - tracks/python/core/L1-junior/023-uv-basics
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/csv.html  # DictReader, line_num
  - https://docs.python.org/3/library/json.html  # dump, indent
  - https://docs.python.org/3/library/sys.html#sys.argv  # đối số dòng lệnh
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dựng một dự án uv có nhiều file và chạy bằng `uv run`.
- Đọc CSV thật, bỏ dòng hỏng nhưng vẫn báo đúng số dòng.
- Gom số tiền theo tháng và theo nhóm bằng dict lồng nhau.
- Nhận tên file từ dòng lệnh và xuất báo cáo JSON.

# Giải thích

Bài này ghép các bài 019–023. Đầu vào là `expenses.csv` xuất từ ứng dụng ghi chi
tiêu; đầu ra là `report.json` cho biết mỗi tháng tiêu bao nhiêu, vào việc gì.

## 1. Bốn bước của mọi chương trình xử lý dữ liệu

**Đọc → làm sạch → tính → ghi.** Mỗi bước một hàm. Bước tính không biết dữ liệu
đến từ CSV, nên kiểm tra được bằng một list viết tay, và sau này đổi nguồn dữ
liệu cũng không phải sửa.

## 2. Dữ liệu bẩn là chuyện bình thường

File thật có ô trống, ngày viết sai, số có chữ. Có ba lựa chọn: dừng ngay, bỏ
qua im lặng, hoặc bỏ qua và **báo lại**. Báo cáo tài chính mà bỏ dòng im lặng thì
tổng sai không ai biết. Ta chọn cách thứ ba: ghi số dòng và lý do.

## 3. Gom nhóm hai tầng

Kết quả có dạng `{"2026-01": {"ăn uống": 120000, "đi lại": 30000}}`: khóa ngoài
là tháng, khóa trong là nhóm. Tháng viết dạng `2026-01` để sắp theo chữ cũng ra
đúng thứ tự thời gian.

## 4. Đối số dòng lệnh

`sys.argv` là list các từ bạn gõ khi chạy. Với
`uv run report.py expenses.csv report.json`, `sys.argv` là
`["report.py", "expenses.csv", "report.json"]`. Nhờ vậy, một chương trình dùng được
cho nhiều file mà không phải sửa code.

## Dễ nhầm

- Câu `if` đếm đối số không biết tên file có đúng không: gõ sai tên file vào thì
  `open` báo `FileNotFoundError`. Muốn thân thiện hơn thì bắt lỗi đó và in tên file.
- Chạy lại với cùng tên file ra thì báo cáo cũ bị ghi đè, vì file mở bằng `"w"`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Tự dựng
từ đầu bằng `uv init --no-package expense-report` rồi thêm các file dưới đây.

## Ví dụ mẫu (I Do), bước 1: phần xử lý

Dữ liệu `expenses.csv`, dòng 4 và dòng 6 bị hỏng:

```text
date,category,amount
2026-01-05,ăn uống,80000
2026-01-20,đi lại,30000
2026-01-32,ăn uống,50000
2026-01-28,ăn uống,40000
2026-02-02,nhà ở,hai triệu
2026-02-03,nhà ở,2000000
```

File `expenses.py`:

```python
import csv
from datetime import date


def load_expenses(path):
    expenses = []
    problems = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                expense = {
                    "date": date.fromisoformat(row["date"]),
                    "category": row["category"],
                    "amount": int(row["amount"]),
                }
            except ValueError as error:
                problems.append(f"dòng {reader.line_num}: {error}")
            else:
                expenses.append(expense)
    return expenses, problems


def total_by_month(expenses):
    totals = {}
    for expense in expenses:
        month = expense["date"].strftime("%Y-%m")
        if month not in totals:
            totals[month] = {}
        categories = totals[month]
        category = expense["category"]
        categories[category] = categories.get(category, 0) + expense["amount"]
    return totals
```

Vì sao viết thế này?

- `load_expenses` trả về hai thứ: dữ liệu sạch và danh sách vấn đề. Chỗ gọi quyết
  định in hay dừng.
- `date.fromisoformat` vừa đổi kiểu vừa kiểm tra: ngày 32 tháng 1 bị báo
  `ValueError`, cùng loại với `int("hai triệu")`.
- `reader.line_num` là số dòng đang đọc trong file, để mở file lên sửa đúng chỗ.
- Phải tạo `totals[month] = {}` trước, vì chưa có dict bên trong thì không thêm
  khóa vào đó được.

## Bước 2: chương trình chính

File `report.py`:

```python
import json
import sys

from expenses import load_expenses, total_by_month


def main(source, target):
    expenses, problems = load_expenses(source)
    report = {"months": total_by_month(expenses), "skipped": len(problems)}
    with open(target, "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2)
    for problem in problems:
        print("Bỏ qua", problem)
    print(f"Đã ghi {len(expenses)} khoản vào {target}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Cách dùng: report.py <file.csv> <file.json>")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
```

Chạy `uv run report.py expenses.csv report.json`:

```text
Bỏ qua dòng 4: day 32 must be in range 1..31 for month 1 in year 2026
Bỏ qua dòng 6: invalid literal for int() with base 10: 'hai triệu'
Đã ghi 4 khoản vào report.json
```

Và `report.json`:

```json
{
  "months": {
    "2026-01": {
      "ăn uống": 120000,
      "đi lại": 30000
    },
    "2026-02": {
      "nhà ở": 2000000
    }
  },
  "skipped": 2
}
```

Vì sao viết thế này?

- `skipped` nằm trong cả báo cáo: người đọc JSON biết số liệu chưa đủ.
- `sys.exit(1)` kết thúc với mã khác 0, quy ước chung để báo "chạy không thành
  công" cho chương trình gọi nó.
- `indent=2` làm file lớn hơn chút nhưng mở ra đọc được.

## Cùng làm (We Do): tháng tiêu nhiều nhất, `we_do_top_month.py`

Yêu cầu: viết `top_month(totals)` nhận kết quả của `total_by_month` và trả về
tuple `(tháng, tổng tiền)` của tháng tiêu nhiều nhất.

Điền các chỗ trống. Gợi ý: `sum(...)` cộng các số trong một dãy;
`categories.values()` cho các số tiền của một tháng. Rồi dùng `key` như bài 015.

```python
def top_month(totals):
    month_sums = []
    for month, categories in totals.____:
        month_sums.append((month, sum(____)))
    return max(month_sums, key=lambda item: ____)


totals = {
    "2026-01": {"ăn uống": 120000, "đi lại": 30000},
    "2026-02": {"nhà ở": 2000000},
}
month, amount = top_month(totals)
print(f"{month}: {amount}")
```

Đáp án (`we_do_top_month.py`):

```python
def top_month(totals):
    month_sums = []
    for month, categories in totals.items():
        month_sums.append((month, sum(categories.values())))
    return max(month_sums, key=lambda item: item[1])


totals = {
    "2026-01": {"ăn uống": 120000, "đi lại": 30000},
    "2026-02": {"nhà ở": 2000000},
}
month, amount = top_month(totals)
print(f"{month}: {amount}")
```

Kết quả:

```text
2026-02: 2000000
```

Dữ liệu thử viết tay, không cần file CSV. Đó là lợi ích của việc tách bước tính.
`max` nhận `key` giống `sorted`; thiếu `key`, nó so theo tháng.

## Tự làm (You Do)

1. **`you_do_1_category.py`** — viết `total_by_category(expenses)` cộng tiền theo
   nhóm trên mọi tháng. Đọc `expenses.csv` và in dict. Kết quả:
   `{'ăn uống': 120000, 'đi lại': 30000, 'nhà ở': 2000000}`.
2. **`you_do_2_filter.py`** — viết `expenses_between(expenses, start, end)` lấy các
   khoản có ngày trong đoạn, tính cả hai đầu. Lấy từ 10/1/2026 tới 2/2/2026 và in
   số khoản. Kết quả: `2`.
3. **`you_do_3_csv_summary.py`** — ghi `summary.csv` có cột `month,total` từ
   `expenses.csv`, rồi in nội dung file. Kết quả: `month,total`,
   `2026-01,150000`, `2026-02,2000000`.
4. Thêm quy tắc: `amount` nhỏ hơn hoặc bằng 0 là dòng hỏng. Viết trong
   **`you_do_4_check_amount.py`** một hàm `parse_amount(text)`; thử với `"5000"` và
   `"-1"`. Kết quả: `5000`, `số tiền phải lớn hơn 0`.

# Lỗi hay gặp

## 1. Gán vào dict con chưa có

Sai (`broken_nested_key.py`):

```python
totals = {}
totals["2026-01"]["ăn uống"] = 80000
```

Lỗi thật:

```text
KeyError: '2026-01'
```

Vì sao: Python đọc `totals["2026-01"]` trước, mà khóa này chưa có. Cách sửa: tạo
dict con trước như trong `total_by_month`.

## 2. Bỏ dòng hỏng mà không báo

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_silent_skip.py`):

```python
total = 0
for text in ["80000", "30,000", "40000"]:
    try:
        total = total + int(text)
    except ValueError:
        pass
print("Tổng:", total)
```

Kết quả:

```text
Tổng: 120000
```

Vì sao: `30,000` là số tiền thật, chỉ viết khác kiểu, nhưng bị bỏ mà không ai hay.
Cách sửa: gom lại và in ra như `problems`; thấy nhiều dòng cùng kiểu lỗi thì bổ
sung cách đọc cho kiểu đó.

## 3. Đưa `date` thẳng vào JSON

Sai (`broken_json_date.py`):

```python
import json
from datetime import date

print(json.dumps({"date": date(2026, 1, 5)}))
```

Lỗi thật:

```text
TypeError: Object of type date is not JSON serializable
```

Vì sao: JSON không có kiểu ngày. Cách sửa: đổi thành chuỗi,
`date(2026, 1, 5).isoformat()`.

# Tóm tắt

- Đọc, làm sạch, tính, ghi: mỗi bước một hàm.
- Dòng hỏng thì bỏ nhưng phải ghi lại số dòng và lý do.
- Gom hai tầng: tạo dict con trước khi thêm vào.
- `sys.argv` nhận đối số; `sys.exit(1)` báo chạy không thành công.

Bài tiếp theo: `025-http-requests` — lấy dữ liệu từ Internet thay vì từ file.
