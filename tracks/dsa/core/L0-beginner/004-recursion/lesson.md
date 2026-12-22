---
title: "Đệ quy: giải bài lớn bằng chính nó, nhỏ hơn một chút"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/002-stack-and-queue
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 3 Recursion: base case and recursive case (pp. 37–41), the call stack with recursion (pp. 45–49), recap p. 50
  - https://docs.python.org/3/library/sys.html#sys.getrecursionlimit
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/StackOverflowError.html
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Too_much_recursion
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Giải thích được **đệ quy** là gì: một hàm tự gọi chính nó.
- Chỉ ra được hai phần bắt buộc của mọi hàm đệ quy: **trường hợp cơ sở** và
  **trường hợp đệ quy**.
- Lần theo được **call stack** (bài 002) khi một hàm đệ quy chạy.
- Giải thích được vì sao thiếu điểm dừng gây **stack overflow**.
- So sánh được đệ quy với vòng lặp, và nhận ra khi nào đệ quy làm lặp lại việc
  đã tính.

# Giải thích

## 1. Bài toán: "Tôi đứng thứ mấy?"

Bạn đứng trong một hàng dài trước rạp phim, trời tối, không đếm được cả hàng.
Bạn muốn biết mình đứng thứ mấy. Làm sao?

Cách đơn giản: hỏi người ngay phía trước **"bạn đứng thứ mấy?"**. Người đó cũng
không biết, nên lại hỏi người phía trước nữa. Cứ thế câu hỏi truyền lên tới
**người đầu hàng**. Người đầu hàng không cần hỏi ai: "Tôi đứng thứ 1."

Rồi câu trả lời truyền ngược về:

- Người thứ hai nghe "1", cộng thêm 1, trả lời "2".
- Người thứ ba nghe "2", trả lời "3".
- … tới bạn.

Mỗi người chỉ làm **đúng một việc giống nhau**: hỏi người trước, rồi cộng 1.
Không ai phải biết cả hàng dài bao nhiêu. Đó là **đệ quy**.

## 2. Đệ quy là gì?

**Đệ quy** (recursion) là khi một hàm **tự gọi chính nó** để giải một phiên bản
**nhỏ hơn** của cùng bài toán.

Viết câu hỏi ở mục 1 thành "hàm" bằng lời:

```
viTri(người):
    nếu người đứng đầu hàng:   trả về 1                  ← trường hợp cơ sở
    ngược lại:                 trả về viTri(người phía trước) + 1   ← trường hợp đệ quy
```

Mọi hàm đệ quy đều có **hai phần**:

1. **Trường hợp cơ sở** (base case): bài đủ nhỏ để trả lời ngay, **không gọi
   lại**. Ở đây: người đầu hàng.
2. **Trường hợp đệ quy** (recursive case): gọi lại chính hàm với bài **nhỏ hơn**,
   rồi dùng kết quả. Ở đây: hỏi người phía trước (hàng ngắn đi một người).

Hai điều phải đúng thì đệ quy mới dừng:

- Mỗi lần gọi lại, bài toán phải **nhỏ đi**.
- Nhỏ dần thì **chắc chắn chạm** trường hợp cơ sở.

## 3. Thêm một ví dụ: búp bê lồng nhau

Bộ búp bê gỗ lồng nhau: mở con lớn ra thấy con nhỏ hơn, mở tiếp thấy con nhỏ
hơn nữa, tới con nhỏ nhất thì đặc, không mở được.

Hỏi: bộ này có bao nhiêu con?

```
demBupBe(con):
    nếu con đặc (không mở được):  trả về 1
    ngược lại:                    trả về 1 + demBupBe(con nằm bên trong)
```

Vẫn đúng khuôn: con đặc là trường hợp cơ sở; mở ra thấy một bộ búp bê **nhỏ
hơn** là trường hợp đệ quy.

Mẹo nhận ra bài đệ quy: **bên trong bài toán có một bài toán y hệt, chỉ nhỏ
hơn.** Hàng người bỏ đi một người vẫn là hàng người. Bộ búp bê bỏ con ngoài cùng
vẫn là bộ búp bê.

## 4. Đệ quy chạy trên call stack

Bài 002: mỗi lần gọi hàm, máy tính `push` một "hộp" chứa biến của lần gọi đó lên
**call stack**; hàm chạy xong thì `pop`, hàm bên dưới chạy tiếp đúng chỗ đang
dừng.

Đệ quy dùng đúng cơ chế đó. Lấy hàm tính tổng `1 + 2 + … + n`:

```
tong(n):
    nếu n = 1:   trả về 1
    ngược lại:   trả về n + tong(n - 1)
```

Gọi `tong(4)`:

```
gọi tong(4)  → stack: [tong(4)]                         chờ tong(3)
gọi tong(3)  → stack: [tong(4), tong(3)]                chờ tong(2)
gọi tong(2)  → stack: [tong(4), tong(3), tong(2)]       chờ tong(1)
gọi tong(1)  → stack: [tong(4), tong(3), tong(2), tong(1)]
tong(1) trả 1          → pop → [tong(4), tong(3), tong(2)]
tong(2) trả 2 + 1 = 3  → pop → [tong(4), tong(3)]
tong(3) trả 3 + 3 = 6  → pop → [tong(4)]
tong(4) trả 4 + 6 = 10 → pop → []
```

Hai pha:

- **Đi xuống**: các lần gọi chồng lên nhau, mỗi lần **đứng chờ dở dang**, mỗi
  hộp giữ **`n` riêng của nó** (4, 3, 2, 1 không đè lên nhau).
- **Đi lên**: từ trường hợp cơ sở, kết quả được trả ngược về, mỗi hộp làm nốt
  phần việc của mình rồi biến mất.

Với `tong(n)`, stack cao nhất là `n` hộp. Tức là đệ quy kiểu này tốn bộ nhớ
**`O(n)`**, trong khi vòng lặp cộng dồn chỉ cần một biến.

## 5. Quên điểm dừng: stack overflow

Nếu viết thiếu trường hợp cơ sở:

```
tongHong(n):
    trả về n + tongHong(n - 1)     ← không bao giờ dừng
```

`tongHong(4)` gọi `tongHong(3)`, rồi 2, 1, 0, −1, −2… mãi mãi. Mỗi lần gọi `push`
thêm một hộp. Call stack có giới hạn, nên tới lúc hết chỗ chương trình bị dừng:

- Python: lỗi `RecursionError`. Python mặc định chặn ở khoảng 1000 lần gọi lồng
  nhau (`sys.getrecursionlimit()` trả về `1000`).

Cũng lỗi này xảy ra khi **có** trường hợp cơ sở nhưng **bước đệ quy không tiến
về phía nó**: ví dụ gọi `tong(n + 1)` thay vì `tong(n - 1)`, hoặc gọi `tong(0)`
trong khi điểm dừng chỉ bắt `n = 1`.

Và ngay cả khi viết đúng, bài **quá lớn** (ví dụ `tong(100000)` trong Python)
vẫn có thể tràn stack, vì cần quá nhiều hộp cùng lúc.

## 6. Đệ quy hay vòng lặp?

Bài nào giải bằng đệ quy cũng giải được bằng vòng lặp (khi cần thì tự giữ một
stack riêng), và ngược lại.

| | Vòng lặp | Đệ quy |
|---|---|---|
| Tốc độ | Thường nhanh hơn một chút (không tốn công gọi hàm) | Không nhanh hơn |
| Bộ nhớ | Thường vài biến | Một hộp trên call stack cho mỗi tầng gọi |
| Dễ đọc | Tốt cho việc lặp thẳng: cộng dồn, duyệt mảng | Tốt cho cấu trúc **lồng nhau**: cây, thư mục, chia đôi bài toán |

Đệ quy **không** làm chương trình nhanh hơn; dùng nó
khi nó làm lời giải **dễ hiểu hơn**. `tong(n)` viết bằng vòng lặp là đủ. Nhưng
với bài như "đếm mọi tệp trong một thư mục, mà thư mục chứa thư mục con, thư mục
con lại chứa thư mục con…", đệ quy gọn hơn hẳn: đếm tệp ở đây, rồi gọi chính
mình cho từng thư mục con.

Đệ quy sẽ quay lại rất nhiều: **cây** (bài 005), duyệt **đồ thị** (bài 006),
**quicksort** (bài 007) đều tự nhiên nhất khi viết đệ quy.

## 7. Cẩn thận: đệ quy tính lại việc cũ

Dãy Fibonacci: 1, 1, 2, 3, 5, 8, 13… Mỗi số bằng tổng hai số đứng trước.

```
fib(n):
    nếu n = 1 hoặc n = 2:  trả về 1
    ngược lại:             trả về fib(n - 1) + fib(n - 2)
```

Mỗi lần gọi **tách thành hai** lần gọi. Vẽ các lần gọi của `fib(5)` thành cây:

```
                 fib(5)
               /        \
          fib(4)          fib(3)
         /      \         /     \
     fib(3)   fib(2)  fib(2)  fib(1)
     /    \
 fib(2) fib(1)
```

Đếm: `fib(5)` tốn **9 lần gọi**, trong đó `fib(3)` bị tính **2 lần**, `fib(2)`
bị tính **3 lần**. `n` càng lớn, việc lặp lại càng bùng nổ: mỗi khi `n` tăng 1,
số lần gọi tăng khoảng 1,6 lần. `fib(20)` đã tốn 13 529 lần gọi, trong khi chỉ
có 20 giá trị khác nhau cần tính.

Cách chữa: **nhớ kết quả đã tính** vào một bảng băm (bài 003, dùng làm cache).
Lần sau cần `fib(3)` thì tra bảng, không tính lại. Ý tưởng "đệ quy + nhớ kết
quả" này về sau là nền móng của **quy hoạch động** (dynamic programming) ở phần
LeetCode.

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): tổng các chữ số

Tính tổng các chữ số của một số: 472 cho 4 + 7 + 2 = 13. Viết bằng đệ quy.

| Bước | Quyết định | Vì sao |
|---|---|---|
| 1 | Tìm bài y hệt nhưng nhỏ hơn: bỏ chữ số cuối, 472 còn 47 | 47 vẫn là "tính tổng các chữ số", chỉ ngắn hơn |
| 2 | Trường hợp cơ sở: số có một chữ số thì trả về chính nó | Bài đủ nhỏ, không cần gọi lại |
| 3 | Trường hợp đệ quy: chữ số cuối + tổng của phần còn lại | Phần còn lại do lần gọi sau lo |
| 4 | Kiểm tra điểm dừng: mỗi lần mất một chữ số, chắc chắn còn một chữ số | Thiếu bước này dễ bị stack overflow |

```
tongChuSo(n):
    nếu n < 10:   trả về n
    ngược lại:    trả về (chữ số cuối của n) + tongChuSo(n bỏ chữ số cuối)
```

Chạy `tongChuSo(472)`:

```
tongChuSo(472)  chờ tongChuSo(47)
tongChuSo(47)   chờ tongChuSo(4)
tongChuSo(4)    trả 4
tongChuSo(47)   trả 7 + 4 = 11
tongChuSo(472)  trả 2 + 11 = 13
```

Stack cao nhất là 3 hộp, bằng số chữ số.

## Cùng làm (We Do): đếm số chữ số

`demChuSo(5083)` phải trả về 4. Điền vào chỗ trống:

```
demChuSo(n):
    nếu n < 10:   trả về ____
    ngược lại:    trả về ____ + demChuSo(____)
```

Khi chạy `demChuSo(5083)`, stack cao nhất có `____` hộp, và hộp trả kết quả đầu tiên
là `demChuSo(____)`.

Đáp án:

```
demChuSo(n):
    nếu n < 10:   trả về 1
    ngược lại:    trả về 1 + demChuSo(n bỏ chữ số cuối)
```

Stack cao nhất **4** hộp: 5083, 508, 50, 5. Hộp trả kết quả đầu tiên là
`demChuSo(5)`. Nếu bạn điền trường hợp cơ sở là "trả về `n`" thì hàm sẽ ra 5 + 3 = 8:
đó là khuôn của bài trên, không phải của bài này.

## Tự làm (You Do)

Làm bằng giấy (đáp án ở `quiz.md`, câu 6, 7, 8):

1. Viết hàm đệ quy bằng lời `luyThua(a, n)` tính `a` mũ `n` (`a × a × … × a`,
   `n` lần, với `n ≥ 0`). Đâu là trường hợp cơ sở?
2. Vẽ call stack khi gọi `luyThua(2, 3)`: lúc cao nhất có bao nhiêu hộp, mỗi hộp
   trả về số mấy?
3. Đếm số lần gọi khi chạy `fib(6)` theo định nghĩa ở mục 7.

# Khác ở Java và Node.js

- Java: lỗi `StackOverflowError`. Không có con số cố định như `1000` của Python:
  độ sâu tối đa tùy kích thước stack của luồng và mỗi hộp to bao nhiêu.
- Node.js (JavaScript): lỗi `RangeError: Maximum call stack size exceeded`.
  Độ sâu cũng tùy kích thước stack, không có giới hạn đếm sẵn như Python.

# Lỗi hay gặp

- **Quên trường hợp cơ sở.** Hàm gọi mãi tới khi tràn stack.
- **Bước đệ quy không làm bài nhỏ đi**, hoặc nhảy qua điểm dừng (gọi `n - 2` khi
  điểm dừng chỉ bắt `n = 1`, với `n` chẵn sẽ trượt qua 1 xuống 0, −2…). Kiểm tra:
  từ **mọi** đầu vào hợp lệ, có chắc chạm trường hợp cơ sở không?
- **Nghĩ đệ quy nhanh hơn vòng lặp.** Không. Nó chỉ có thể **dễ đọc** hơn, và
  tốn thêm bộ nhớ cho call stack.
- **Nghĩ các lần gọi dùng chung một biến `n`.** Mỗi lần gọi có hộp riêng, biến
  riêng.
- **Đệ quy tách nhánh mà không nhớ kết quả** (như `fib`): tính lại cùng một việc
  rất nhiều lần, chậm khủng khiếp khi `n` lớn.

# Tóm tắt

- **Đệ quy**: hàm tự gọi chính nó với một bài **nhỏ hơn** của cùng bài toán.
- Hai phần bắt buộc: **trường hợp cơ sở** (dừng, không gọi lại) và **trường hợp
  đệ quy** (gọi lại với bài nhỏ hơn).
- Mỗi lần gọi là một hộp trên **call stack**: đi xuống thì chồng lên, chạm điểm
  dừng thì trả kết quả ngược lên.
- Thiếu điểm dừng hoặc gọi quá sâu: **stack overflow** (`StackOverflowError`,
  `RecursionError`).
- Đệ quy không nhanh hơn vòng lặp; dùng khi bài toán **lồng nhau** và đệ quy làm
  lời giải dễ hiểu hơn.
- Đệ quy tách nhánh có thể **tính lại việc cũ**; nhớ kết quả vào bảng băm để chữa.
- Bài tiếp theo: `005-trees`, cấu trúc lồng nhau đầu tiên, nơi đệ quy là cách
  nghĩ tự nhiên nhất.
