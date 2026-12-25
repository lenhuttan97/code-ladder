---
title: "Đọc và ghi file với open và pathlib"
track: python/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/016-exceptions
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files  # open, with, chế độ, đọc từng dòng
  - https://docs.python.org/3/library/functions.html#open  # encoding, mặc định UTF-8 từ Python 3.15
  - https://docs.python.org/3/library/pathlib.html  # Path, toán tử /, exists, glob
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Ghi và đọc file văn bản bằng `with open(...)`.
- Chọn đúng chế độ `"r"`, `"w"`, `"a"` và nói được chế độ nào xóa nội dung cũ.
- Ghép đường dẫn và kiểm tra file tồn tại bằng `pathlib.Path`.
- Xử lý trường hợp file chưa có bằng `FileNotFoundError`.

# Giải thích

Sổ liên lạc ở bài 018 mất hết dữ liệu khi tắt chương trình, vì biến chỉ sống
trong bộ nhớ. Muốn giữ lại, phải ghi ra **file** trên ổ đĩa rồi đọc lại lần sau.

## 1. Mở, dùng, đóng

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Dòng một\n")
```

`open` mở file và trả về một đối tượng để đọc hoặc ghi. `with ... as file:` bảo
đảm file được **đóng** khi ra khỏi khối, kể cả khi có lỗi bên trong. Không đóng
thì dữ liệu có thể chưa được ghi hết xuống ổ đĩa.

`write` không tự xuống dòng, nên phải viết `\n` ở cuối.

## 2. Ba chế độ hay dùng

| Chế độ | Việc | File chưa có | File đã có |
|---|---|---|---|
| `"r"` | đọc (mặc định) | báo `FileNotFoundError` | đọc từ đầu |
| `"w"` | ghi | tạo mới | **xóa sạch** rồi ghi |
| `"a"` | ghi thêm | tạo mới | ghi tiếp vào cuối |

## 3. Đọc và bảng mã

Duyệt file bằng `for line in file:` để lấy từng dòng; cách này không nạp cả file
vào bộ nhớ. Mỗi `line` còn ký tự xuống dòng ở cuối, bỏ bằng `line.strip()`. Muốn
lấy hết thành một chuỗi thì dùng `file.read()`. File đang mở nhớ vị trí đã đọc tới,
nên gọi `file.read()` lần thứ hai chỉ nhận chuỗi rỗng; cần dùng lại thì cất vào một
biến.

File trên ổ đĩa là các byte. **Bảng mã** (encoding) là quy tắc đổi giữa byte và
chữ. Tiếng Việt nên dùng UTF-8. Từ Python 3.15, `open` mặc định dùng UTF-8; các
bản trước dùng bảng mã của hệ điều hành, nên trên Windows chữ có dấu dễ bị hỏng.
Ghi rõ `encoding="utf-8"` thì bản nào cũng đúng.

## 4. `pathlib`: đường dẫn

`Path` đại diện cho một đường dẫn. Dấu `/` ghép các phần, đúng trên cả Windows
lẫn Linux:

```python
from pathlib import Path

folder = Path("data")
report = folder / "2026" / "report.txt"
```

Hay dùng: `report.exists()`, `report.name` (tên file), `report.parent` (thư mục
chứa), `folder.mkdir(parents=True, exist_ok=True)` (tạo thư mục, đã có thì thôi),
`folder.glob("*.txt")` (tìm file theo mẫu). File nhỏ thì đọc ghi một dòng:
`path.read_text(encoding="utf-8")`, `path.write_text(text, encoding="utf-8")`.

Đường dẫn không bắt đầu từ gốc được tính từ thư mục bạn đang đứng khi gõ lệnh
chạy, không phải từ thư mục chứa file code.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `diary.py`

Nhật ký học tập: mỗi lần chạy ghi thêm dòng, rồi đọc lại kèm số thứ tự.

```python
from pathlib import Path

folder = Path("diary")
folder.mkdir(exist_ok=True)
path = folder / "study.txt"

with open(path, "w", encoding="utf-8") as file:
    file.write("Học hàm\n")

with open(path, "a", encoding="utf-8") as file:
    file.write("Học dict\n")
    file.write("Học đọc file\n")

number = 0
with open(path, encoding="utf-8") as file:
    for line in file:
        number = number + 1
        print(f"{number}. {line.strip()}")

print("Tên file:", path.name)
print("Thư mục:", path.parent)
```

Kết quả:

```text
1. Học hàm
2. Học dict
3. Học đọc file
Tên file: study.txt
Thư mục: diary
```

Vì sao viết thế này?

- Lần đầu dùng `"w"` để bắt đầu file mới. Lần sau dùng `"a"`; nếu vẫn `"w"` thì
  dòng `Học hàm` biến mất.
- `mkdir` chạy trước `open`: `open` tạo được file nhưng không tạo thư mục.
- `line.strip()` bỏ `\n`. Không bỏ thì giữa các dòng in ra có dòng trống, vì
  `print` cũng tự xuống dòng.
- Khi chỉ đọc, bỏ tham số chế độ vì mặc định là `"r"`.

## Cùng làm (We Do): `we_do_high_scores.py`

Yêu cầu: `load_scores(path)` đọc mỗi dòng một số nguyên và trả về list; file
chưa có thì trả về list rỗng. `save_scores(path, scores)` ghi đè toàn bộ.

Điền các chỗ trống. Gợi ý: lần chạy đầu tiên chưa có file là chuyện bình thường,
không phải lỗi của người dùng.

```python
from pathlib import Path


def load_scores(path):
    scores = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                scores.append(____)
    except ____:
        return []
    return scores


def save_scores(path, scores):
    with open(path, ____, encoding="utf-8") as file:
        for score in scores:
            file.write(____)


path = Path("scores.txt")
print("Lần đầu:", load_scores(path))
save_scores(path, [90, 75])
print("Đọc lại:", load_scores(path))
```

Đáp án (`we_do_high_scores.py`):

```python
from pathlib import Path


def load_scores(path):
    scores = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                scores.append(int(line))
    except FileNotFoundError:
        return []
    return scores


def save_scores(path, scores):
    with open(path, "w", encoding="utf-8") as file:
        for score in scores:
            file.write(f"{score}\n")


path = Path("scores.txt")
print("Lần đầu:", load_scores(path))
save_scores(path, [90, 75])
print("Đọc lại:", load_scores(path))
```

Kết quả:

```text
Lần đầu: []
Đọc lại: [90, 75]
```

`int` tự bỏ khoảng trắng và ký tự xuống dòng nên không cần `strip()`. Khi ghi,
số phải đổi thành chuỗi; f-string làm luôn việc đó.

## Tự làm (You Do)

1. **`you_do_1_write.py`** — ghi ba tên `Lan`, `Minh`, `Hoa` vào `names.txt`,
   mỗi tên một dòng, rồi đọc lại bằng `read()` và in số ký tự. Kết quả: `13`
   (tính cả ba ký tự xuống dòng).
2. **`you_do_2_filter.py`** — tạo `log.txt` có ba dòng `OK a`, `LỖI b`, `LỖI c`.
   Đọc file, ghi các dòng bắt đầu bằng `LỖI` sang `errors.txt`, rồi in nội dung
   file mới. Kết quả: `LỖI b`, `LỖI c`.
3. **`you_do_3_find.py`** — tạo thư mục `docs` với `a.txt`, `b.md`, `c.txt`. In
   tên các file `.txt` theo thứ tự chữ cái. Kết quả: `a.txt`, `c.txt`.
4. **`you_do_4_backup.py`** — viết `backup(path)` chép nội dung sang file cùng
   thư mục có thêm đuôi `.bak`, và báo lỗi rõ ràng khi file gốc không có. Thử với
   `note.txt` và `none.txt`. Kết quả: `Đã chép sang note.txt.bak`,
   `Không có file none.txt`.

# Lỗi hay gặp

## 1. Đọc file không tồn tại

Sai (`broken_not_found.py`):

```python
with open("chua_co.txt", encoding="utf-8") as file:
    print(file.read())
```

Lỗi thật:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'chua_co.txt'
```

Vì sao: gõ sai tên, hoặc bạn đang đứng ở thư mục khác khi chạy lệnh. Cách sửa:
in `Path.cwd()` để xem đang ở đâu, và bắt `FileNotFoundError` nếu thiếu file là
chuyện có thể xảy ra.

## 2. Dùng `"w"` khi muốn ghi thêm

Đoạn này không báo lỗi mà làm mất dữ liệu (`wrong_mode_w.py`):

```python
for item in ["sữa", "bánh"]:
    with open("shopping.txt", "w", encoding="utf-8") as file:
        file.write(item + "\n")

with open("shopping.txt", encoding="utf-8") as file:
    print(file.read().strip())
```

Kết quả:

```text
bánh
```

Vì sao: mỗi lần mở bằng `"w"` là một lần xóa sạch. Cách sửa: dùng `"a"`, hoặc mở
một lần rồi đặt vòng lặp bên trong `with`.

## 3. Ghi một số vào file

Sai (`broken_write_int.py`):

```python
with open("age.txt", "w", encoding="utf-8") as file:
    file.write(20)
```

Lỗi thật:

```text
TypeError: write() argument must be str, not int
```

Vì sao: file văn bản chỉ nhận chuỗi; `print` tự đổi kiểu còn `write` thì không.
Cách sửa: `file.write(f"{20}\n")`.

# Tóm tắt

- `with open(path, mode, encoding="utf-8") as file:` tự đóng file.
- `"r"` đọc, `"w"` xóa rồi ghi, `"a"` ghi thêm.
- Đọc từng dòng bằng `for line in file:` và `strip()`; `write` cần chuỗi và
  không tự xuống dòng.
- `Path` ghép đường dẫn bằng `/`; đường dẫn tương đối tính từ thư mục đang đứng.

Bài tiếp theo: `020-csv-and-json` — hai định dạng file để trao đổi dữ liệu có
cấu trúc.
