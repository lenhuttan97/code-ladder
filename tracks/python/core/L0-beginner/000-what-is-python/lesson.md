---
title: "Python là gì? Sinh ra để làm gì, và vì sao gắn với AI"
track: python/core
level: L0
prereqs: []
status: recorded
scene3d: null
sources:
  - https://www.python.org/downloads/  # bản ổn định hiện tại 3.15.3 (8/12/2026), bản 3.14 và 3.15 vẫn được sửa lỗi
  - https://docs.python.org/3/faq/general.html  # định nghĩa Python, nguồn gốc, tên gọi, lịch sử và nhịp phát hành
  - https://docs.python.org/3/faq/design.html  # vì sao Python dùng thụt lề để nhóm câu lệnh
  - https://peps.python.org/pep-0020/  # Zen of Python: các nguyên lý thiết kế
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
  - https://arxiv.org/abs/2006.10256  # bài báo NumPy (Nature, 2020): Numeric giữa thập niên 1990, viết bằng C; NumPy hợp nhất năm 2005
  - https://arxiv.org/abs/1907.10121  # bài báo SciPy: Matrix-SIG 1995, Python điều khiển thư viện C và Fortran
  - https://arxiv.org/abs/1605.02688  # Theano: giao diện Python, tính bằng CPU/GPU, API giống NumPy
  - https://arxiv.org/abs/1603.04467  # TensorFlow (2015): lõi C++, giao diện Python và C++
  - https://arxiv.org/abs/1912.01703  # PyTorch (2019): phần lớn viết bằng C++, hiệu ứng mạng lưới của hệ sinh thái Python
  - https://arxiv.org/abs/1408.5093  # Caffe: thư viện nhận dạng ảnh viết hoàn toàn bằng C++
  - https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/  # Octoverse 2025: Python trong các repo AI mới
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nói Python là gì bằng một câu, phân biệt ngôn ngữ Python với CPython, và kể
  được cái tên Python lấy từ đâu.
- Giải thích Python sinh ra để giải bài toán gì, triết lý nào dẫn đường, và mỗi
  triết lý được thực hiện bằng cơ chế gì.
- Mô tả đường đi của một chương trình Python: từ file `.py` qua bytecode tới trình
  thông dịch.
- Giải thích vì sao Python chậm ở vòng lặp mà vẫn thành ngôn ngữ chính của AI.
- Nêu hai điểm mạnh, hai điểm yếu, và một trường hợp nên chọn ngôn ngữ khác.

# Giải thích

Đây là bài mở đầu của track `python/core`. Chưa cần biết gì trước, cũng chưa cần cài
gì. Bài này trả lời "vì sao"; bài sau mới cài và chạy.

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

Lúc viết bài, trang https://www.python.org/downloads/ ghi bản ổn định hiện tại là **Python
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

## 4. Vì sao Python gắn với AI?

Nghe có vẻ ngược đời. Huấn luyện một mô hình AI cần khối lượng tính toán khổng
lồ, còn vòng lặp Python thuần thì chậm (mục 3). Vậy sao cả ngành lại chọn Python?

### Python ra lệnh, C++ và GPU làm phần nặng

Giống như nhạc trưởng và dàn nhạc: nhạc trưởng không chơi nhạc cụ nào, chỉ ra
hiệu ai chơi lúc nào. Python là nhạc trưởng. Dàn nhạc là các thư viện viết bằng C,
C++, chạy trên CPU hoặc **GPU** (chip làm được rất nhiều phép tính cùng lúc).

Bạn viết một dòng Python "nhân hai bảng số này". Dòng đó gọi xuống phần viết bằng
C++, và hàng triệu phép nhân chạy ở đó, không đi qua vòng lặp Python. Nhóm làm
**PyTorch**, một thư viện AI rất phổ biến, cho biết phần lớn PyTorch được viết
bằng C++ để đạt hiệu năng cao. Người dùng thì chỉ thấy Python.

Vậy chỗ chậm của Python nằm ở phần ít việc, còn chỗ nhiều việc thì không chạy bằng
Python.

### Bốn nguyên nhân

1. **Mở rộng được bằng C.** Đây là mục tiêu từ năm 1989 (mục 2). Nhờ vậy, giới
   khoa học gọi được từ Python các thư viện tính toán C và Fortran đã có sẵn, không
   phải viết lại.
2. **Dễ đọc, thử nhanh.** Người làm nghiên cứu cần thử nhiều ý tưởng, sửa vài dòng
   rồi chạy lại ngay. Cú pháp gọn và REPL hợp với việc đó. Nhiều người trong số họ
   không phải lập trình viên chuyên nghiệp.
3. **Có nền tảng số học từ rất sớm.** Từ năm 1995, cộng đồng Python đã bàn và xây
   gói **Numeric** để làm việc với bảng số. **NumPy** kế thừa nó từ năm 2005. Khi AI
   bùng nổ thì nền đã có sẵn, và các thư viện AI làm theo cách dùng quen thuộc của
   NumPy.
4. **Đông người dùng lại càng đông.** Thư viện mới viết cho Python vì người dùng ở
   đó; người học chọn Python vì thư viện ở đó. Nhóm PyTorch gọi đây là hiệu ứng mạng
   lưới của hệ sinh thái Python, và nêu nó là một lý do để chọn Python.

### Các mốc nối Python với AI

| Năm | Chuyện gì | Vì sao quan trọng |
|---|---|---|
| 1995 | Nhóm Matrix-SIG ra đời, dẫn tới gói Numeric | bảng số có mặt trong Python |
| 2005 | NumPy hợp nhất Numeric và Numarray | cả cộng đồng dùng chung một nền |
| 2010 | Theano được giới thiệu | viết biểu thức bằng Python, chạy trên CPU hoặc GPU |
| 2015 | Google công bố TensorFlow | lõi C++, giao diện Python và C++ |
| 2017 | PyTorch phát hành | mô hình AI viết như một chương trình Python bình thường |

Đến năm 2025, theo báo cáo Octoverse của GitHub, gần một nửa số kho code AI mới tạo
dùng Python (582.196 kho).

### Đừng hiểu quá lên

- Python **không** được chọn vì chạy nhanh. Nó được chọn vì dễ viết và gọi được
  code nhanh.
- AI không bắt buộc phải dùng Python. Caffe, một thư viện nhận dạng ảnh nổi tiếng,
  viết bằng C++ (https://arxiv.org/abs/1408.5093). Khi bạn chỉ gọi một dịch vụ AI
  qua mạng thì JavaScript hay Java cũng làm được.
- Biết Python chưa phải là biết AI. Python là công cụ; cách mô hình học và cách
  kiểm tra kết quả là phần phải học thêm.

## 5. Lịch sử và nhịp phát triển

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

## 6. Ưu và nhược điểm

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

Bạn chưa cần hiểu từng dòng code dưới đây, chỉ cần nhìn kết quả. Cài Python xong ở
bài 001 thì quay lại chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): `loop_vs_sum.py`

Chương trình cộng năm triệu số theo hai cách: một vòng lặp viết bằng Python, và hàm
`sum()` có sẵn, mà bên trong CPython viết bằng C.

```python
import time

numbers = list(range(5_000_000))

start = time.perf_counter()
total = 0
for number in numbers:
    total = total + number
loop_ms = (time.perf_counter() - start) * 1000

start = time.perf_counter()
builtin_total = sum(numbers)
builtin_ms = (time.perf_counter() - start) * 1000

print("Hai kết quả giống nhau:", total == builtin_total)
print(f"Vòng lặp Python: {loop_ms:.0f} ms")
print(f"sum() viết bằng C: {builtin_ms:.0f} ms")
print("sum() nhanh hơn:", builtin_ms < loop_ms)
```

Kết quả trên máy viết bài (số mili giây thay đổi theo máy và theo lần chạy):

```text
Hai kết quả giống nhau: True
Vòng lặp Python: 214 ms
sum() viết bằng C: 21 ms
sum() nhanh hơn: True
```

Nhìn vào đây thấy gì?

- Hai cách cho cùng một tổng, nên chỉ khác nhau ở thời gian.
- Với `sum()`, bạn vẫn viết Python. Vòng lặp năm triệu lượt thì chạy trong C.
- Thư viện AI dùng đúng ý này ở quy mô lớn hơn nhiều: một dòng Python, phần tính nằm
  trong C++ hoặc trên GPU.

## Cùng làm (We Do): nối bài toán với cơ chế

Điền vào chỗ trống. Gợi ý: xem bảng ở mục 2 và bốn nguyên nhân ở mục 4.

1. C và shell đều dài dòng hoặc khó dùng, nên Python chọn ______, và thể hiện bằng
   cú pháp gần tiếng Anh cùng thụt lề.
2. Python cần gọi được code hệ thống, nên nó ______ bằng C. Về sau, chính điều này
   cho phép ______ chạy phần tính nặng cho AI.
3. Cái giá của việc thông dịch là ______.

Đáp án: (1) dễ đọc, viết nhanh; (2) mở rộng được, thư viện C++ và GPU; (3) vòng lặp
tính toán thuần chậm hơn C hay Java.

## Tự làm (You Do)

1. **`you_do_1_zen.py`** — file chỉ có một dòng `import this`. Chạy nó, chọn một câu
   trong Zen of Python và nói lại bằng lời của bạn.
2. Giải thích cho một người bạn, trong ba câu và không dùng chữ "bytecode", vì sao
   Python chậm mà vẫn dùng cho AI.
3. Với mỗi việc sau, chọn Python hay thứ khác, kèm một lý do: (a) đổi tên một nghìn
   file ảnh; (b) viết trình điều khiển cho card mạng; (c) thử một ý tưởng nhận dạng
   chữ viết tay.

Đáp án gợi ý cho câu 3: (a) Python, vì việc nhỏ và cần viết nhanh; (b) C hoặc Rust,
vì phải làm việc sát phần cứng; (c) Python, vì thư viện AI có sẵn và dễ thử đi thử
lại.

# Lỗi hay gặp

- **"Python đặt tên theo con rắn."** Không. Tên lấy từ nhóm hài *Monty Python's
  Flying Circus*.
- **"AI dùng Python vì Python nhanh."** Ngược lại. Python thuần chậm; phần nhanh là
  thư viện C++ và GPU mà Python gọi tới.
- **"Python không biên dịch gì cả."** CPython dịch file `.py` ra bytecode trước, rồi
  mới thông dịch. Bạn không thấy vì bước này tự động.
- **"Muốn làm AI thì chỉ cần học Python."** Python là công cụ. Còn phải học dữ liệu,
  cách mô hình học và cách kiểm tra kết quả.
- **Học theo tài liệu Python 2.** Python 2 hết hỗ trợ từ 1/1/2020. Thấy
  `print "hello"` không có ngoặc là tài liệu cũ.

# Tóm tắt

- Python là ngôn ngữ bậc cao, dễ đọc, đa mục đích; CPython là bản cài đặt phổ biến
  nhất. Tên lấy từ nhóm hài Monty Python.
- Sinh ra cuối năm 1989 ở CWI, Hà Lan, vì C thì dài dòng còn shell thì khó dùng cho
  việc quản trị hệ thống. Triết lý: dễ đọc, viết nhanh, thư viện chuẩn lớn, mở rộng
  được.
- File `.py` được dịch ra bytecode rồi trình thông dịch chạy.
- Python gắn với AI vì gọi được code C/C++ và GPU, dễ thử ý tưởng, có nền NumPy từ
  sớm, và đông người dùng nên càng nhiều thư viện.
- Cái giá: vòng lặp thuần chậm, lỗi kiểu thường lộ lúc chạy.

Bài tiếp theo: `001-install-and-run` — cài Python và chạy chương trình đầu tiên.
