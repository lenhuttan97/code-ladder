---
title: "Python là gì? Cài Python và chạy chương trình đầu tiên"
track: python/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://www.python.org/downloads/  # bản ổn định hiện tại 3.15.3 (8/12/2026), bản 3.14 và 3.15 vẫn được sửa lỗi
  - https://docs.python.org/3/faq/general.html  # định nghĩa Python, nguồn gốc, tên gọi, lịch sử và nhịp phát hành
  - https://docs.python.org/3/faq/design.html  # vì sao Python dùng thụt lề để nhóm câu lệnh
  - https://peps.python.org/pep-0020/  # Zen of Python: các nguyên lý thiết kế
  - https://docs.python.org/3/using/unix.html  # cài trên Unix/Linux: dùng trình quản lý gói của hệ điều hành
  - https://docs.python.org/3/using/windows.html  # cài trên Windows: Python install manager
  - https://docs.python.org/3/using/mac.html  # cài trên macOS: gói .pkg từ python.org
  - https://docs.python.org/3/tutorial/interpreter.html  # gọi trình thông dịch, REPL, chạy script
  - https://docs.python.org/3/tutorial/modules.html#compiled-python-files  # bytecode và thư mục __pycache__
  - https://docs.python.org/3/library/dis.html  # xem bytecode của CPython bằng module dis
  - https://docs.python.org/2/whatsnew/2.0.html  # Python 2.0 phát hành 16/10/2000
  - https://docs.python.org/3/whatsnew/3.0.html  # Python 3.0 phát hành 3/12/2008
  - https://peps.python.org/pep-0373/  # Python 2 hết hỗ trợ từ 1/1/2020
  - https://peps.python.org/pep-0602/  # nhịp phát hành 12 tháng, bản mới vào tháng 10, từ Python 3.9
  - https://peps.python.org/pep-0790/  # lịch phát hành Python 3.15; 3.15.0 ngày 9/10/2026, 3.15.3 ngày 8/12/2026
  - https://peps.python.org/pep-0703/  # free-threading: bỏ GIL tùy chọn từ Python 3.13
  - https://docs.python.org/3/whatsnew/3.14.html  # Python 3.14: free-threading chính thức, JIT vẫn thử nghiệm
  - https://www.python.org/about/success/  # các dự án dùng Python trong thực tế
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nói Python là gì bằng một câu, phân biệt ngôn ngữ Python với CPython, và
  giải thích vì sao Python không phải đặt tên theo con rắn.
- Giải thích Python sinh ra để giải bài toán gì, triết lý nào dẫn đường, và
  mỗi triết lý được thực hiện bằng cơ chế gì.
- Mô tả đường đi của một chương trình Python: file `.py` được CPython dịch
  thành bytecode rồi trình thông dịch chạy bytecode đó.
- Cài Python 3.15.3 trên Windows, macOS hoặc Linux; kiểm tra bằng
  `python3 --version`; chạy file `.py` và dùng REPL.
- Đọc hai lỗi đầu tiên (`SyntaxError`, `NameError`) để biết lỗi ở dòng nào
  và sửa lại cho chạy được.

# Giải thích

Đây là bài đầu tiên của track `python/core`. Chưa cần kiến thức trước. Ta
bắt đầu từ ba câu hỏi: Python là gì, nó chạy chương trình như thế nào, và
làm sao để chạy được Python trên máy. Mọi bài sau đều cần chạy file `.py`, nên
bài này là nền tảng.

## 1. Python là gì?

**Python là một ngôn ngữ lập trình bậc cao, đa mục đích, dễ đọc; chương
trình Python thường được chạy bởi trình thông dịch CPython, đi kèm một thư
viện chuẩn lớn.**

Giống như: bạn viết công thức nấu ăn ra giấy, còn đầu bếp đọc và làm theo.
Tờ giấy là file `.py`; đầu bếp là trình thông dịch (interpreter). Máy tính
không tự hiểu tờ giấy, nên cần cài trình thông dịch trước.

Các tên hay bị dùng lẫn:

| Tên | Là gì | Trong bài này |
|---|---|---|
| Python | ngôn ngữ lập trình: cú pháp và quy tắc | code bạn viết trong file `.py` |
| CPython | bản cài đặt phổ biến nhất của Python, viết bằng C | lệnh `python3` thường chạy CPython |
| Trình thông dịch (interpreter) | chương trình đọc và chạy code Python | mở REPL hoặc chạy file `.py` |
| Thư viện chuẩn | bộ module có sẵn đi kèm: `math`, `random`, `json`, `os`, … | không cần cài thêm khi dùng |
| PyPI | kho gói bên thứ ba, cài bằng `pip` hoặc `uv` | học ở bài 022–023 |

Python được Guido van Rossum đặt tên theo nhóm hài *Monty Python's Flying
Circus*, không phải theo con rắn. Trang FAQ chính thức ghi rõ lý do: ông muốn
một cái tên ngắn, dễ nhớ và hơi bí ẩn.

Trang https://www.python.org/downloads/ đang ghi bản ổn định hiện tại là **Python
3.15.3** (phát hành 8/12/2026). Bản 3.14 và 3.15 đều vẫn được sửa lỗi. Code
trong track này được chạy và kiểm tra trên **Python 3.14.4**.

## 2. Triết lý: Python sinh ra để giải bài toán gì?

Muốn hiểu một ngôn ngữ, hãy hỏi ba câu: **nó sinh ra để giải bài toán nào?
Từ bài toán đó rút ra triết lý gì? Và nó dùng cơ chế gì để thực hiện triết lý
ấy?**

### Bối cảnh: bài toán cuối năm 1989

Cuối năm 1989, Guido van Rossum làm việc tại CWI (Hà Lan), trong nhóm hệ điều
hành Amoeba. Nhóm cần một cách tốt hơn để làm quản trị hệ thống: viết bằng C
thì dài và nặng, viết bằng shell (như Bourne shell) thì khó gọi các hàm của
Amoeba và khó xử lý lỗi.

Ông đã có kinh nghiệm với ngôn ngữ ABC và thấy ABC dễ đọc nhưng không mở rộng
được. Ông muốn một ngôn ngữ kịch bản (scripting language) có cú pháp gần ABC,
gọi được lời gọi hệ thống của Amoeba, và **mở rộng được** để dùng chung, không
bị khóa vào một hệ điều hành. Trong kỳ nghỉ Giáng sinh năm 1989, ông bắt tay
viết bản đầu tiên. Đến tháng 2/1991, sau hơn một năm phát triển, ông đăng
Python lên Usenet.

### Từ bài toán đến triết lý, từ triết lý đến cơ chế

Các nguyên lý thiết kế được tóm tắt trong **Zen of Python** (PEP 20), gồm những
câu như *Readability counts* (tính dễ đọc quan trọng), *Simple is better than
complex* (đơn giản hơn phức tạp), *Explicit is better than implicit* (rõ ràng
hơn ngầm hiểu). Bảng dưới nối bài toán ban đầu với triết lý và cơ chế cụ thể:

| Bài toán | Triết lý | Python thực hiện bằng cơ chế gì |
|---|---|---|
| Viết quản trị hệ thống dài dòng bằng C hoặc khó bằng shell | **Dễ đọc, viết nhanh** | Cú pháp gần tiếng Anh, ít dấu câu; **thụt lề** tạo khối lệnh thay vì dấu ngoặc nhọn; chạy tương tác trong REPL để thử ngay từng dòng |
| Không biết trước kiểu dữ liệu của một giá trị lúc viết code | **Linh hoạt, động (dynamic)** | Biến không cần khai báo kiểu; giá trị mang kiểu, kiểm tra lúc chạy; kiểu có thể đổi khi gán lại |
| Phải tự cài nhiều công cụ cho việc thường ngày | **Thư viện chuẩn lớn** ("pin đi kèm") | Có sẵn module xử lý chuỗi, biểu thức chính quy, mạng, JSON, file, kiểm thử, hệ điều hành; chỉ cần `import` |
| Cần ghép Python với code C/C++ và thư viện hệ thống | **Mở rộng được** | C API cho phép viết module mở rộng bằng C/C++; gọi được lời gọi hệ thống và thư viện ngoài |
| Muốn chạy trên Linux, macOS, Windows | **Di động (portable)** | Cùng một file `.py` chạy trên nhiều hệ điều hành; CPython có sẵn bản cài cho các hệ phổ biến |
| Muốn thử ý tưởng nhanh rồi viết thành chương trình | **Tương tác (interactive)** | REPL đọc–đánh giá–in–lặp: gõ một dòng, nhận kết quả ngay; file `.py` chạy từ trên xuống dưới |

### Cái giá của triết lý

Không có lựa chọn nào miễn phí. Mỗi cơ chế ở trên đều có giá:

| Cơ chế | Cái giá |
|---|---|
| Thông dịch, không khai báo kiểu | Thường chậm hơn ngôn ngữ biên dịch như C hay Java ở vòng lặp tính toán nặng; lỗi kiểu thường chỉ lộ lúc chạy |
| Linh hoạt, dynamic | Nhiều lỗi phải chờ đến lúc chạy mới thấy (`NameError`, `TypeError`); cần viết test để bắt lỗi sớm |
| Thư viện chuẩn rộng, PyPI đồ sộ | Nhiều lựa chọn thư viện; quản lý phiên bản và môi trường ảo dễ rối nếu không có quy ước |
| GIL (Global Interpreter Lock) trong bản mặc định | Tại một thời điểm chỉ một luồng chạy bytecode, nên tác vụ tính toán nặng khó tận dụng nhiều nhân bằng thread |
| Gần với hệ điều hành và C | Không phải lựa chọn chính cho driver, nhân hệ điều hành hay code đòi độ trễ cực thấp |

Python vẫn tiếp tục giảm cái giá đó: từ Python 3.13 có bản **free-threaded**
(tắt GIL) và **JIT** (Just-In-Time) thử nghiệm; Python 3.14 đưa free-threading
thành chính thức, còn JIT vẫn đang thử nghiệm. Bản mặc định vẫn dùng GIL, nên
người mới chưa cần quan tâm đến hai thứ này.

## 3. Python biên dịch và chạy như thế nào?

### Một bước nhớ, nhiều bước bên trong

```
hello.py ──(CPython dịch khi nạp)──> bytecode ──(trình thông dịch)──> kết quả
(mã nguồn)                         (trong bộ nhớ hoặc .pyc)
```

Khác với Java phải gọi `javac` rồi mới gọi `java`, người dùng Python thường
chỉ gõ `python3 hello.py`. Nhưng bên trong vẫn có hai bước:

1. **Biên dịch**: CPython đọc mã nguồn `.py`, kiểm tra cú pháp, rồi dịch thành
   **bytecode**. Bytecode không phải mã máy của CPU; nó là các lệnh cho trình
   thông dịch CPython. Nếu có lỗi cú pháp, bước này dừng ngay trước khi chạy.
2. **Thông dịch**: trình thông dịch đọc từng lệnh bytecode và thực hiện nó.

### File `.pyc` và thư mục `__pycache__`

Để lần sau nạp nhanh hơn, khi một **module được import**, CPython lưu bytecode
vào thư mục `__pycache__`, ví dụ `__pycache__/tien_ich.cpython-314.pyc`. Python
kiểm tra ngày sửa của file `.py` để biết bản `.pyc` còn mới hay không và tự
dịch lại khi cần. File `.pyc` độc lập với kiến trúc máy, nên cùng một thư viện
dùng được trên nhiều máy.

Hai điều người mới hay nhầm:

- File `.py` chạy trực tiếp bằng `python3 hello.py` được dịch lại mỗi lần và
  không được lưu thành `.pyc`. Chỉ module được import mới có cache `.pyc`.
- File `.pyc` giúp **nạp nhanh hơn**, không làm chương trình chạy nhanh hơn.

Bytecode là chi tiết cài đặt của CPython: nó có thể đổi giữa các phiên bản
Python. Module `dis` trong thư viện chuẩn cho xem bytecode khi muốn tìm hiểu
sâu, nhưng người mới không cần đọc bytecode để lập trình.

### Bộ nhớ và tốc độ

Python tự quản lý bộ nhớ: bạn tạo giá trị và đối tượng, không tự cấp phát hay
giải phóng như C. CPython dùng đếm tham chiếu kết hợp bộ dọn rác để thu hồi
những đối tượng không còn dùng.

Vì bytecode được thông dịch, vòng lặp tính toán thuần trong Python thường
chậm hơn C hay Java. Cách thực tế để xử lý là dùng thư viện viết bằng C bên
dưới (như thư viện số, xử lý ảnh, học máy) hoặc gọi code C/C++ qua phần mở
rộng. Từ Python 3.13, CPython còn có JIT thử nghiệm để dịch đoạn code chạy
nhiều thành mã máy, nhưng tính đến 3.14 nó vẫn là thử nghiệm.

## 4. Cài Python và kiểm tra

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

## 5. Hai cách chạy code Python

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

## 6. Lịch sử và nhịp phát triển

- **1989**: Guido van Rossum bắt đầu viết Python trong kỳ nghỉ Giáng sinh, tại
  CWI (Hà Lan), để thay C và shell trong công việc quản trị hệ thống Amoeba.
- **2/1991**: sau hơn một năm phát triển, ông đăng Python lên Usenet. Đây là
  mốc Python ra mắt công chúng.
- **16/10/2000**: **Python 2.0** ra đời, có kiểu chuỗi Unicode, list
  comprehension, garbage collector cho chu trình tham chiếu.
- **3/12/2008**: **Python 3.0** ra đời, cố ý phá vỡ tương thích để làm sạch
  ngôn ngữ (ví dụ `print` thành hàm `print()`). Hai nhánh 2.x và 3.x cùng tồn
  tại nhiều năm.
- **1/1/2020**: Python 2 hết hỗ trợ (PEP 373); bản cuối là 2.7.18.
- **Từ Python 3.9 (2020)**: chuyển sang nhịp phát hành **12 tháng**, bản
  feature mới vào tháng 10 hằng năm (PEP 602), thay vì 18 tháng.
- **Python 3.13 (2024)**: có bản free-threading tùy chọn (PEP 703) và JIT thử
  nghiệm.
- **Python 3.14 (7/10/2025)**: free-threading được hỗ trợ chính thức; JIT vẫn
  thử nghiệm.
- **Python 3.15.0 (9/10/2026)**: bản feature mới theo nhịp năm; bản sửa lỗi
  **3.15.3** phát hành ngày 8/12/2026 (PEP 790). Đây là bản ổn định lúc viết
  bài.

Python vẫn ra bản mới đều đặn và vẫn tương thích ngược trong nhánh 3.x: code
3.x cũ phần lớn chạy được trên 3.15.

## 7. Vì sao dùng Python, ưu và nhược điểm

Python có mặt trong web backend, phân tích dữ liệu, học máy và AI, tự động
hóa, khoa học tính toán, giáo dục và viết công cụ ghép các hệ thống. Trang
https://www.python.org/about/success/ liệt kê các dự án thực tế ở khoa học,
phim ảnh, y tế, giáo dục và chính phủ.

| Ưu điểm | Nhược điểm (cái giá tương ứng) |
|---|---|
| Ngắn gọn, dễ đọc, viết nhanh | Chậm hơn C/Java ở vòng lặp tính toán thuần; JIT còn thử nghiệm |
| Thư viện chuẩn lớn, cài xong dùng ngay | Thêm thư viện ngoài cần quản lý phiên bản và môi trường ảo (bài 022–023) |
| Dynamic typing linh hoạt, ít mã mẫu | Lỗi kiểu thường lộ lúc chạy; phải test và có thể cần kiểm tra kiểu (bài 038) |
| REPL tốt, phù hợp học và thử ý tưởng | Dễ viết code nhanh mà thiếu cấu trúc nếu không rèn quy ước |
| Mở rộng được bằng C/C++, ghép hệ thống tốt | Không hợp driver, nhân hệ điều hành hay độ trễ cực thấp |
| Cộng đồng và hệ sinh thái rất lớn | Bản mặc định còn GIL, đa luồng CPU-bound kém hiệu quả; free-threaded vẫn tùy chọn |

**Khi nào chọn Python?** Học lập trình, tự động hóa, xử lý dữ liệu, AI, web
backend, công cụ nội bộ và các dự án cần ra kết quả nhanh.

**Khi nào cân nhắc thứ khác?** Hệ điều hành, driver, game engine cần hiệu
năng sát máy (C, C++, Rust); giao diện web phía trình duyệt (JavaScript,
TypeScript).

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

Điều xảy ra theo cơ chế ở mục 3: CPython đọc `hello.py`, dịch thành bytecode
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

# Tóm tắt

- Python là ngôn ngữ lập trình bậc cao, dễ đọc, đa mục đích; CPython là bản
  cài đặt phổ biến nhất. Tên Python lấy từ nhóm hài *Monty Python's Flying
  Circus*, không phải con rắn.
- Python sinh ra từ bài toán quản trị hệ thống Amoeba (1989–1991, Guido van
  Rossum, CWI): cần ngôn ngữ dễ viết hơn C/shell, gọi được hệ thống và mở
  rộng được. Triết lý: dễ đọc, viết nhanh, thư viện chuẩn lớn, mở rộng được.
- CPython tự động dịch file `.py` thành bytecode rồi thông dịch. Module được
  import lưu cache vào `__pycache__/*.pyc`; file chạy trực tiếp thì không.
- Lịch sử: 1991 công bố, 2000 Python 2.0, 2008 Python 3.0, 2020 hết hỗ trợ
  Python 2, từ 3.9 mỗi năm một bản vào tháng 10. Bản ổn định lúc viết bài là
  3.15.3 (8/12/2026); máy học dùng 3.14.4.
- Cài Python theo hệ điều hành: Windows dùng Python install manager, macOS
  dùng gói `.pkg`, Linux dùng trình quản lý gói. Kiểm tra bằng
  `python3 --version`; chạy file bằng `python3 ten_file.py`.
- REPL mở bằng `python3`, có dấu nhắc `>>>`, thoát bằng `exit()`; file `.py`
  thì không có `>>>`. `print("...")` in chuỗi ra màn hình.
- `SyntaxError` là lỗi cú pháp, bị bắt trước khi chạy; `NameError` xảy ra lúc
  đang chạy khi gặp tên chưa định nghĩa.

Bài tiếp theo: `002-hello-world` — dùng biến để nhớ giá trị và in nhiều thứ
hơn với `print()`.
