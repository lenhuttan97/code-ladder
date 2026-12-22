---
title: "Mảng và danh sách liên kết: đọc nhanh hay chèn nhanh?"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/000-what-is-dsa-and-big-o
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 2 (arrays and linked lists), pp. 24–31
  - https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/  # CLRS 3rd ed., §10.2 Linked lists, p. 236
  - https://docs.python.org/3/faq/design.html#how-are-lists-implemented-in-cpython
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayList.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/LinkedList.html
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Hình dung được bộ nhớ máy tính là một dãy ô dài, mỗi ô có một địa chỉ.
- Giải thích được **mảng** (các phần tử nằm sát nhau) và **danh sách liên kết**
  (các phần tử nằm rải rác, nối với nhau bằng địa chỉ).
- So được hai cấu trúc ở ba việc: **đọc** phần tử thứ `i`, **chèn**, **xóa**,
  kèm Big-O của từng việc.
- Chọn được cấu trúc phù hợp cho một tình huống cụ thể.

# Giải thích

## 1. Bộ nhớ máy tính: một dãy tủ khóa rất dài

Hãy tưởng tượng bộ nhớ (RAM) là một dãy tủ khóa dài vô tận, như dãy tủ gửi đồ
ở siêu thị. Mỗi tủ:

- chứa được **một** món đồ (một con số, một ký tự…);
- có một **số tủ** riêng, gọi là **địa chỉ**.

Muốn cất nhiều món, ta phải xin nhiều tủ. Câu hỏi của bài này: **xin tủ theo
cách nào?** Có hai cách cơ bản.

## 2. Mảng: xin một dãy tủ liền nhau

**Mảng** (array) cất các phần tử ở những tủ **sát nhau**. Cần cất 5 món thì xin
5 tủ liền: ví dụ tủ 100, 101, 102, 103, 104.

Các phần tử được đánh số từ **0**: phần tử số 0 ở tủ 100, phần tử số 1 ở tủ
101… Số thứ tự này gọi là **chỉ số** (index).

**Điểm mạnh: đọc phần tử thứ `i` cực nhanh.** Biết mảng bắt đầu ở tủ 100, muốn
phần tử số 3 thì đi thẳng tới tủ `100 + 3 = 103`. Một phép cộng, không phải dò
từ đầu. Dù mảng có 10 hay 10 triệu phần tử, vẫn chỉ một phép cộng: **`O(1)`**.
Cách đọc này gọi là **truy cập ngẫu nhiên** (random access): nhảy thẳng tới vị
trí bất kỳ.

**Điểm yếu 1: chèn vào giữa phải dời cả đoàn.** Mảng `[A, B, D, E]` muốn chèn
`C` vào giữa `B` và `D`: phải dời `E` sang phải một tủ, rồi dời `D`, rồi mới đặt
`C` vào. Chèn vào đầu mảng `n` phần tử là dời cả `n` phần tử: **`O(n)`**. Xóa ở
giữa cũng vậy: phải dời các phần tử phía sau lên lấp chỗ trống.

**Điểm yếu 2: hết chỗ thì phải dọn nhà.** Mảng đang chiếm tủ 100–104, muốn thêm
phần tử thứ sáu nhưng tủ 105 đã có người dùng. Không thể "nhảy cóc" sang tủ
khác, vì mảng bắt buộc liền nhau. Phải xin một dãy tủ mới đủ rộng ở chỗ khác,
rồi **chuyển toàn bộ** sang: `O(n)`.

> Mẹo của ngôn ngữ: `list` của Python là **mảng động**.
> Khi hết chỗ, nó xin dãy mới **rộng hơn hẳn** (không chỉ thêm 1 tủ), nên
> việc dọn nhà hiếm khi xảy ra. Thêm vào **cuối** vì thế nhanh ở hầu hết các
> lần. Chèn vào **giữa** hoặc **đầu** thì vẫn phải dời: `O(n)`.

## 3. Danh sách liên kết: mỗi món kèm một mảnh giấy chỉ đường

**Danh sách liên kết** (linked list) cho phép các phần tử nằm **ở bất kỳ tủ
nào**, không cần sát nhau. Đổi lại, mỗi tủ cất **hai thứ**:

1. món đồ (giá trị);
2. một mảnh giấy ghi **địa chỉ tủ chứa món tiếp theo**.

Mỗi cặp "giá trị + địa chỉ tiếp theo" gọi là một **nút** (node). Ta chỉ cần nhớ
địa chỉ nút **đầu tiên** (gọi là `head`). Mảnh giấy ở nút cuối cùng để trống,
nghĩa là "hết".

```
head → [A | tủ 57] → [B | tủ 12] → [D | tủ 88] → [E | trống]
       (tủ 30)        (tủ 57)        (tủ 12)       (tủ 88)
```

Ví dụ đời thường: dây chuyền gọi điện báo tin. Lớp trưởng chỉ có số của bạn
thứ hai, bạn thứ hai chỉ có số của bạn thứ ba… Không ai có cả danh sách, mỗi
người chỉ biết người kế tiếp.

**Điểm mạnh: chèn và xóa không phải dời ai.** Chèn `C` giữa `B` và `D`:

1. Cất `C` vào một tủ trống bất kỳ, ví dụ tủ 70. Mảnh giấy của `C` ghi tủ 12
   (chỗ của `D`).
2. Sửa mảnh giấy của `B` từ "tủ 12" thành "tủ 70".

Xong. Không phần tử nào bị dời. Nếu đang đứng sẵn ở `B`, việc chèn chỉ tốn
**`O(1)`**. Xóa cũng vậy: muốn bỏ `D`, sửa giấy của nút đứng trước cho trỏ thẳng
tới `E`. Danh sách liên kết cũng không bao giờ phải "dọn nhà": còn tủ trống ở
đâu là dùng được ở đó.

**Điểm yếu: muốn tới phần tử thứ `i` phải đi từng bước.** Không có phép cộng
nào cho ra địa chỉ phần tử số 3, vì các tủ nằm lung tung. Phải bắt đầu từ
`head`, đọc giấy, đi tới nút sau, đọc giấy, đi tiếp… Phần tử cuối danh sách `n`
phần tử cần `n` bước: **`O(n)`**. Cách đọc này gọi là **truy cập tuần tự**.

Hệ quả: "chèn `O(1)`" chỉ đúng khi **đã đứng sẵn** ở chỗ cần chèn. Nếu phải
tìm chỗ đó trước (ví dụ "chèn vào vị trí số 500"), riêng việc đi tới đó đã tốn
`O(n)`.

Biến thể hay gặp: **danh sách liên kết đôi** (doubly linked list), mỗi nút giữ
thêm địa chỉ nút **trước** nó, nên đi được cả hai chiều. Đổi lại tốn thêm một
mảnh giấy ở mỗi nút.

## 4. Đặt cạnh nhau

| Việc | Mảng | Danh sách liên kết |
|---|---|---|
| Đọc phần tử thứ `i` | `O(1)`, nhảy thẳng | `O(n)`, đi từ đầu |
| Chèn / xóa ở **đầu** | `O(n)`, dời cả đoàn | `O(1)`, sửa `head` |
| Chèn / xóa ở **giữa** (đã đứng ở đó) | `O(n)`, dời phần sau | `O(1)`, sửa một mảnh giấy |
| Thêm vào **cuối** | Thường `O(1)` (mảng động); khi hết chỗ thì `O(n)` | `O(1)` nếu có nhớ địa chỉ nút cuối |
| Bộ nhớ cho mỗi phần tử | Chỉ giá trị | Giá trị + địa chỉ (tốn hơn) |
| Cần một vùng liền nhau? | Có | Không |

## 5. Trong thực tế, chọn cái nào?

- **Mảng là lựa chọn mặc định.** Hầu hết chương trình đọc nhiều hơn ghi, và
  đọc theo chỉ số là việc mảng làm giỏi nhất. Ngoài ra máy tính đọc các ô **nằm
  sát nhau** nhanh hơn nhiều so với nhảy lung tung trong bộ nhớ, nên duyệt mảng
  từ đầu tới cuối thường nhanh hơn duyệt danh sách liên kết, dù cả hai đều
  `O(n)`. Đây là ví dụ cho lỗi "bỏ hằng số rồi quên hằng số" ở bài 000.
- **Danh sách liên kết hợp khi** liên tục chèn/xóa ở đầu hoặc ở một chỗ đang
  đứng sẵn, và hiếm khi cần "phần tử thứ `i`". Ví dụ: hàng đợi (bài 002), danh
  sách "bài hát vừa nghe" mà bài mới luôn chèn lên đầu.
- Danh sách liên kết còn là **viên gạch** để xây cấu trúc khác: stack, queue
  (bài 002), xử lý va chạm trong bảng băm (bài 003), cây và đồ thị (bài
  005, 006) đều dùng ý tưởng "nút + địa chỉ tới nút khác".

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): xóa `B` khỏi dãy `A, B, C, D, E`

Cùng một việc, làm trên hai cấu trúc rồi so.

**Trên mảng** (bắt đầu ở tủ 100, mỗi phần tử một tủ: `A` 100, `B` 101, `C` 102, `D`
103, `E` 104):

| Bước | Làm gì | Vì sao |
|---|---|---|
| 1 | Lấy `B` ra khỏi tủ 101 | Để lại một ô trống giữa dãy |
| 2 | Dời `C` về 101, `D` về 102, `E` về 103 | Mảng phải nằm liền nhau, nếu không phép tính địa chỉ sẽ sai |
| 3 | Đếm: 3 phần tử phải dời | Dãy càng dài, phần phía sau càng nhiều: `O(n)` |

**Trên danh sách liên kết** (`A` tủ 30, `B` tủ 57, `C` tủ 12, `D` tủ 88, `E` tủ 41),
đang đứng sẵn ở `A`:

| Bước | Làm gì | Vì sao |
|---|---|---|
| 1 | Đọc giấy của `B`: món tiếp theo ở tủ 12 | Cần địa chỉ của `C` trước khi bỏ `B` |
| 2 | Sửa giấy của `A` từ "tủ 57" thành "tủ 12" | `A` trỏ thẳng tới `C`, `B` không còn trong dãy |
| 3 | Đếm: sửa 1 mảnh giấy, không dời ai | Dãy dài bao nhiêu cũng chỉ sửa một chỗ: `O(1)` |

Kết luận: danh sách liên kết thắng ở việc này, với điều kiện đã đứng sẵn ở `A`.

## Cùng làm (We Do): chèn `X` vào **đầu** dãy

Dùng lại dãy 5 phần tử ban đầu `A, B, C, D, E` ở trên. Điền vào chỗ trống:

- **Mảng:** phải dời `____` phần tử sang phải một ô, rồi ghi `X` vào tủ `____`.
  Big-O: `____`.
- **Danh sách liên kết:** cất `X` vào tủ trống bất kỳ, giấy của `X` ghi tủ `____`
  (chỗ của `A`), rồi cho `____` trỏ tới `X`. Big-O: `____`.

Đáp án: mảng dời **5** phần tử, ghi vào tủ **100**, **`O(n)`**. Danh sách liên kết:
giấy của `X` ghi tủ **30**, cho **`head`** trỏ tới `X`, **`O(1)`**.

## Tự làm (You Do)

Với mỗi tình huống, chọn mảng hay danh sách liên kết, và
giải thích bằng Big-O (đáp án ở `quiz.md`, câu 7):

1. Bảng điểm 40 học sinh, giáo viên hay hỏi "điểm của bạn số 17 là bao nhiêu?".
2. Một trình soạn nhạc cho phép liên tục chèn và xóa nốt ngay tại chỗ con trỏ
   đang đứng.
3. Lịch sử duyệt web: trang mới luôn được thêm lên đầu, và chỉ xem lần lượt từ
   mới tới cũ.

# Khác ở Java và Node.js

- Java: mảng thường (`int[]`) có độ dài cố định, tạo xong không thêm được ô.
  Mảng động là `ArrayList`. Java có sẵn danh sách liên kết `LinkedList`, nhưng
  vì lý do ở mục 5, `ArrayList` vẫn là lựa chọn mặc định.
- Node.js (JavaScript): `Array` dùng như mảng động: `push` thêm vào cuối, chèn
  vào giữa (`splice`) vẫn phải dời phần sau.
- Python và JavaScript không có lớp danh sách liên kết dùng sẵn kiểu
  `LinkedList`; khi cần thì tự viết nút (Phần B).

# Lỗi hay gặp

- **Đếm chỉ số từ 1.** Phần tử đầu tiên của mảng có chỉ số **0**, phần tử cuối
  của mảng `n` phần tử có chỉ số `n - 1`. Gọi chỉ số `n` là vượt ra ngoài mảng.
- **Nghĩ danh sách liên kết chèn ở đâu cũng `O(1)`.** Chỉ `O(1)` khi đã đứng ở
  chỗ cần chèn. Phải đi tìm chỗ đó thì tốn thêm `O(n)`.
- **Nghĩ mảng thêm phần tử là luôn `O(n)`.** Mảng động thêm vào **cuối** gần như
  luôn nhanh, vì chỉ thỉnh thoảng mới phải dọn nhà. Cái tốn `O(n)` là chèn vào
  **đầu** hoặc **giữa**.
- **Làm mất phần còn lại của danh sách khi chèn.** Khi chèn `C` sau `B`, phải
  ghi địa chỉ của `D` vào giấy của `C` **trước**, rồi mới sửa giấy của `B`. Làm
  ngược lại thì địa chỉ của `D` bị ghi đè, toàn bộ phần sau `B` bị lạc mất.
- **Chọn danh sách liên kết vì "chèn nhanh" mà quên chi phí đọc.** Nếu chương
  trình vẫn hay hỏi "phần tử thứ `i`", mỗi lần hỏi tốn `O(n)`, tổng thể chậm hơn
  mảng.

# Tóm tắt

- Bộ nhớ là dãy tủ có địa chỉ. Mảng xin tủ **liền nhau**; danh sách liên kết
  dùng tủ **bất kỳ**, mỗi nút ghi địa chỉ nút tiếp theo.
- Mảng: **đọc nhanh** (`O(1)` theo chỉ số), **chèn/xóa ở giữa chậm** (`O(n)`).
- Danh sách liên kết: **chèn/xóa nhanh** (`O(1)` khi đã đứng đúng chỗ), **đọc
  phần tử thứ `i` chậm** (`O(n)`).
- Mặc định dùng mảng (mảng động: `ArrayList`, `list`); dùng danh sách liên kết
  khi chèn/xóa ở đầu hoặc tại chỗ là việc chính.
- Bài tiếp theo: `002-stack-and-queue`, hai cách "xếp hàng" xây trên mảng hoặc
  danh sách liên kết.
