---
title: "Tìm kiếm và sắp xếp: vì sao có cách nhanh, có cách chậm"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/000-what-is-dsa-and-big-o
  - tracks/dsa/core/L0-beginner/004-recursion
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 1 binary search, simple vs binary search run times (pp. 1–20); ch. 2 selection sort (pp. 32–36); ch. 4 divide and conquer, quicksort, worst vs average case (pp. 51–72)
  - https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/  # CLRS 3rd ed., §2.1 Insertion sort (pp. 16–22, best/worst case pp. 26–28); §2.3.1 divide and conquer (pp. 30–31); ch. 7 Quicksort, §7.1–7.3 (pp. 170–181)
  - https://docs.python.org/3/library/bisect.html
  - https://docs.python.org/3/howto/sorting.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Nhắc lại được **tìm nhị phân** và hai điều kiện của nó: dữ liệu **đã sắp xếp**
  và **nhảy được tới giữa**.
- Chạy được bằng tay **selection sort** và **insertion sort**, và giải thích vì
  sao chúng tốn `O(n²)`.
- Nêu được ba bước **chia để trị** và chạy được **quicksort** bằng tay.
- Giải thích vì sao quicksort thường `O(n log n)` nhưng có lúc rơi xuống `O(n²)`.
- Chọn được khi nào nên sắp xếp trước rồi tìm nhị phân, khi nào cứ tìm lần lượt.

# Giải thích

## 1. Nhắc lại: tìm nhị phân cần dữ liệu đã sắp xếp

Bài 000: tìm một cái tên trong danh sách 1.000.000 thí sinh đã xếp theo vần, mỗi
lần mở giữa và bỏ một nửa, chỉ cần khoảng **20 lần** so. Tìm lần lượt thì xấu nhất
phải đọc cả 1.000.000 tên. Tìm nhị phân tốn `O(log n)`, tìm lần lượt tốn `O(n)`.

Ví dụ nhỏ: tìm 42 trong dãy đã sắp xếp `[3, 10, 18, 29, 33, 42, 55, 71]`:

1. Xem phần tử giữa: 29. 42 > 29 → bỏ nửa trái, còn `[33, 42, 55, 71]`.
2. Xem phần tử giữa: 42. Thấy. Chỉ 2 lần so.

(Khi còn số phần tử chẵn thì có hai phần tử "giữa"; chọn bên trái hay bên phải
đều được, miễn nhất quán.)

Tìm nhị phân cần **hai** điều kiện:

- Dữ liệu **đã sắp xếp**. Dãy lộn xộn thì xem phần tử giữa chẳng cho biết nên bỏ
  nửa nào.
- **Nhảy thẳng được tới phần tử giữa**: mảng làm được (đọc theo chỉ số, `O(1)`,
  bài 001), còn danh sách liên kết thì phải đi từng nút từ `head` mới tới giữa,
  mất hết lợi thế. Cây nhị phân tìm kiếm (bài 005) là cách mang ý tưởng "bỏ một
  nửa" sang dữ liệu dạng nút.

Vậy muốn tìm nhanh thì trước hết phải **sắp xếp**. Sắp xếp thế nào cho nhanh?

## 2. Selection sort: mỗi lượt chọn phần tử nhỏ nhất

Lớp thể dục xếp hàng theo chiều cao. Thầy làm thế này: nhìn cả hàng, chọn bạn
**thấp nhất**, cho đứng đầu. Nhìn những bạn còn lại, chọn bạn thấp nhất, cho đứng
thứ hai. Cứ thế tới hết. Đó là **selection sort** (sắp xếp chọn).

Với dãy `[29, 10, 14, 37, 13]`:

| Lượt | Tìm nhỏ nhất trong phần chưa xếp | Dãy sau lượt (phần đã xếp in đậm) |
|---|---|---|
| 1 | 10 (trong 5 số) | **10**, 29, 14, 37, 13 |
| 2 | 13 (trong 4 số) | **10, 13**, 14, 37, 29 |
| 3 | 14 (trong 3 số) | **10, 13, 14**, 37, 29 |
| 4 | 29 (trong 2 số) | **10, 13, 14, 29, 37** |

Mỗi lượt chọn xong thì đổi chỗ phần tử nhỏ nhất với phần tử đầu phần chưa xếp.

Tốn bao nhiêu? Lượt 1 xét `n` số, lượt 2 xét `n − 1`, … tổng khoảng
`n + (n − 1) + … + 1 ≈ n²/2`. Bỏ hằng số `1/2` (bài 000): **`O(n²)`**.
Tệ hơn nữa: dãy **đã sắp xếp sẵn** vẫn tốn đúng chừng ấy, vì
lượt nào cũng phải xét hết phần còn lại mới chắc ai nhỏ nhất.

## 3. Insertion sort: chèn từng phần tử vào chỗ đúng

Cách khác: xếp sách lên kệ theo số tập. Lấy từng cuốn trong chồng, nhìn các cuốn
**đã xếp trên kệ** từ phải sang trái, đẩy cuốn lớn hơn sang một bên, **chèn** cuốn
mới vào đúng chỗ. Đó là **insertion sort** (sắp xếp chèn).

Với dãy `[29, 10, 14, 37, 13]` (phần đã xếp in đậm):

| Lấy ra | Chèn vào phần đã xếp | Dãy sau bước |
|---|---|---|
| — | | **29**, 10, 14, 37, 13 |
| 10 | trước 29 | **10, 29**, 14, 37, 13 |
| 14 | giữa 10 và 29 | **10, 14, 29**, 37, 13 |
| 37 | cuối, chỉ so 1 lần | **10, 14, 29, 37**, 13 |
| 13 | giữa 10 và 14, đẩy 3 số sang phải | **10, 13, 14, 29, 37** |

- **Xấu nhất**: dãy xếp **ngược** (giảm dần). Mỗi phần tử mới đều phải đi về tận
  đầu: `O(n²)`.
- **Tốt nhất**: dãy **đã sắp xếp**. Mỗi phần tử chỉ so một lần là thấy đã đúng
  chỗ: `O(n)`.

Insertion sort vì vậy hợp với dãy **gần như đã sắp xếp** (thêm vài phần tử mới vào
cuối danh sách đã xếp). Nhưng nói chung nó vẫn là `O(n²)`.

## 4. Chia để trị

Bài 004: bài toán chứa một bài y hệt nhỏ hơn thì nghĩ tới đệ quy. **Chia để trị**
(divide and conquer) là cách dùng đệ quy để giải bài lớn, qua ba bước:

1. **Chia**: tách bài thành các bài nhỏ hơn cùng loại.
2. **Trị**: giải từng bài nhỏ bằng đệ quy; bài đủ nhỏ (trường hợp cơ sở) thì
   giải ngay.
3. **Gộp**: ghép lời giải các bài nhỏ thành lời giải bài lớn.

Với sắp xếp, trường hợp cơ sở rất dễ: dãy **rỗng hoặc 1 phần tử** thì đã sắp xếp
sẵn, không phải làm gì.

## 5. Quicksort: chọn một mốc, chia hai phe

Chia một xấp bài kiểm tra theo điểm:

1. Rút đại một bài làm **mốc** (pivot), ví dụ bài 6 điểm.
2. Chia xấp còn lại thành hai chồng: **thấp hơn hoặc bằng** 6 điểm bên trái,
   **cao hơn** 6 điểm bên phải. Bước này gọi là **phân hoạch** (partition).
3. Xếp riêng chồng trái, xếp riêng chồng phải (cùng cách đó: đệ quy).
4. Ghép: chồng trái + mốc + chồng phải. Xong, không cần gộp gì thêm.

Đó là **quicksort**. Chạy với `[33, 10, 55, 71, 29, 3, 18, 42]`, lấy phần tử
**đầu tiên** làm mốc:

```
[33, 10, 55, 71, 29, 3, 18, 42]        mốc 33
├── trái  [10, 29, 3, 18]              mốc 10
│   ├── trái  [3]                      1 phần tử: xong
│   └── phải  [29, 18]                 mốc 29
│       ├── trái  [18]                 xong
│       └── phải  []                   xong
└── phải  [55, 71, 42]                 mốc 55
    ├── trái  [42]                     xong
    └── phải  [71]                     xong
```

Ghép ngược lên: `[3] + 10 + [18, 29]` = `[3, 10, 18, 29]`; `[42] + 55 + [71]` =
`[42, 55, 71]`; cuối cùng `[3, 10, 18, 29] + 33 + [42, 55, 71]` =
`[3, 10, 18, 29, 33, 42, 55, 71]`.

## 6. Quicksort nhanh hay chậm là nhờ cái mốc

Nhìn cây chia ở mục 5 theo **tầng**:

- Mỗi tầng, phân hoạch đi qua mỗi phần tử khoảng một lần: tầng nào cũng tốn
  `O(n)`.
- Số tầng phụ thuộc vào mốc.

**Mốc tốt** (rơi gần giữa): mỗi lần chia đôi, giống tìm nhị phân, chỉ khoảng
`log n` tầng. Tổng: **`O(n log n)`**.

**Mốc tệ** (luôn là số nhỏ nhất hoặc lớn nhất): một phe rỗng, phe kia chỉ bớt
được đúng một phần tử. Có tới khoảng `n` tầng. Tổng: **`O(n²)`**, chậm như
selection sort. Chuyện này xảy ra đúng lúc ta không ngờ: dãy **đã sắp xếp sẵn**
`[1, 2, 3, …, 8]` mà lấy phần tử đầu làm mốc thì mốc nào cũng là số nhỏ nhất,
cây chia thành một nhánh dài 7 tầng.

Cách chữa: chọn mốc **ngẫu nhiên**. Khi đó không có dãy đầu vào nào cố định luôn
làm quicksort chậm, và thời gian **trung bình** là `O(n log n)`.
Thêm nữa, quicksort xếp ngay trong mảng, không cần mảng phụ lớn, và hằng số nhỏ,
nên ngoài đời nó thường rất nhanh.

Có một thuật toán chia để trị khác luôn `O(n log n)` kể cả xấu nhất: **merge sort**
(chia đôi, xếp mỗi nửa, rồi trộn hai nửa đã xếp). Đổi lại, nó cần thêm bộ nhớ để
trộn. Phần B (bài 013) sẽ cài cả bốn cách: selection, insertion, merge, quick.

## 7. So sánh

| Thuật toán | Tốt nhất | Trung bình | Xấu nhất | Ghi chú |
|---|---|---|---|---|
| Tìm lần lượt | `O(1)` | `O(n)` | `O(n)` | Không cần sắp xếp |
| Tìm nhị phân | `O(1)` | `O(log n)` | `O(log n)` | Cần đã sắp xếp + nhảy tới giữa |
| Selection sort | `O(n²)` | `O(n²)` | `O(n²)` | Luôn chậm, kể cả dãy đã xếp |
| Insertion sort | `O(n)` | `O(n²)` | `O(n²)` | Nhanh khi dãy gần như đã xếp |
| Quicksort | `O(n log n)` | `O(n log n)` | `O(n²)` | Chọn mốc ngẫu nhiên để tránh xấu nhất |
| Merge sort | `O(n log n)` | `O(n log n)` | `O(n log n)` | Tốn thêm bộ nhớ |

**Sắp xếp rồi tìm, hay cứ tìm lần lượt?** Sắp xếp tốn `O(n log n)`, đắt hơn một lần
tìm lần lượt (`O(n)`). Chỉ tìm **một lần** thì cứ tìm lần lượt. Phải tìm **nhiều
lần** trên cùng dữ liệu (tra danh sách thí sinh cả ngày) thì sắp xếp một lần, rồi
mỗi lần tìm chỉ tốn `O(log n)`. Còn nếu chỉ cần hỏi "có hay không" theo khóa thì
bảng băm (bài 003) còn nhanh hơn nữa.

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): quicksort với `[6, 2, 8, 4, 9]`

Lấy phần tử đầu làm mốc.

| Bước | Dãy đang xét | Mốc | Trái (≤ mốc) | Phải (> mốc) | Vì sao |
|---|---|---|---|---|---|
| 1 | `[6, 2, 8, 4, 9]` | 6 | `[2, 4]` | `[8, 9]` | Giữ nguyên thứ tự gặp, chưa cần xếp bên trong |
| 2 | `[2, 4]` | 2 | `[]` | `[4]` | Hai phe đều đủ nhỏ: trường hợp cơ sở |
| 3 | `[8, 9]` | 8 | `[]` | `[9]` | Như bước 2 |

Ghép từ dưới lên, luôn theo khuôn trái + mốc + phải:

- `[] + 2 + [4]` = `[2, 4]`
- `[] + 8 + [9]` = `[8, 9]`
- `[2, 4] + 6 + [8, 9]` = `[2, 4, 6, 8, 9]`

Vì sao ghép xong là đúng thứ tự mà không phải so lại? Vì mọi số bên trái đã không lớn
hơn mốc, mọi số bên phải đã lớn hơn mốc ngay từ bước chia.

## Cùng làm (We Do): insertion sort với `[5, 2, 8, 1]`

Phần đã xếp in đậm. Điền vào chỗ trống:

| Lấy ra | Chèn vào phần đã xếp | Dãy sau bước |
|---|---|---|
| — | | **5**, 2, 8, 1 |
| 2 | trước 5 | **2, 5**, 8, 1 |
| 8 | `____`, chỉ so `____` lần | `____` |
| 1 | `____`, đẩy `____` số sang phải | `____` |

Bước nào tốn công nhất, và vì sao?

Đáp án: lấy 8, chèn ở **cuối**, so **1** lần, dãy thành **2, 5, 8**, 1. Lấy 1, chèn ở
**đầu**, đẩy **3** số, dãy thành **1, 2, 5, 8**. Bước cuối tốn công nhất vì 1 nhỏ hơn
mọi số đã xếp nên phải đi hết phần đã xếp; nếu bước nào cũng như vậy thì ta gặp trường
hợp xấu nhất `O(n²)`.

## Tự làm (You Do)

Làm bằng giấy (đáp án ở `quiz.md`, câu 6, 7, 8):

1. Chạy selection sort với `[7, 3, 9, 1, 5]`. Ghi dãy sau mỗi lượt.
2. Chạy quicksort với `[4, 7, 2, 9, 1, 6]`, lấy phần tử đầu làm mốc. Vẽ cây chia
   như mục 5.
3. Tìm 18 trong `[3, 10, 18, 29, 33, 42, 55, 71]` bằng tìm nhị phân (lấy phần tử
   giữa bên trái khi có hai phần tử giữa). Mấy lần so?

# Khác ở Java và Node.js

Ngoài đời hiếm khi tự viết hàm sắp xếp: thư viện chuẩn đã có, nhanh và đã kiểm
kỹ. Mỗi ngôn ngữ có vài điểm khác:

- Python: `sorted(dãy)` trả dãy mới, `list.sort()` xếp tại chỗ; cả hai **ổn
  định** (hai phần tử bằng nhau giữ nguyên thứ tự ban đầu), tốn `O(n log n)`.
  Tìm nhị phân có sẵn trong module `bisect`.
- Java: `Arrays.sort` với mảng số nguyên (`int[]`) dùng một biến thể quicksort
  (Dual-Pivot Quicksort); với mảng đối tượng và `Collections.sort` thì dùng
  thuật toán ổn định (TimSort) (theo tài liệu Java). Tìm nhị phân có sẵn:
  `Arrays.binarySearch`; không thấy thì trả về **số âm** chứ không phải `-1` cố
  định.
- Node.js (JavaScript): `Array.prototype.sort()` mặc định so **như chuỗi**:
  `[10, 9, 1, 100].sort()` cho ra `[1, 10, 100, 9]`. Sắp xếp số phải truyền hàm so
  sánh: `sort((a, b) => a - b)`. Sắp xếp này ổn định (theo MDN). Không có hàm tìm
  nhị phân dựng sẵn.

# Lỗi hay gặp

- **Tìm nhị phân trên dữ liệu chưa sắp xếp.** Không báo lỗi, chỉ trả kết quả sai.
- **Tìm nhị phân trên danh sách liên kết.** Đi tới phần tử giữa đã tốn `O(n)`.
- **Nghĩ quicksort lúc nào cũng `O(n log n)`.** Đó là trung bình; mốc tệ (ví dụ
  dãy đã sắp xếp + lấy phần tử đầu làm mốc) cho `O(n²)`.
- **Nghĩ selection sort nhanh hơn với dãy đã xếp.** Không; nó vẫn xét hết mọi
  lượt. Insertion sort mới tận dụng được dãy đã xếp.
- **Sắp xếp chỉ để tìm một lần.** `O(n log n)` cho sắp xếp đắt hơn `O(n)` tìm lần
  lượt.
- **Quên trường hợp cơ sở của quicksort.** Dãy rỗng hoặc 1 phần tử phải trả về
  ngay, nếu không đệ quy không dừng.

# Tóm tắt

- **Tìm nhị phân** `O(log n)` cần dữ liệu đã sắp xếp và nhảy được tới giữa.
- **Selection sort**: mỗi lượt chọn phần tử nhỏ nhất. Luôn `O(n²)`.
- **Insertion sort**: chèn từng phần tử vào phần đã xếp. `O(n²)`, nhưng `O(n)` khi
  dãy đã xếp.
- **Chia để trị**: chia, trị bằng đệ quy, gộp.
- **Quicksort**: chọn mốc, chia hai phe, xếp mỗi phe bằng đệ quy. Trung bình
  `O(n log n)`, xấu nhất `O(n²)`; chọn mốc ngẫu nhiên để tránh xấu nhất.
- Đây là bài cuối Phần A. Phần B (bài 008 trở đi) cài từng cấu trúc và thuật
  toán đã học bằng Python.
