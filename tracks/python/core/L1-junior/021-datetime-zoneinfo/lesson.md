---
title: "Ngày giờ và múi giờ"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/017-modules-and-stdlib
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/datetime.html  # date, datetime, timedelta, naive/aware, strftime, utcnow lỗi thời
  - https://docs.python.org/3/library/zoneinfo.html  # ZoneInfo, gói tzdata trên Windows
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo ngày giờ, cộng trừ bằng `timedelta` và tính số ngày giữa hai mốc.
- Đổi giữa chuỗi và ngày giờ bằng `strptime`, `strftime`, `isoformat`.
- Phân biệt giờ có múi giờ và không có múi giờ.
- Đổi một thời điểm từ múi giờ này sang múi giờ khác bằng `zoneinfo`.

# Giải thích

Bài 017 giới thiệu thư viện chuẩn. `datetime` là module hay dùng nhất trong số
đó: hạn nộp bài, lịch hẹn, ngày hết hạn đều cần. Tự tính bằng số nguyên thì phải
nhớ tháng nào 30 ngày, năm nào nhuận; module này lo hết.

## 1. `date`, `datetime`, `timedelta`

- `date(2026, 2, 17)`: một ngày.
- `datetime(2026, 2, 17, 8, 30)`: ngày kèm giờ phút.
- `timedelta(days=3, hours=2)`: một **khoảng** thời gian.

Lấy mốc trừ mốc được khoảng; mốc cộng khoảng được mốc mới. Hai mốc so được bằng
`<`, `>`: mốc sớm hơn là nhỏ hơn.

## 2. Chuỗi và ngày giờ

- `datetime.strptime(text, "%d/%m/%Y")` đọc chuỗi theo mẫu (p = parse, đọc).
- `moment.strftime("%H:%M %d/%m/%Y")` ghi ra chuỗi theo mẫu (f = format, ghi).

Ký hiệu hay dùng: `%d` ngày, `%m` tháng, `%Y` năm bốn chữ số, `%H` giờ, `%M`
phút. Chữ hoa chữ thường khác nghĩa: `%m` là tháng, `%M` là phút.

Khi lưu file hay gửi đi, dùng dạng chuẩn ISO `2026-02-17`: ghi bằng
`isoformat()`, đọc bằng `date.fromisoformat(...)`. Dạng này không ai nhầm ngày
với tháng.

## 3. Giờ không có múi giờ

"8 giờ sáng" ở Hà Nội và ở Tokyo là hai thời điểm khác nhau. `datetime` không ghi
múi giờ gọi là **naive**: Python không biết đó là 8 giờ ở đâu. `datetime` có ghi
múi giờ gọi là **aware**, nó chỉ đúng một thời điểm. Python không cho so lớn nhỏ
hay trừ hai loại này với nhau.

## 4. `zoneinfo`

`ZoneInfo("Asia/Ho_Chi_Minh")` là một múi giờ, đặt tên theo khu vực/thành phố.
**UTC** là mốc chung của thế giới; Việt Nam nhanh hơn UTC 7 giờ.

- `datetime.now(ZoneInfo("Asia/Ho_Chi_Minh"))`: giờ hiện tại, có múi giờ.
- `moment.astimezone(ZoneInfo("Asia/Tokyo"))`: cùng thời điểm, xem theo giờ
  Tokyo.

Quy tắc dễ nhớ: lưu và tính bằng UTC, chỉ đổi sang giờ địa phương khi hiển thị.
Windows không có sẵn dữ liệu múi giờ cho Python, cần cài thêm package `tzdata`
(bài 022 dạy cài package).

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Các ví
dụ dùng ngày cố định để kết quả lần nào cũng giống nhau.

## Ví dụ mẫu (I Do): `meeting.py`

Buổi họp 9 giờ sáng 2/3/2026 giờ Việt Nam, kéo dài 90 phút. Cần báo giờ cho đồng
nghiệp ở Tokyo và lưu lại theo UTC.

```python
from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

vietnam = ZoneInfo("Asia/Ho_Chi_Minh")
tokyo = ZoneInfo("Asia/Tokyo")

start = datetime(2026, 3, 2, 9, 0, tzinfo=vietnam)
end = start + timedelta(minutes=90)

print("Việt Nam:", start.strftime("%H:%M %d/%m/%Y"))
print("Kết thúc:", end.strftime("%H:%M"))
print("Tokyo:", start.astimezone(tokyo).strftime("%H:%M"))
print("Lưu:", start.astimezone(UTC).isoformat())
print("Cùng thời điểm:", start == start.astimezone(tokyo))
```

Kết quả:

```text
Việt Nam: 09:00 02/03/2026
Kết thúc: 10:30
Tokyo: 11:00
Lưu: 2026-03-02T02:00:00+00:00
Cùng thời điểm: True
```

Vì sao viết thế này?

- `tzinfo=vietnam` ghi rõ 9 giờ này là giờ Việt Nam. Thiếu nó, `astimezone` sẽ
  coi là giờ của máy đang chạy, đưa code lên máy chủ là sai.
- Cộng `timedelta` chứ không tự cộng phút; nếu vượt nửa đêm, ngày tự tăng.
- Bản lưu có đuôi `+00:00` nên ai đọc cũng biết đó là UTC.
- Dòng cuối là `True`: đổi múi giờ chỉ đổi cách đọc đồng hồ, không đổi thời điểm.

## Cùng làm (We Do): `we_do_deadline.py`

Yêu cầu: hạn nộp là 7 ngày sau ngày giao. Từ ngày giao dạng `28/02/2026`, in hạn
nộp, rồi kiểm tra ngày nộp `08/03/2026` trễ mấy ngày.

Điền các chỗ trống. Gợi ý: đọc chuỗi hay ghi chuỗi thì dùng `strptime`, khi nào
`strftime`? Hiệu của hai ngày có thuộc tính `.days`.

```python
from datetime import datetime, timedelta

FORMAT = ____

assigned = datetime.____("28/02/2026", FORMAT)
deadline = assigned + ____
submitted = datetime.strptime("08/03/2026", FORMAT)

print("Hạn nộp:", deadline.____(FORMAT))
if submitted > deadline:
    print("Trễ", ____, "ngày")
```

Đáp án (`we_do_deadline.py`):

```python
from datetime import datetime, timedelta

FORMAT = "%d/%m/%Y"

assigned = datetime.strptime("28/02/2026", FORMAT)
deadline = assigned + timedelta(days=7)
submitted = datetime.strptime("08/03/2026", FORMAT)

print("Hạn nộp:", deadline.strftime(FORMAT))
if submitted > deadline:
    print("Trễ", (submitted - deadline).days, "ngày")
```

Kết quả:

```text
Hạn nộp: 07/03/2026
Trễ 1 ngày
```

Tháng 2/2026 có 28 ngày, `timedelta` tự tính đúng. Ở đây giờ không có múi giờ vẫn
ổn vì cả hai mốc cùng một nơi và ta chỉ quan tâm tới ngày.

## Tự làm (You Do)

1. **`you_do_1_days_left.py`** — in số ngày từ `date(2026, 1, 1)` tới
   `date(2026, 2, 17)`. Kết quả: `47`.
2. **`you_do_2_reformat.py`** — đổi `"17/02/2026"` sang dạng ISO chỉ có ngày. Gợi
   ý: `datetime` có phương thức `.date()`. Kết quả: `2026-02-17`.
3. **`you_do_3_flight.py`** — máy bay rời Hà Nội 23:30 ngày 1/5/2026, bay 5 giờ
   tới Tokyo. In giờ và ngày hạ cánh theo giờ Tokyo. Kết quả:
   `06:30 02/05/2026`.
4. **`you_do_4_sort.py`** — sắp các mốc ISO
   `"2026-03-02T09:00:00+07:00"`, `"2026-03-02T01:30:00+00:00"` từ sớm tới muộn
   theo thời điểm thật, rồi in mốc sớm nhất. Kết quả:
   `2026-03-02T01:30:00+00:00`.

# Lỗi hay gặp

## 1. So giờ có múi giờ với giờ không có

Sai (`broken_naive_aware.py`):

```python
from datetime import UTC, datetime

opened = datetime(2026, 3, 2, 9, 0)
now = datetime(2026, 3, 2, 3, 0, tzinfo=UTC)
print(now > opened)
```

Lỗi thật:

```text
TypeError: can't compare offset-naive and offset-aware datetimes
```

Vì sao: `opened` không nói là 9 giờ ở đâu nên không so được. Cách sửa: thêm
`tzinfo` cho `opened`. Đừng bỏ múi giờ của `now` cho hết lỗi; khi đó phép so chạy
nhưng sai. Cũng tránh `datetime.utcnow()`: nó trả về giờ không có múi giờ và đã
bị đánh dấu lỗi thời từ Python 3.12. Dùng `datetime.now(UTC)`.

## 2. Mẫu không khớp chuỗi

Sai (`broken_wrong_format.py`):

```python
from datetime import datetime

print(datetime.strptime("2026-02-17", "%d/%m/%Y"))
```

Lỗi thật:

```text
ValueError: time data '2026-02-17' does not match format '%d/%m/%Y'
```

Vì sao: mẫu phải giống chuỗi tới từng dấu phân cách. Cách sửa: `"%Y-%m-%d"`,
hoặc `datetime.fromisoformat("2026-02-17")`.

## 3. Đổi múi giờ bằng `replace`

Đoạn này không báo lỗi mà cho kết quả sai (`wrong_replace_zone.py`):

```python
from datetime import datetime
from zoneinfo import ZoneInfo

start = datetime(2026, 3, 2, 9, 0, tzinfo=ZoneInfo("Asia/Ho_Chi_Minh"))
tokyo = ZoneInfo("Asia/Tokyo")
print(start.replace(tzinfo=tokyo).strftime("%H:%M"))
print(start.astimezone(tokyo).strftime("%H:%M"))
```

Kết quả:

```text
09:00
11:00
```

Vì sao: `replace` chỉ dán nhãn khác lên cùng con số, thành 9 giờ Tokyo, một thời
điểm khác. `astimezone` mới đổi giờ. Cách sửa: dùng `astimezone` khi giờ đã có
múi giờ.

# Tóm tắt

- Mốc trừ mốc ra `timedelta`; mốc cộng `timedelta` ra mốc mới.
- `strptime` đọc chuỗi, `strftime` ghi chuỗi; `%m` là tháng, `%M` là phút.
- Giờ naive không có múi giờ, giờ aware có; không so lẫn được.
- `astimezone` đổi múi giờ mà giữ nguyên thời điểm. Lưu UTC, hiển thị giờ địa
  phương.

Bài tiếp theo: `022-virtualenv-and-pip` — cài package bên ngoài thư viện chuẩn.
