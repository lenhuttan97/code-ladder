---
title: "DSA là gì? Đo tốc độ thuật toán bằng Big-O"
track: dsa/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 1 (binary search, Big O, worst case), pp. 10–19
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Nói được **cấu trúc dữ liệu** và **thuật toán** là gì bằng ví dụ đời thường.
- Giải thích được vì sao cùng một việc, cách làm khác nhau có thể nhanh chậm khác nhau
  hàng triệu lần.
- Đọc được ký hiệu **Big-O** (`O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, `O(n²)`)
  và xếp chúng từ nhanh tới chậm.
- Tự ước lượng Big-O của một cách làm đơn giản: đếm xem số bước tăng thế nào
  khi dữ liệu tăng.

# Giải thích

## 1. DSA là gì?

DSA là viết tắt của *Data Structures and Algorithms*: **cấu trúc dữ liệu và
giải thuật (thuật toán)**.

- **Thuật toán** là một dãy bước rõ ràng để giải một việc. Công thức nấu phở là
  một thuật toán: làm theo đúng các bước thì ra bát phở.
- **Cấu trúc dữ liệu** là cách **sắp xếp** dữ liệu để dùng cho tiện. Tủ quần áo
  chia ngăn theo loại, giá sách xếp theo vần, danh sách lớp xếp theo vần tên:
  đều là cấu trúc dữ liệu.

Hai thứ này luôn đi cùng nhau. Cách xếp đồ quyết định cách tìm đồ:

| Cách xếp (cấu trúc dữ liệu) | Cách tìm (thuật toán) |
|---|---|
| Quần áo vứt thành một đống | Bới từng cái một |
| Quần áo chia ngăn: áo, quần, tất | Mở đúng ngăn rồi tìm trong ngăn đó |
| Sách xếp theo vần tên tác giả | Mở giữa giá, biết đi trái hay phải |

Máy tính cũng vậy, chỉ khác là dữ liệu có thể lên tới hàng triệu, hàng tỷ món.
Khi đó chọn sai cách xếp hoặc sai cách tìm, chương trình chạy mất vài giờ thay
vì vài giây.

## 2. Hai cách tìm một cái tên

Kỳ thi tốt nghiệp có 1.000.000 thí sinh. Ban tổ chức in một cuốn **danh sách
thí sinh dày cộp, đã xếp theo vần A–Z**. Cần tìm phòng thi của
"Nguyễn Văn Minh".

**Cách 1: tìm lần lượt (tìm tuần tự).** Đọc tên thứ nhất, thứ hai, thứ ba…
cho tới khi gặp. Xui nhất là tên nằm cuối cuốn danh sách: phải đọc **1.000.000** tên.

**Cách 2: mở giữa, bỏ một nửa (tìm nhị phân).** Mở trang giữa cuốn danh sách:

1. Tên ở trang giữa bắt đầu bằng chữ "L". "N" đứng sau "L", nên nửa đầu chắc
   chắn không có. **Bỏ nửa đầu.**
2. Mở giữa nửa còn lại, so tiếp, lại bỏ một nửa.
3. Lặp lại tới khi chỉ còn một tên.

Mỗi lần so, số tên còn phải xét giảm một nửa:
1.000.000 → 500.000 → 250.000 → … → 1. Chỉ cần khoảng **20 lần** là xong,
vì chia đôi 1.000.000 khoảng 20 lần thì còn 1 (2²⁰ = 1.048.576).

| Số tên | Tìm lần lượt (xấu nhất) | Mở giữa, bỏ một nửa (xấu nhất) |
|---|---|---|
| 1.000 | 1.000 lần | 10 lần |
| 1.000.000 | 1.000.000 lần | 20 lần |
| 1.000.000.000 | 1.000.000.000 lần | 30 lần |

Mỗi lần số thí sinh tăng 1.000 lần, cách 1 cũng chậm đi 1.000 lần, còn cách 2
chỉ thêm khoảng 10 lần so. Đó là sức mạnh của thuật toán tốt.

Lưu ý điều kiện: cách 2 **chỉ dùng được khi danh sách đã xếp theo vần**. Danh sách
lộn xộn thì mở giữa chẳng cho biết gì. Cấu trúc dữ liệu (đã sắp xếp) mở đường
cho thuật toán (tìm nhị phân). Bài `007-searching-and-sorting-ideas` sẽ quay lại
chuyện này.

## 3. Vì sao không đo bằng giây?

Cùng một chương trình, chạy trên laptop cũ mất 10 giây, trên máy chủ mạnh mất
1 giây. Đo bằng giây là đo cái máy, không phải đo cách làm.

Thay vào đó ta hỏi: **khi dữ liệu lớn lên, số bước tăng theo kiểu gì?**

- Dữ liệu gấp đôi, số bước cũng gấp đôi? → tăng **tuyến tính**.
- Dữ liệu gấp đôi, số bước chỉ thêm 1? → tăng **logarit** (rất chậm, rất tốt).
- Dữ liệu gấp đôi, số bước gấp bốn? → tăng **bình phương** (rất nhanh, rất tệ).

Câu hỏi này không phụ thuộc máy nhanh hay chậm. Máy nhanh gấp 10 lần chỉ chia
thời gian cho 10, còn kiểu tăng thì vẫn y nguyên.

## 4. Big-O: ký hiệu cho "kiểu tăng"

**Big-O** viết kiểu tăng đó thành ký hiệu ngắn. `n` là kích thước dữ liệu (số
thí sinh trong danh sách, số phần tử trong danh sách).

| Big-O | Đọc là | Ví dụ đời thường |
|---|---|---|
| `O(1)` | hằng số | Lấy cuốn sách ở **ngăn số 5**: biết sẵn vị trí, đi thẳng tới |
| `O(log n)` | logarit | Tìm tên trong danh sách đã xếp vần bằng cách mở giữa |
| `O(n)` | tuyến tính | Đọc lần lượt từng tên tới khi gặp |
| `O(n log n)` | n log n | Cách sắp xếp nhanh (bài 007) |
| `O(n²)` | bình phương | Mỗi người trong lớp bắt tay **từng** người còn lại |
| `O(2ⁿ)`, `O(n!)` | mũ, giai thừa | Thử **mọi** cách xếp chỗ ngồi cho cả lớp |

Xếp từ nhanh tới chậm:

```
O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)
```

Ví dụ bắt tay: lớp 10 người thì khoảng 10 × 10 = 100 lượt (đúng ra là 45,
nhưng Big-O chỉ quan tâm kiểu tăng). Lớp 1.000 người thì khoảng 1.000.000 lượt.
Số người gấp 100 lần, số lượt gấp 10.000 lần.

## 5. Con số nói lên tất cả

Số bước (làm tròn) với ba cỡ dữ liệu:

| Big-O | n = 10 | n = 1.000 | n = 1.000.000 |
|---|---|---|---|
| `O(1)` | 1 | 1 | 1 |
| `O(log n)` | 3 | 10 | 20 |
| `O(n)` | 10 | 1.000 | 1.000.000 |
| `O(n log n)` | 33 | 10.000 | 20.000.000 |
| `O(n²)` | 100 | 1.000.000 | 1.000.000.000.000 |

Giả sử máy làm 1 tỷ bước mỗi giây (con số tròn để dễ hình dung). Với một triệu
phần tử:

- `O(n log n)`: 20 triệu bước, khoảng **0,02 giây**.
- `O(n²)`: một nghìn tỷ bước, khoảng **1.000 giây, gần 17 phút**.

Cùng một việc (ví dụ sắp xếp một triệu số), chọn sai thuật toán là chậm hơn
khoảng 50.000 lần. Mua máy nhanh gấp 10 lần cũng không cứu được.

Với dữ liệu nhỏ (`n = 10`), cách nào cũng nhanh. Big-O quan trọng khi dữ liệu
**lớn**.

## 6. Ba quy tắc khi đọc Big-O

1. **Nghĩ tới trường hợp xấu nhất.** Tìm lần lượt mà tên cần tìm nằm ngay đầu
   thì chỉ mất 1 bước, nhưng ta vẫn nói nó là `O(n)`, vì không ai hứa trước
   tên nằm ở đâu. Big-O thường được dùng để nói "tệ nhất thì cũng chỉ chậm
   đến mức này".
2. **Bỏ hằng số.** Đọc danh sách hai lượt là `2n` bước, vẫn viết `O(n)`. Khi `n`
   lên tới hàng triệu, gấp đôi không đáng kể bằng chuyện tăng tuyến tính hay
   bình phương.
3. **Chỉ giữ phần lớn nhất.** `n² + n` bước thì viết `O(n²)`. Với `n` một
   triệu, `n²` là một nghìn tỷ, còn `n` chỉ là một triệu: không đáng kể.

## 7. Không chỉ thời gian: bộ nhớ

Big-O còn dùng để đo **bộ nhớ** cần thêm. Ví dụ: muốn biết trong lớp có hai
bạn trùng ngày sinh không.

- Cách A: so từng cặp bạn. Không cần giấy nháp, nhưng mất `O(n²)` lượt so.
- Cách B: lấy một tờ giấy, ghi ngày sinh từng bạn đã hỏi; bạn mới thì xem tờ
  giấy đã có ngày đó chưa. Nhanh hơn nhiều, nhưng tờ giấy dài dần theo số bạn:
  tốn thêm `O(n)` bộ nhớ.

Đánh đổi **bộ nhớ lấy thời gian** gặp suốt khóa học này. Cách B là ý tưởng của
bảng băm (bài `003-hash-table`) và bài LeetCode đầu tiên
(`018-arrays-and-hashing`).

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): tìm bạn cao nhất lớp

Lớp có `n` bạn đứng lộn xộn. Cần tìm bạn cao nhất. Cách làm này có Big-O là gì?

| Bước | Làm gì | Vì sao |
|---|---|---|
| 1 | Gọi `n` là số bạn trong lớp | Big-O luôn nói theo kích thước dữ liệu, nên phải chọn `n` trước |
| 2 | Nhớ bạn đầu tiên, rồi so với từng bạn còn lại; ai cao hơn thì nhớ bạn đó | Các bạn đứng lộn xộn, bỏ qua ai cũng có thể bỏ sót người cao nhất |
| 3 | Đếm: 40 bạn thì so 39 lần, 80 bạn thì so 79 lần | Thử hai cỡ dữ liệu để thấy số bước tăng kiểu gì |
| 4 | Số bạn gấp đôi, số lần so gần như gấp đôi: tăng tuyến tính | Đây chính là câu hỏi ở mục 3 |
| 5 | Công thức `n − 1`, bỏ `− 1`, còn **`O(n)`** | Chỉ giữ phần lớn nhất (mục 6) |

Trước khi đọc tiếp, thử trả lời: nếu lớp đã xếp hàng từ thấp tới cao thì Big-O là
bao nhiêu? (`O(1)`: nhìn thẳng bạn cuối hàng.)

## Cùng làm (We Do): lịch thi đấu bóng đá

Giải đấu có `n` đội. Mỗi đội đá với **từng** đội khác một trận trên sân nhà. Điền
vào chỗ trống:

1. 10 đội: mỗi đội có 9 trận sân nhà, cả giải 10 × 9 = 90 trận.
2. 20 đội: cả giải 20 × `____` = `____` trận.
3. Số đội gấp 2, số trận gấp khoảng `____` lần.
4. Công thức `n × (n − 1) = n² − n`. Bỏ phần nhỏ, Big-O là `____`.

Đáp án: (2) 20 × **19** = **380** trận; (3) khoảng **4** lần (380 ÷ 90 ≈ 4,2);
(4) **`O(n²)`**. Dữ liệu gấp đôi mà số bước gấp bốn là dấu hiệu của bình phương.

## Tự làm (You Do)

Hãy tự ước lượng Big-O của các việc sau (đáp án ở cuối
`quiz.md`, câu 6):

1. Tìm chiếc áo đỏ trong một đống quần áo không xếp.
2. Mở tủ khóa số 37 trong dãy tủ có đánh số.
3. Tra một từ trong từ điển giấy.
4. Kiểm tra trong lớp có hai bạn trùng tên không, bằng cách so từng cặp.

# Lỗi hay gặp

- **Nghĩ Big-O là số giây.** Big-O nói về kiểu tăng, không nói chương trình
  chạy bao lâu. `O(n)` trên máy chậm vẫn là `O(n)`.
- **Nghĩ `O(1)` là "1 bước".** `O(1)` nghĩa là số bước **không đổi** khi dữ liệu
  lớn lên. Có thể là 1 bước, cũng có thể là 50 bước, miễn là không tăng theo `n`.
- **Quên điều kiện của tìm nhị phân.** Mở giữa chỉ có tác dụng khi dữ liệu **đã
  sắp xếp**. Danh sách lộn xộn thì phải tìm lần lượt, hoặc sắp xếp trước.
- **Dùng trường hợp may mắn để kết luận.** "Tên nằm ngay đầu nên tìm lần lượt
  nhanh lắm" là sai cách nghĩ. Hãy hỏi: tệ nhất thì sao?
- **Bỏ hằng số rồi nghĩ hằng số không bao giờ quan trọng.** Hai cách cùng
  `O(n)` vẫn có thể nhanh chậm gấp vài lần trên thực tế. Big-O để so **kiểu
  tăng**; khi hai cách cùng kiểu tăng thì phải đo thật.

# Tóm tắt

- **Cấu trúc dữ liệu** = cách xếp dữ liệu; **thuật toán** = các bước xử lý.
  Cách xếp quyết định cách tìm.
- Đo thuật toán bằng câu hỏi: **dữ liệu lớn lên thì số bước tăng thế nào?**,
  không đo bằng giây.
- Big-O từ nhanh tới chậm:
  `O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)`.
- Đọc Big-O: nghĩ trường hợp xấu nhất, bỏ hằng số, giữ phần lớn nhất.
- Big-O đo được cả thời gian lẫn bộ nhớ; nhiều lời giải tốt là **đổi bộ nhớ lấy
  thời gian**.
- Bài tiếp theo: `001-array-vs-linked-list`, hai cách xếp dữ liệu cơ bản nhất
  trong bộ nhớ máy tính.
