---
title: "Cài Python và chạy chương trình đầu tiên"
track: python/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://www.python.org/downloads/  # bản ổn định hiện tại 3.15.3 (8/12/2026), bản 3.14 và 3.15 vẫn được sửa lỗi
  - https://docs.python.org/3/using/unix.html  # cài trên Unix/Linux: dùng trình quản lý gói của hệ điều hành
  - https://docs.python.org/3/using/windows.html  # cài trên Windows: Python install manager
  - https://docs.python.org/3/using/mac.html  # cài trên macOS: gói .pkg từ python.org
  - https://docs.python.org/3/tutorial/interpreter.html
  - https://www.manning.com/books/the-quick-python-book-second-edition  # The Quick Python Book 2nd ed., ch. 2 Getting started (pp. 10–17)
  - https://nostarch.com/automatestuff  # Automate the Boring Stuff with Python, ch. 1 Python Basics, interactive shell (pp. 13–16)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Kiểm tra Python đã cài trên máy bằng `python3 --version` và biết cách cài
  Python 3.15.3 trên Windows, macOS hoặc Linux.
- Chạy một file `.py` bằng lệnh `python3 ten_file.py` và giải thích Python
  chạy file từ trên xuống dưới.
- Mở REPL bằng `python3`, thoát bằng `exit()`, và phân biệt REPL với file script.
- Đọc ba lỗi đầu tiên (`SyntaxError`, `NameError`) để biết lỗi nằm ở dòng nào
  và sửa lại cho chạy được.

# Giải thích

Đây là bài đầu tiên của track `python/core`. Chưa cần kiến thức trước. Ta
bắt đầu từ việc làm sao cho Python chạy được trên máy, rồi chạy chương trình
nhỏ nhất. Mọi bài sau đều cần chạy file `.py`, nên bài này là nền tảng.

## 1. Python là gì và vì sao cần cài

**Python** là một ngôn ngữ lập trình. Bạn viết chỉ dẫn bằng tiếng Anh dễ đọc
vào một file văn bản có đuôi `.py`. **Chương trình Python** (còn gọi là
**interpreter**, trình thông dịch) đọc file đó và làm theo chỉ dẫn.

Hãy tưởng tượng bạn viết một công thức nấu ăn ra giấy. Tờ giấy là file `.py`;
đầu bếp đọc và làm theo là interpreter. Máy tính không tự hiểu tờ giấy, nên
cần cài đầu bếp trước.

Trang chủ https://www.python.org/downloads/ ngày 20/12/2026 ghi bản ổn định
hiện tại là **Python 3.15.3** (phát hành 8/12/2026). Bản 3.14 và 3.15 đều vẫn
được sửa lỗi. Máy dùng để học trong repo này cài **Python 3.14.4**; code trong
bài chạy được trên cả 3.14 và 3.15.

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
hoặc "not recognized", Python chưa có trong PATH; cài lại và chọn thêm tùy
chọn thêm vào PATH, hoặc mở terminal mới.

## 2. Hai cách chạy code Python

Có hai nơi để gõ code:

1. **REPL** (viết tắt của Read–Eval–Print Loop): gõ `python3` rồi Enter.
   Dấu nhắc `>>>` hiện ra. Mỗi lần Enter, Python chạy ngay dòng vừa gõ. Đây
   là nơi thử nhanh một phép tính hoặc một lệnh. Thoát bằng `exit()` (hoặc
   Ctrl-D trên macOS/Linux, Ctrl-Z rồi Enter trên Windows).
2. **File script**: viết nhiều dòng vào file `ten_file.py`, lưu lại, rồi chạy
   bằng `python3 ten_file.py`. Đây là cách viết chương trình thật.

Quy tắc quan trọng: trong file `.py` **không gõ dấu `>>>`**. Dấu đó là của
REPL, không phải cú pháp Python. Nếu chép cả `>>>` vào file, Python sẽ báo
`SyntaxError`.

## 3. Chương trình chạy thế nào

Python đọc file từ trên xuống dưới, chạy từng câu lệnh một, xong câu này mới
sang câu kế tiếp. Một **câu lệnh** là một chỉ dẫn như `print("Xin chào")`.
**Chuỗi** (string) là đoạn chữ đặt trong dấu nháy kép `"..."` hoặc nháy đơn
`'...'`. **Hàm** `print()` in giá trị ra màn hình.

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

## Cùng làm (We Do): `we_do_name_card.py`

Yêu cầu: in một tấm danh thiếp ba dòng đúng như sau:

```text
=== DANH THIẾP ===
Tên: Lan
Lớp: Python L0
```

Gợi ý: mỗi dòng là một lệnh `print()` với chuỗi trong dấu nháy kép. Dòng đầu
đã cho sẵn; hãy tự viết hai dòng còn lại vào file trước khi xem đáp án.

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

Ba đoạn dưới đây là lỗi thật của người mới học. Mỗi đoạn có file
`broken_*.py` trong `code/`; `run.sh` chạy và kiểm tra rằng nó báo đúng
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

## 3. Chạy nhầm lỗi do chép dấu `>>>` vào file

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

# Tóm tắt

- Python là ngôn ngữ lập trình; interpreter đọc và chạy file `.py` từ trên
  xuống dưới.
- Cài Python theo hệ điều hành: Windows dùng Python install manager, macOS
  dùng gói `.pkg`, Linux dùng trình quản lý gói. Bản ổn định hiện tại là
  3.15.3, còn máy khóa học dùng 3.14.4.
- Kiểm tra bằng `python3 --version`; chạy file bằng `python3 ten_file.py`.
- REPL mở bằng `python3`, có dấu nhắc `>>>`, thoát bằng `exit()`; file `.py`
  thì không có `>>>`.
- `print("...")` in chuỗi ra màn hình. Đọc thông báo `SyntaxError` và
  `NameError`: chúng chỉ dòng và chỗ sai để sửa.

Bài tiếp theo: `002-hello-world` — dùng biến để nhớ giá trị và in nhiều thứ
hơn với `print()`.
