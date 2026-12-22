---
title: "Stack và queue: vào sau ra trước, vào trước ra trước"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/001-array-vs-linked-list
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 3 The stack, The call stack (pp. 42–45, recap p. 50); ch. 6 queues (pp. 103–104)
  - https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/  # CLRS 3rd ed., §10.1 Stacks and queues (pp. 232–235)
  - https://docs.python.org/3/library/collections.html#collections.deque
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayDeque.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Stack.html
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/shift
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Too_much_recursion
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Phân biệt **stack** (vào sau ra trước, LIFO) và **queue** (vào trước ra trước,
  FIFO) bằng ví dụ đời thường.
- Kể được các thao tác chính (`push`/`pop`, `enqueue`/`dequeue`) và biết chúng
  đều tốn `O(1)`.
- Mô tả được **call stack**: máy tính dùng stack để nhớ các hàm đang chạy dở.
- Giải thích được vì sao queue dựng trên mảng cần mẹo "vòng tròn" để không phải dời phần tử.
- Nhận ra bài toán nào hợp với stack, bài nào hợp với queue.

# Giải thích

## 1. Hai cấu trúc "cố ý bị giới hạn"

Ở bài 001, mảng và danh sách liên kết cho phép đọc, chèn, xóa **ở bất kỳ đâu**.
Stack và queue thì ngược lại: chỉ cho thêm và lấy ở **một vài chỗ cố định**.

Nghe như thiệt thòi, nhưng giới hạn này lại có ích:

- Thao tác ở chỗ cố định thì luôn nhanh: `O(1)`.
- Rất nhiều bài toán thật chỉ cần đúng kiểu ra vào đó, nên giới hạn giúp code
  khó sai hơn.

## 2. Stack: vào sau ra trước (LIFO)

**Stack** (ngăn xếp) giống một ống bánh khoai tây hình trụ: bánh xếp chồng lên
nhau, chỉ lấy được miếng **trên cùng**. Miếng cho vào **sau cùng** là miếng
được lấy ra **đầu tiên**. Tên gọi: **LIFO** (*Last In, First Out*).

Ba thao tác:

| Thao tác | Ý nghĩa | Chi phí |
|---|---|---|
| `push(x)` | đặt `x` lên đỉnh | `O(1)` |
| `pop()` | lấy phần tử ở đỉnh ra (và bỏ khỏi stack) | `O(1)` |
| `peek()` | xem phần tử ở đỉnh, không lấy ra | `O(1)` |

Ví dụ: `push(1)`, `push(2)`, `push(3)` rồi `pop()` ba lần thì ra `3, 2, 1`.
Thứ tự **bị đảo ngược**: đó là dấu hiệu của stack.

Ví dụ đời thường quen thuộc nhất là **Ctrl+Z** (hoàn tác). Mỗi lần bạn gõ, sửa,
xóa, trình soạn thảo `push` thao tác đó vào stack. Bấm Ctrl+Z là `pop` thao tác
**mới nhất** ra và hủy nó. Nút **Back** của trình duyệt cũng vậy: trang vừa
xem gần nhất là trang quay lại đầu tiên.

**Hai lỗi biên:**

- `pop` khi stack rỗng: không có gì để lấy. Gọi là **underflow** (tràn dưới).
- `push` khi stack dựng trên mảng cố định đã đầy: gọi là **overflow** (tràn trên).

Stack dựng được trên cả hai cấu trúc của bài 001:

- Trên **mảng**: giữ một biến `top` chỉ vị trí đỉnh. `push` là ghi vào ô
  `top + 1`, `pop` là lùi `top` một ô. Không phải dời ai.
- Trên **danh sách liên kết**: đỉnh chính là `head`. `push` là chèn lên đầu,
  `pop` là bỏ nút đầu. Cả hai đều `O(1)` như đã học.

## 3. Call stack: máy tính tự dùng stack mỗi ngày

Khi chương trình gọi một hàm, máy tính cần nhớ: hàm này có những biến gì, và
chạy xong thì **quay về chỗ nào**. Nó làm việc đó bằng một stack gọi là **call
stack**.

Ví dụ: hàm `nauCom()` gọi `voGao()`, rồi `voGao()` gọi `doNuoc()`.

```
gọi nauCom()   → stack: [nauCom]
  gọi voGao()  → stack: [nauCom, voGao]          nauCom đứng chờ
    gọi doNuoc() → stack: [nauCom, voGao, doNuoc] voGao đứng chờ
    doNuoc xong  → pop    → [nauCom, voGao]       voGao chạy tiếp
  voGao xong     → pop    → [nauCom]              nauCom chạy tiếp
nauCom xong      → pop    → []
```

Mỗi lần gọi hàm, một "hộp" chứa biến của lần gọi đó được `push` lên. Hàm chạy
xong thì hộp bị `pop`, và hàm bên dưới **tiếp tục đúng chỗ nó đang dừng**. Hàm
gọi sau cùng luôn xong trước: đúng kiểu LIFO.

Call stack không miễn phí: mỗi hộp tốn bộ nhớ. Nếu hàm gọi lồng nhau quá sâu
(thường do đệ quy không có điểm dừng), stack cao tới mức hết chỗ và chương
trình bị dừng với lỗi **stack overflow** (`RecursionError` trong Python).
Java và Node.js báo lỗi tên khác, xem mục "Khác ở Java và Node.js". Bài `004-recursion` sẽ đào sâu chuyện này.

## 4. Queue: vào trước ra trước (FIFO)

**Queue** (hàng đợi) giống lấy số thứ tự ở ngân hàng: ai bốc số trước được gọi
trước. Người mới tới luôn đứng **cuối hàng**; người được phục vụ luôn là người
**đầu hàng**. Tên gọi: **FIFO** (*First In, First Out*).

| Thao tác | Ý nghĩa | Chi phí |
|---|---|---|
| `enqueue(x)` | thêm `x` vào cuối hàng (*tail*) | `O(1)` |
| `dequeue()` | lấy phần tử ở đầu hàng (*head*) ra | `O(1)` |
| `peek()` | xem phần tử đầu hàng, không lấy ra | `O(1)` |

Ví dụ: `enqueue(1)`, `enqueue(2)`, `enqueue(3)` rồi `dequeue()` ba lần thì ra
`1, 2, 3`. Thứ tự **được giữ nguyên**: đó là dấu hiệu của queue.

Ví dụ đời thường: máy in văn phòng in theo thứ tự lệnh gửi tới; tin nhắn trong
ứng dụng chat được gửi đi theo thứ tự bạn gõ.

`dequeue` khi hàng rỗng cũng là **underflow**; `enqueue` khi hàng dựng trên mảng
cố định đã đầy là **overflow**.

## 5. Dựng queue trên mảng: mẹo "vòng tròn"

Cách ngây thơ: cất queue trong mảng, đầu hàng ở ô 0. Mỗi lần `dequeue`, lấy ô 0
ra rồi **dời mọi phần tử lên một ô**. Như bài 001 đã thấy, dời cả đoàn tốn
`O(n)`. Queue mà `dequeue` chậm thì mất ý nghĩa.

Cách đúng: **không dời ai cả**. Giữ hai biến chỉ số:

- `head`: vị trí người đứng đầu hàng;
- `tail`: ô trống tiếp theo để người mới đứng vào.

`dequeue` chỉ là tăng `head` thêm 1; `enqueue` là ghi vào ô `tail` rồi tăng
`tail` thêm 1. Cả hai đều `O(1)`.

Vấn đề còn lại: `tail` chạy tới cuối mảng thì sao, trong khi đầu mảng đã có ô
trống (do `head` đã đi qua)? Mẹo là coi mảng như một **vòng tròn**: ô sau ô cuối
cùng chính là ô đầu tiên. `tail` chạy hết mảng thì **quay về ô 0** và dùng tiếp
chỗ trống ở đó. Cách này gọi là **mảng vòng** (*circular buffer*). Nhiều
thư viện dựng queue theo cách này.

```
Mảng 6 ô, coi như vòng tròn:   [ . | . | C | D | E | . ]
                                        ↑head        ↑tail
enqueue(F) → ghi vào ô 5, tail quay về ô 0
enqueue(G) → ghi vào ô 0      [ G | . | C | D | E | F ]
```

Queue cũng dựng được trên **danh sách liên kết**: nhớ cả nút đầu (`head`) và nút
cuối (`tail`); `enqueue` gắn nút mới sau `tail`, `dequeue` bỏ nút `head`. Cả
hai `O(1)`.

## 6. Khi nào dùng cái nào?

| Dấu hiệu trong bài toán | Dùng |
|---|---|
| Cần **quay lui**, hoàn tác, xử lý cái **mới nhất** trước | Stack |
| Cần **đảo ngược** thứ tự | Stack |
| Kiểm tra dấu ngoặc mở/đóng có khớp nhau không | Stack |
| Cần xử lý **công bằng**, ai tới trước làm trước | Queue |
| Đi **từng lớp** (gần trước, xa sau), ví dụ tìm đường ngắn nhất | Queue (bài `006-graphs`) |
| Hệ thống gửi việc cho nhau mà không chờ (máy in, đơn hàng) | Queue (track `queue`) |

Trong Python (sẽ code ở Phần B): dùng `list` làm stack (`append`, `pop`). Làm queue thì dùng
  `collections.deque`, **không** dùng `list.pop(0)` vì nó phải dời cả mảng:
  `O(n)`.

`deque` là **deque** (*double-ended queue*): thêm và lấy được ở
**cả hai đầu** trong `O(1)`, nên đóng được cả vai stack lẫn queue.

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): nút Back của trình duyệt

Bạn mở trang chủ, sang trang Tin tức, sang trang Thể thao, bấm Back, rồi mở trang
Âm nhạc. Trình duyệt nhớ gì?

Chọn cấu trúc trước: Back phải về trang **vừa rời gần nhất**, tức là vào sau ra
trước, nên dùng **stack** chứa các trang đã rời.

| Việc bạn làm | Thao tác trên stack | Đang xem | Stack (đỉnh ở bên phải) |
|---|---|---|---|
| Mở Trang chủ | không có, chưa rời trang nào | Trang chủ | `[]` |
| Sang Tin tức | `push(Trang chủ)` | Tin tức | `[Trang chủ]` |
| Sang Thể thao | `push(Tin tức)` | Thể thao | `[Trang chủ, Tin tức]` |
| Bấm Back | `pop()` ra Tin tức | Tin tức | `[Trang chủ]` |
| Sang Âm nhạc | `push(Tin tức)` | Âm nhạc | `[Trang chủ, Tin tức]` |

Vì sao `push` trang **đang rời** chứ không phải trang mới? Vì Back cần biết nơi
quay về; trang mới thì đang nằm trước mắt.

## Cùng làm (We Do): queue trên mảng vòng 4 ô

Mảng 4 ô (số 0 tới 3), ban đầu rỗng, `head = 0`, `tail = 0`. Nhớ: ô sau ô 3 là ô 0.
Điền vào chỗ trống:

| Thao tác | Ghi vào hoặc lấy ra | `head` | `tail` |
|---|---|---|---|
| `enqueue` P, Q, R | ghi ô 0, 1, 2 | 0 | 3 |
| `dequeue` | ra P | 1 | 3 |
| `enqueue(S)` | ghi ô 3 | 1 | `____` |
| `dequeue` | ra `____` | `____` | như trên |
| `enqueue(T)` | ghi ô `____` | như trên | `____` |
| `dequeue` | ra `____` | 3 | như trên |

Đáp án, theo thứ tự từ trên xuống: `tail` = **0** (hết mảng thì quay về đầu); ra
**Q**, `head` = **2**; ghi ô **0**, `tail` = **1**; ra **R**. Các phần tử ra theo
thứ tự P, Q, R, đúng thứ tự vào, và không ai phải dời chỗ.

## Tự làm (You Do)

Hãy tự làm bằng giấy (đáp án ở `quiz.md`, câu 6 và 7):

1. Stack rỗng. Làm lần lượt: `push(A)`, `push(B)`, `pop()`, `push(C)`, `push(D)`,
   `pop()`, `pop()`. Các phần tử được lấy ra theo thứ tự nào? Stack còn lại gì?
2. Làm lại đúng dãy đó với queue (`push` → `enqueue`, `pop` → `dequeue`).
3. Dùng stack kiểm tra chuỗi ngoặc `( [ ] )` và `( [ ) ]`: chuỗi nào hợp lệ?

# Khác ở Java và Node.js

- Java: dùng `ArrayDeque` cho cả stack lẫn queue; nó cũng là một deque. Tài
  liệu Java khuyên dùng nó thay cho lớp `Stack` cũ.
- Node.js (JavaScript): `Array` làm stack được (`push`, `pop`). Không có queue
  hay deque dựng sẵn; `shift()` lấy phần tử đầu nhưng các phần tử còn lại phải
  dời lên, giống bẫy `list.pop(0)` của Python. Queue lớn thì tự giữ chỉ số
  `head` như mảng vòng ở mục 5.
- Tràn call stack: Java báo `StackOverflowError`, Node.js báo
  `RangeError: Maximum call stack size exceeded`.

# Lỗi hay gặp

- **Nhầm LIFO và FIFO.** Mẹo nhớ: stack là ống bánh (lấy cái trên cùng, cái mới
  nhất); queue là hàng chờ (ai tới trước phục vụ trước).
- **`pop` hoặc `dequeue` mà không kiểm tra rỗng.** Đây là underflow; chương trình
  thật sẽ báo lỗi. Luôn hỏi "còn gì không?" trước khi lấy.
- **Dựng queue trên mảng rồi dời phần tử mỗi lần `dequeue`.** Mỗi lần tốn
  `O(n)`. Dùng chỉ số `head`/`tail` và mảng vòng, hoặc dùng sẵn `deque`.
- **Python: dùng `list.pop(0)` làm queue.** Cùng lỗi ở trên, chỉ là ẩn trong một
  dòng code ngắn.
- **Đệ quy quá sâu và ngạc nhiên vì stack overflow.** Mỗi lần gọi hàm tốn một
  hộp trên call stack; gọi lồng nhau hàng trăm nghìn lần là hết chỗ.

# Tóm tắt

- **Stack**: LIFO, chỉ làm việc ở đỉnh. `push`, `pop`, `peek` đều `O(1)`. Dùng
  cho hoàn tác, quay lui, đảo thứ tự, khớp ngoặc.
- **Queue**: FIFO, thêm ở cuối, lấy ở đầu. `enqueue`, `dequeue` đều `O(1)`. Dùng
  khi cần xử lý theo thứ tự đến, và để duyệt từng lớp.
- Máy tính dùng **call stack** để nhớ các hàm đang chạy dở; gọi lồng quá sâu thì
  **stack overflow**.
- Queue trên mảng dùng **mảng vòng** để `dequeue` không phải dời ai.
- Bài tiếp theo: `003-hash-table`, cấu trúc cho phép tìm theo tên trong `O(1)`
  trung bình.
