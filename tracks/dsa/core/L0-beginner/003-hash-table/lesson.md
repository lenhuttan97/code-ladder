---
title: "Bảng băm: tìm theo tên trong một bước"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/001-array-vs-linked-list
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 5 Hash tables, pp. 73–93
  - https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/  # CLRS 3rd ed., ch. 11 Hash tables: §11.2 chaining and load factor (pp. 256–259), §11.3 division method (p. 263), §11.4 open addressing (pp. 269–275)
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html
  - https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Giải thích được bảng băm biến một **khóa** (tên, mã số…) thành **vị trí** trong
  mảng như thế nào.
- Nói được hàm băm tốt cần ba tính chất gì.
- Xử lý được **va chạm** bằng tay theo hai cách: **nối chuỗi** và **địa chỉ mở**.
- Tính được **hệ số tải** và giải thích vì sao bảng băm phải tự nới rộng.
- Nhận ra bài toán nên dùng bảng băm, và nói được vì sao tra cứu **trung bình**
  `O(1)` nhưng **xấu nhất** `O(n)`.

# Giải thích

## 1. Bài toán: tìm theo tên, không theo số thứ tự

Bài 001: mảng đọc phần tử thứ `i` trong `O(1)`, vì biết `i` là tính ra ngay vị
trí. Nhưng ngoài đời ta hiếm khi tìm theo số thứ tự. Ta tìm theo **tên**: "điểm
của bạn Lan?", "giá của mã hàng SP-204?", "nghĩa của từ *apple*?".

Những cách đã biết:

| Cách | Tìm theo tên |
|---|---|
| Danh sách lộn xộn, tìm lần lượt | `O(n)` |
| Danh sách xếp theo vần, mở giữa bỏ một nửa (bài 000) | `O(log n)` |
| **Bảng băm** | **`O(1)` trung bình** |

Ý tưởng của bảng băm: **nếu có cách biến tên thành số thứ tự, ta lại được đọc
mảng trong `O(1)`.**

## 2. Hàm băm: biến tên thành số ngăn

Hình dung một tủ thuốc có 10 ngăn, đánh số 0 tới 9. Ta đặt ra một **quy tắc**
để từ tên bất kỳ tính ra số ngăn. Quy tắc đó gọi là **hàm băm** (hash function).

Một hàm băm đồ chơi: đổi mỗi chữ cái thành số thứ tự trong bảng chữ cái
(a = 1, b = 2, …, z = 26), cộng lại, rồi **lấy số dư khi chia cho 10** (số ngăn).

| Tên | Cộng các chữ | Chia 10 lấy dư → ngăn |
|---|---|---|
| `chi` | 3 + 8 + 9 = 20 | **0** |
| `tu` | 20 + 21 = 41 | **1** |
| `binh` | 2 + 9 + 14 + 8 = 33 | **3** |
| `hoa` | 8 + 15 + 1 = 24 | **4** |
| `lan` | 12 + 1 + 14 = 27 | **7** |
| `nam` | 14 + 1 + 13 = 28 | **8** |

Muốn cất điểm của Lan: tính hàm băm ra 7, cất vào ngăn 7. Muốn hỏi điểm của
Lan: tính lại, ra 7, mở thẳng ngăn 7. Không cần dò từ đầu. Hàm băm tốn vài
phép tính, không phụ thuộc bảng có bao nhiêu tên: **`O(1)`**.

Bảng băm = **hàm băm + mảng**. Mỗi món cất trong bảng là một cặp
**khóa → giá trị** (`lan → 9 điểm`).

"Lấy số dư khi chia cho số ngăn" là cách băm thật, có tên là **phương pháp chia**.
Hàm băm thật trong Python phức tạp hơn, nhưng ý tưởng
giống hệt.

## 3. Hàm băm tốt cần gì?

1. **Nhất quán.** Cùng một tên lúc nào cũng ra cùng một ngăn. Hôm nay "lan" ra
   7, mai ra 3 thì không bao giờ tìm lại được.
2. **Rải đều.** Các tên khác nhau nên rơi vào các ngăn khác nhau, càng đều càng
   tốt. Nếu mọi tên đều rơi vào ngăn 4, bảng băm chẳng hơn gì tìm lần lượt.
3. **Tính nhanh.** Hàm băm chạy mỗi lần thêm và tìm; nó chậm thì cả bảng chậm.

Hàm đồ chơi ở trên **rải không đều**. Ví dụ: hai tên có cùng các chữ cái nhưng
khác thứ tự (như `nam` và `man`) luôn ra cùng một tổng, nên luôn chung ngăn.

## 4. Va chạm: hai tên cùng một ngăn

Thêm tên `huy`: 8 + 21 + 25 = 54, chia 10 dư **4**. Nhưng ngăn 4 đã có `hoa`!

Hai khóa khác nhau rơi vào cùng một ngăn gọi là **va chạm** (collision). Va
chạm **không thể tránh hoàn toàn**: tên thì vô số, còn số ngăn có hạn, nên chắc
chắn có lúc hai tên chung ngăn. Hàm băm tốt chỉ làm va chạm **hiếm**.

Nếu cứ cất `huy` đè lên, điểm của `hoa` mất luôn. Có hai cách xử lý phổ biến.

**Cách 1: nối chuỗi (chaining).** Mỗi ngăn không chứa một món mà chứa một **danh
sách liên kết** (bài 001). Va chạm thì nối thêm vào danh sách của ngăn đó.

```
ngăn 3: binh → 7
ngăn 4: hoa → 8  →  huy → 6
ngăn 7: lan → 9
```

Tìm `huy`: tính ra ngăn 4, rồi đi dọc danh sách ngăn 4 so từng khóa. Danh sách
ngắn thì vẫn rất nhanh.

**Cách 2: địa chỉ mở (open addressing).** Mỗi ngăn chỉ chứa một món. Ngăn 4 có
người rồi thì **thử ngăn kế tiếp** (5, rồi 6…) tới khi gặp ngăn trống. Tìm cũng
đi theo đúng đường thử đó. Cách thử đơn giản nhất (ngăn kế tiếp) gọi là **dò
tuyến tính** (linear probing).

Với địa chỉ mở, **xóa** phải cẩn thận: nếu xóa trắng một ngăn, những món đã bị
đẩy qua ngăn đó sẽ "mất dấu" khi tìm. Vì vậy ngăn bị xóa được đánh dấu "đã
xóa" thay vì để trống.

## 5. Hệ số tải: bảng đầy quá thì nới rộng

**Hệ số tải** (load factor) = số món đang cất ÷ số ngăn.

- 10 ngăn, cất 3 món: hệ số tải 0,3. Còn rộng, ít va chạm.
- 10 ngăn, cất 9 món: hệ số tải 0,9. Va chạm liên tục, danh sách ở mỗi ngăn dài
  ra, bảng chậm dần.

Vì vậy bảng băm thật **tự nới rộng**: khi hệ số tải vượt một ngưỡng, nó tạo mảng
mới nhiều ngăn hơn (thường gấp đôi), rồi **băm lại** mọi món vào mảng mới (vì
số ngăn đổi, kết quả chia lấy dư cũng đổi).

- Một quy tắc ước lượng: nới khi hệ số tải vượt 0,7.
- `HashMap` của Java mặc định nới ở 0,75 (theo tài liệu Java). Bài này dùng mốc
  0,75 đó làm ví dụ.

Nới rộng tốn `O(n)` một lần, nhưng hiếm khi xảy ra, nên tính trung bình mỗi lần
thêm vẫn là `O(1)`. Giống chuyện mảng động "dọn nhà" ở bài 001.

## 6. Nhanh tới đâu?

| Thao tác | Trung bình | Xấu nhất |
|---|---|---|
| Tìm theo khóa | `O(1)` | `O(n)` |
| Thêm | `O(1)` | `O(n)` |
| Xóa | `O(1)` | `O(n)` |

**Xấu nhất** là khi mọi khóa rơi vào cùng một ngăn: bảng băm biến thành một danh
sách liên kết dài, tìm gì cũng phải đi hết. Để tránh: hàm băm rải đều và hệ số
tải thấp.

So với bài 001: trung bình, bảng băm **tìm nhanh như mảng** và **thêm/xóa nhanh
như danh sách liên kết**. Cái giá: tốn bộ nhớ hơn (luôn chừa ngăn trống) và
**không giữ thứ tự sắp xếp** (muốn liệt kê theo vần thì phải sắp xếp riêng).

## 7. Hai dạng hay dùng: map và set

- **Map** (bảng băm đầy đủ): lưu cặp khóa → giá trị. Python `dict`.
  Ví dụ: tên học sinh → điểm.
- **Set** (tập hợp): chỉ lưu khóa, để hỏi "có hay chưa". Python `set`. Ví dụ: danh sách mã vé đã soát.

Ngoài đời bạn hiếm khi phải tự viết bảng băm: ngôn ngữ nào cũng có sẵn. Bài
`011-hash-map-impl` sẽ tự cài một cái để hiểu bên trong.

## 8. Khi nào nghĩ tới bảng băm?

| Bài toán | Dùng |
|---|---|
| Tra cứu theo khóa: từ điển Anh–Việt, mã hàng → giá | Map |
| Chặn trùng: soát vé, mỗi mã vé chỉ được vào một lần | Set |
| Đếm: mỗi từ xuất hiện bao nhiêu lần trong một bài văn | Map khóa → số đếm |
| Nhớ kết quả đã tính để khỏi tính lại (cache) | Map đầu vào → kết quả |

Dấu hiệu chung: bài toán hỏi **"đã thấy chưa?"**, **"bao nhiêu lần?"**, hoặc
**"tra theo tên"**. Đó cũng chính là dạng bài LeetCode đầu tiên của khóa,
`018-arrays-and-hashing`.

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): thêm `long`, rồi tìm `long` và `minh`

Dùng hàm băm đồ chơi và bảng 6 tên ở mục 2, xử lý va chạm bằng nối chuỗi.

**Thêm `long` (8 điểm):**

| Bước | Làm gì | Vì sao |
|---|---|---|
| 1 | 12 + 15 + 14 + 7 = 48, chia 10 dư **8** | Hàm băm cho biết ngăn, không cần dò từ đầu |
| 2 | Ngăn 8 đã có `nam`: va chạm | Hai khóa khác nhau vẫn có thể chung ngăn |
| 3 | Nối `long` vào sau `nam`: `nam → long` | Ghi đè thì mất điểm của `nam` |
| 4 | Hệ số tải: 7 món ÷ 10 ngăn = 0,7 | Chưa vượt 0,75, chưa phải nới rộng |

**Tìm `long`:** tính lại ra ngăn 8, so với `nam` (không phải), so với `long` (đúng).
Hai lần so khóa. Phải so khóa vì cùng ngăn chưa chắc cùng tên.

**Tìm `minh`:** 13 + 9 + 14 + 8 = 44, ra ngăn 4. Trong ngăn chỉ có `hoa`, không phải
`minh`, nên kết luận ngay là **không có**. Không cần nhìn 9 ngăn còn lại: nếu có
`minh` thì nó chỉ có thể nằm ở ngăn 4.

## Cùng làm (We Do): thêm `tam`

Quay lại bảng 6 tên ở mục 2 (chưa có `long`). Điền vào chỗ trống:

1. `tam`: 20 + 1 + 13 = `____`, chia 10 dư `____`.
2. Ngăn đó đã có tên `____`, nên xảy ra va chạm.
3. Nếu dùng **nối chuỗi**: ngăn này thành `____ → ____`. Tìm `tam` cần `____` lần so
   khóa.
4. Nếu dùng **địa chỉ mở** (thử ngăn kế tiếp): `tam` nằm ở ngăn `____`.

Đáp án: (1) **34**, dư **4**; (2) **`hoa`**; (3) **`hoa → tam`**, **2** lần so; (4)
ngăn **5**, vì ngăn 5 đang trống.

## Tự làm (You Do)

Dùng hàm băm đồ chơi (cộng số thứ tự chữ cái, chia 10 lấy
dư) để làm bằng giấy (đáp án ở `quiz.md`, câu 6 và 7):

1. Tính ngăn cho `mai` và `khoa`. Tên nào va chạm với tên đã có trong bảng ở mục 2?
2. Vẽ lại bảng sau khi thêm `huy`, `mai`, `khoa` bằng cách nối chuỗi.

# Khác ở Java và Node.js

- Java: map là `HashMap`, set là `HashSet`. Java **cho** dùng object đổi được làm
  khóa, nhưng đổi khóa sau khi cất thì không tìm lại được món: bẫy ở mục "Lỗi
  hay gặp" không bị chặn sẵn như Python.
- Node.js (JavaScript): map là `Map`, set là `Set`. Object thường `{}` cũng dùng
  như map được, nhưng khóa luôn bị đổi thành chuỗi (`1` và `"1"` là một khóa),
  nên bảng băm thật thì dùng `Map`.
- `Map` của JavaScript so khóa là object theo **đúng object đó**, không theo nội
  dung: cất bằng khóa `[1, 2]` rồi tìm bằng một `[1, 2]` khác sẽ không thấy.

# Lỗi hay gặp

- **Nghĩ bảng băm luôn `O(1)`.** Đó là **trung bình**. Hàm băm tệ hoặc bảng quá
  đầy thì chậm dần, xấu nhất `O(n)`.
- **Ghi đè khi va chạm.** Hai khóa chung ngăn mà cất đè thì mất dữ liệu. Bảng
  băm thật luôn xử lý va chạm (nối chuỗi hoặc địa chỉ mở).
- **Mong bảng băm giữ thứ tự.** Các món nằm theo kết quả hàm băm, không theo vần
  hay theo số. Cần thứ tự thì sắp xếp riêng, hoặc dùng cấu trúc khác (cây, bài 005).
- **Đổi khóa sau khi đã cất.** Khóa đổi thì hàm băm ra ngăn khác, món cũ nằm lại
  ngăn cũ và không ai tìm thấy. Khóa phải là thứ không đổi (tên, mã số), vì vậy
  Python không cho dùng `list` làm khóa của `dict`.
- **Xóa trắng ngăn trong địa chỉ mở.** Làm đứt đường dò của các món phía sau;
  phải đánh dấu "đã xóa".

# Tóm tắt

- Bảng băm = **hàm băm** (biến khóa thành số ngăn) + **mảng**.
- Hàm băm tốt: nhất quán, rải đều, tính nhanh.
- **Va chạm** không tránh được; xử lý bằng **nối chuỗi** (danh sách ở mỗi ngăn)
  hoặc **địa chỉ mở** (thử ngăn kế tiếp).
- **Hệ số tải** = số món ÷ số ngăn; vượt ngưỡng (khoảng 0,7–0,75) thì nới rộng và
  băm lại.
- Tìm, thêm, xóa: **trung bình `O(1)`**, **xấu nhất `O(n)`**. Không giữ thứ tự.
- Dùng khi tra theo khóa, chặn trùng, đếm, cache.
- Bài tiếp theo: `004-recursion`, hàm tự gọi chính nó, và call stack ở bài 002
  làm việc ra sao.
