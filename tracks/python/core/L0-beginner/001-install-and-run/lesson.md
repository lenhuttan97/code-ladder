---
title: "Cài Python và chạy chương trình đầu tiên"
track: python/core
level: L0
prereqs:
  - tracks/python/core/L0-beginner/000-what-is-python
status: recorded
scene3d: null
sources:
  - https://www.python.org/downloads/  # bản ổn định hiện tại 3.15.3 (8/12/2026), bản 3.14 và 3.15 vẫn được sửa lỗi
  - https://docs.python.org/3/using/unix.html  # cài trên Unix/Linux: dùng trình quản lý gói của hệ điều hành
  - https://docs.python.org/3/using/windows.html  # cài trên Windows: Python install manager
  - https://docs.python.org/3/using/mac.html  # cài trên macOS: gói .pkg từ python.org
  - https://docs.python.org/3/tutorial/interpreter.html  # gọi trình thông dịch, REPL, chạy script
  - https://docs.python.org/3/tutorial/modules.html#compiled-python-files  # soát cú pháp và bytecode
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài Python trên Windows, macOS hoặc Linux và kiểm tra bằng `python3 --version`.
- Chạy một file `.py`, dùng REPL, và chọn đúng cách cho từng việc.
- Đọc hai lỗi đầu tiên (`SyntaxError`, `NameError`) để biết lỗi ở dòng nào và sửa
  lại cho chạy được.

# Giải thích

Bài 000 đã nói Python là gì và vì sao nó ra đời. Nhắc lại một ý cần dùng ở đây: file
`.py` giống công thức nấu ăn, còn **trình thông dịch** là đầu bếp đọc và làm theo.
Máy chưa có đầu bếp thì phải cài trước. Mọi bài sau đều chạy file `.py`, nên hãy làm
xong bài này rồi mới đi tiếp.

Bản ổn định lúc viết bài là **Python 3.15.3** (phát hành 8/12/2026); bản 3.14 vẫn
được sửa lỗi. Code trong track này được chạy và kiểm tra trên **Python 3.14.4**, nên
bạn dùng bản nào trong hai bản đó cũng theo được.

## 1. Cài Python và kiểm tra

Cách cài theo hệ điều hành (theo tài liệu chính thức):

- **Windows**: tải **Python install manager** từ
  https://www.python.org/downloads/ và chạy file cài đặt. Bộ cài đầy đủ kiểu
  cũ (full installer) đã bị đánh dấu lỗi thời (deprecated) theo
  https://docs.python.org/3/using/windows.html.
- **macOS**: tải gói `.pkg` từ https://www.python.org/downloads/ và bấm đúp
  để cài (https://docs.python.org/3/using/mac.html).
- **Linux**: cài bằng trình quản lý gói, ví dụ `sudo apt install python3`,
  theo https://docs.python.org/3/using/unix.html; không cần tự biên dịch.

Sau khi cài, mở **terminal** (cửa sổ gõ lệnh: Terminal trên macOS/Linux,
PowerShell trên Windows) và gõ:

```bash
python3 --version
```

Windows đôi khi dùng lệnh `py --version` hoặc `python --version`. Kết quả
dạng `Python 3.14.4` nghĩa là đã cài xong. Nếu báo lỗi "command not found"
hoặc "not recognized", terminal chưa tìm thấy Python. Hãy mở terminal
mới rồi thử lại; nếu vẫn lỗi, cài lại và bật tùy chọn thêm Python vào PATH.

## 2. Hai cách chạy code Python

Có hai nơi để gõ code:

1. **REPL** (Read–Eval–Print Loop): gõ `python3` rồi Enter. Dấu nhắc `>>>`
   hiện ra. Mỗi lần Enter, Python chạy ngay dòng vừa gõ. Đây là nơi thử
   nhanh một phép tính hoặc một lệnh. Thoát bằng `exit()` (hoặc Ctrl-D trên
   macOS/Linux, Ctrl-Z rồi Enter trên Windows).
2. **File script**: viết nhiều dòng vào file `ten_file.py`, lưu lại, rồi chạy
   bằng `python3 ten_file.py`. Đây là cách viết chương trình thật.

Quy tắc quan trọng: trong file `.py` **không gõ dấu `>>>`**. Dấu đó là của
REPL, không phải cú pháp Python. Nếu chép cả `>>>` vào file, Python sẽ báo
`SyntaxError`.

Khi chạy một file, Python đọc file từ trên xuống dưới, chạy từng câu lệnh
một, xong câu này mới sang câu kế tiếp. Một **câu lệnh** là một chỉ dẫn như
`print("Xin chào")`. **Chuỗi** (string) là đoạn chữ đặt trong dấu nháy kép
`"..."` hoặc nháy đơn `'...'`. **Hàm** `print()` in giá trị ra màn hình.

Khi gặp lỗi cú pháp, Python dừng lại trước khi chạy dòng nào và chỉ ra số
dòng cùng dấu `^` ở chỗ sai. Khi gặp tên chưa được định nghĩa lúc đang chạy,
Python báo `NameError`. Đọc thông báo lỗi là kỹ năng quan trọng nhất của
người mới học, nên bài này tập đọc ngay.

# Ví dụ

Mỗi ví dụ dưới đây có file tương ứng trong thư mục `code/` và được kiểm tra
bởi `bash code/run.sh`.

## Ví dụ mẫu (I Do): `hello.py`

Mở terminal tại thư mục `code/`, gõ `python3 hello.py`.

```python
print("Xin chào, mình đang học Python!")
print("Hôm nay mình chạy chương trình đầu tiên.")
```

Kết quả:

```text
Xin chào, mình đang học Python!
Hôm nay mình chạy chương trình đầu tiên.
```

Vì sao viết thế này?

- Dòng 1 và dòng 2 đều gọi hàm `print()`.
- Chữ nằm trong dấu nháy kép là chuỗi; dấu nháy không được in ra màn hình.
- Không có dấu `;` hay dấu gì ở cuối dòng: xuống dòng là hết câu lệnh.
- Hai lệnh `print()` liên tiếp in ra hai dòng, theo đúng thứ tự từ trên xuống.

Bên trong, theo cơ chế ở bài 000: CPython đọc `hello.py`, dịch thành bytecode
trong bộ nhớ, rồi trình thông dịch thực thi lần lượt hai lệnh `print()`.

## Cùng làm (We Do): `we_do_name_card.py`

Yêu cầu: in một tấm danh thiếp ba dòng đúng như sau:

```text
=== DANH THIẾP ===
Tên: Lan
Lớp: Python L0
```

Chép khung dưới đây vào một file mới, thay mỗi `____` bằng code của bạn rồi
chạy thử. Gợi ý: chỗ trống thứ nhất là một chuỗi, nhớ đủ hai dấu nháy; chỗ
trống thứ hai là tên hàm.

```python
print("=== DANH THIẾP ===")
print(____)
____("Lớp: Python L0")
```

Đáp án (`we_do_name_card.py`):

```python
print("=== DANH THIẾP ===")
print("Tên: Lan")
print("Lớp: Python L0")
```

Kết quả:

```text
=== DANH THIẾP ===
Tên: Lan
Lớp: Python L0
```

Điểm cần nhớ: ba lệnh `print()` chạy lần lượt từ trên xuống, mỗi lệnh in một
dòng. Thiếu dấu nháy hay gõ sai chữ hoa cũng làm kết quả lệch ngay.

## Tự làm (You Do)

Làm lần lượt từ gần ví dụ mẫu đến khác đi. Đáp án nằm trong các file cùng
tên; `run.sh` chạy và kiểm tra cả ba.

1. **`you_do_1.py`** — viết hai dòng `print()` giới thiệu tên của bạn và việc
   bạn đang học Python. Kết quả mong đợi: `Mình tên là Lan.` rồi
   `Mình đang học lập trình Python.`.

2. **`you_do_2.py`** — in ba dòng `Dòng 1`, `Dòng 2`, `Dòng 3` bằng ba lệnh
   `print()` riêng. Kết quả mong đợi: ba dòng đó, mỗi dòng một số.

3. **`you_do_3.py`** — in ba dòng `Bắt đầu`, `Python chạy file .py từ trên
   xuống dưới`, `Kết thúc` theo đúng thứ tự. Kết quả mong đợi: ba dòng đó
   theo thứ tự vừa nêu.

# Lỗi hay gặp

Bốn mục dưới đây là lỗi thật của người mới học. Ba mục đầu có file
`broken_*.py` trong `code/`; `run.sh` chạy và kiểm tra rằng cả bốn báo đúng
thông báo lỗi.

## 1. Gõ sai tên hàm `print`

Sai (`broken_typo.py`):

```python
prnt("Xin chào")
```

Lỗi thật:

```text
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

Vì sao: Python không biết `prnt` là gì. Tên hàm phải viết đúng từng chữ.
Cách sửa: đổi thành `print("Xin chào")`. Python 3.14 còn gợi ý `Did you mean:
'print'?` — hãy đọc hết dòng lỗi.

## 2. Thiếu dấu nháy đóng

Sai (`broken_missing_quote.py`):

```python
print("Xin chào)
```

Lỗi thật:

```text
SyntaxError: unterminated string literal (detected at line 1)
```

Vì sao: chuỗi mở bằng `"` nhưng không có `"` đóng. Python không biết chuỗi kết
thúc ở đâu. Cách sửa: thêm dấu nháy đóng ở cuối: `print("Xin chào")`.

## 3. Chép dấu `>>>` vào file

Nhiều bạn chép nguyên phiên REPL vào file (`broken_repl_prompt.py`):

```python
>>> print("Xin chào")
```

Lỗi thật:

```text
SyntaxError: invalid syntax
```

Vì sao: `>>>` chỉ là dấu nhắc của REPL, không phải lệnh Python. Cách sửa:
xóa `>>>` khỏi file, chỉ giữ `print("Xin chào")`. Khi đã ở trong REPL thì
không cần viết lại `>>>`; cứ gõ code sau dấu nhắc.

## 4. Chạy file mà máy không thấy file

Lệnh gõ sai tên file, hoặc terminal đang mở ở thư mục khác:

```bash
python3 helo.py
```

Lỗi thật (phần đường dẫn tuỳ máy):

```text
python3: can't open file '/home/ban/helo.py': [Errno 2] No such file or directory
```

Vì sao: Python chưa đọc dòng code nào, nó còn chưa tìm ra file. Cách sửa: so
từng chữ của tên file trong lệnh với tên file đã lưu; đúng tên rồi thì mở
terminal ngay tại thư mục chứa file và chạy lại. Đường dẫn trong dòng lỗi cho
biết máy đã tìm ở đâu.

# Tóm tắt

- Cài Python theo hệ điều hành: Windows dùng Python install manager, macOS dùng gói
  `.pkg`, Linux dùng trình quản lý gói. Kiểm tra bằng `python3 --version`.
- REPL mở bằng `python3`, có dấu nhắc `>>>`, thoát bằng `exit()`; hợp để thử nhanh.
  Chương trình thật thì viết vào file `.py` và chạy bằng `python3 ten_file.py`.
- Python chạy file từ trên xuống dưới, xong câu lệnh này mới sang câu kế tiếp.
- `print("...")` in chuỗi ra màn hình; dấu nháy không được in ra.
- `SyntaxError` bị bắt trước khi chạy; `NameError` xảy ra lúc đang chạy, khi gặp tên
  chưa định nghĩa.

Bài tiếp theo: `002-hello-world` — dùng biến để nhớ giá trị và in nhiều thứ
hơn với `print()`.
