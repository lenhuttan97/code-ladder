---
title: "Đồ thị: mô tả mạng lưới, và BFS tìm đường ít chặng nhất"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/002-stack-and-queue
  - tracks/dsa/core/L0-beginner/005-trees
status: verified
scene3d: null
sources:
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 6 Breadth-first search: graphs, directed vs undirected, BFS, O(V+E) (pp. 105–114)
  - https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/  # CLRS 3rd ed., §22.1 Representations of graphs (pp. 589–592), §22.2 Breadth-first search (pp. 594–602)
  - https://docs.python.org/3/library/collections.html#collections.deque
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Gọi đúng tên các phần của **đồ thị**: đỉnh, cạnh, hàng xóm, đường đi, chu trình.
- Phân biệt đồ thị **có hướng** và **vô hướng**.
- Lưu được đồ thị bằng **danh sách kề** và **ma trận kề**, và chọn đúng cách cho từng
  tình huống.
- Chạy được **BFS** bằng tay với một queue, và giải thích vì sao BFS tìm ra đường
  **ít chặng nhất**.
- Giải thích được vì sao BFS tốn `O(V + E)`.

# Giải thích

## 1. Mạng lưới ở khắp nơi

Bản đồ xe khách giữa các tỉnh: Hà Nội có xe đi Hải Phòng, Ninh Bình, Lào Cai; Hải
Phòng có xe đi Quảng Ninh… Không có "gốc" nào cả, không ai là "cha" của ai, và
có thể đi vòng: Hà Nội → Hải Phòng → Ninh Bình → Hà Nội.

Cây (bài 005) không mô tả được cái này: cây cấm vòng và bắt mỗi nút có đúng một
cha. Bỏ hai luật đó đi, ta được **đồ thị** (graph). Đồ thị mô tả **quan hệ giữa
các thứ**: tỉnh nối tỉnh, người theo dõi người, trang web trỏ tới trang web,
môn học phải học trước môn học.

## 2. Gọi tên các phần của đồ thị

```
   Lào Cai          Quảng Ninh ─── Lạng Sơn
      │                 │
   Hà Nội ──────── Hải Phòng
      │              ╱
   Ninh Bình ───────╯
      │
   Thanh Hóa ─── Vinh
```

- **Đỉnh** (vertex, hay nút): mỗi tỉnh. Số đỉnh ký hiệu là `V`. Ở đây `V = 8`.
- **Cạnh** (edge): mỗi tuyến xe nối hai tỉnh. Số cạnh ký hiệu là `E`. Ở đây `E = 8`.
- **Hàng xóm** (kề): hai đỉnh có cạnh nối thẳng. Hàng xóm của Hà Nội: Hải Phòng,
  Ninh Bình, Lào Cai.
- **Đường đi**: dãy đỉnh nối nhau bằng cạnh, ví dụ Hà Nội → Ninh Bình → Thanh
  Hóa. Đường này dài **2 chặng** (2 cạnh).
- **Chu trình** (vòng): đường đi quay về chỗ cũ: Hà Nội → Hải Phòng → Ninh Bình
  → Hà Nội.

Cây chính là đồ thị **liên thông** (đi được giữa mọi cặp đỉnh) và **không có chu
trình**.

## 3. Có hướng và vô hướng

- **Vô hướng**: cạnh đi được cả hai chiều. Có xe Hà Nội → Hải Phòng thì cũng có
  xe Hải Phòng → Hà Nội. Đồ thị ở mục 2 là vô hướng.
- **Có hướng**: cạnh là **mũi tên**, chỉ đi một chiều. Ví dụ "theo dõi" trên mạng
  xã hội: An theo dõi Bình không có nghĩa Bình theo dõi An. Hay đường phố một
  chiều.

```
Vô hướng:   An ─── Bình        (cả hai chiều)
Có hướng:   An ──► Bình        (chỉ An tới Bình)
```

Đôi khi cạnh còn mang **trọng số** (số km, giá vé). Bài này chưa xét trọng số:
mọi cạnh tính như nhau, "ngắn" nghĩa là **ít chặng**.

## 4. Lưu đồ thị trong máy

**Cách 1: danh sách kề** (adjacency list). Mỗi đỉnh giữ một danh sách hàng xóm
của nó. Dùng đúng bảng băm ở bài 003: khóa là tên đỉnh, giá trị là danh sách:

```
Hà Nội     → [Hải Phòng, Ninh Bình, Lào Cai]
Hải Phòng  → [Hà Nội, Quảng Ninh, Ninh Bình]
Ninh Bình  → [Hà Nội, Thanh Hóa, Hải Phòng]
Lào Cai    → [Hà Nội]
Quảng Ninh → [Hải Phòng, Lạng Sơn]
Thanh Hóa  → [Ninh Bình, Vinh]
Lạng Sơn   → [Quảng Ninh]
Vinh       → [Thanh Hóa]
```

Đồ thị vô hướng thì mỗi cạnh được ghi **hai lần** (ở cả hai đầu): 8 cạnh thành 16
mục. Bộ nhớ tỷ lệ với `V + E`.

**Cách 2: ma trận kề** (adjacency matrix). Một bảng `V × V`; ô hàng `u` cột `v`
ghi 1 nếu có cạnh `u`–`v`, ngược lại ghi 0. 8 tỉnh thì bảng 64 ô, dù chỉ có 8
cạnh. Bộ nhớ tỷ lệ với `V²`.

| | Danh sách kề | Ma trận kề |
|---|---|---|
| Bộ nhớ | `V + E` | `V²` |
| Hỏi "u và v có nối nhau không?" | Phải dò danh sách của `u` | Xem một ô: `O(1)` |
| Liệt kê hàng xóm của `u` | Đúng số hàng xóm | Phải xét cả hàng: `V` ô |
| Hợp với | Đồ thị **thưa** (ít cạnh) | Đồ thị **dày** (gần như ai cũng nối ai) |

Đồ thị ngoài đời thường rất thưa: mạng xã hội có hàng trăm triệu người, mỗi người
chỉ nối với vài trăm người. Vì vậy **danh sách kề là lựa chọn mặc định**.

## 5. BFS: lan ra từng lớp

Câu hỏi: **từ Hà Nội tới Vinh, đi ít chặng nhất là mấy chặng, qua đâu?**

Hình dung thả một viên đá xuống hồ: gợn sóng lan ra **từng vòng**. Vòng 1 là các
tỉnh cách Hà Nội 1 chặng, vòng 2 là các tỉnh cách 2 chặng… Gặp Vinh ở vòng nào
thì đó là số chặng ít nhất. Cách tìm này gọi là **tìm kiếm theo chiều rộng**
(breadth-first search, **BFS**).

Để đi đúng thứ tự "gần trước, xa sau", BFS dùng một **queue** (bài 002): ai được
phát hiện trước thì được xét trước.

Các bước:

1. Cho đỉnh xuất phát vào queue, đánh dấu **đã thấy**.
2. Lấy đỉnh đầu queue ra (`dequeue`).
3. Với mỗi hàng xóm của nó **chưa thấy**: đánh dấu đã thấy, ghi lại "**đến từ**"
   đỉnh vừa lấy ra, rồi cho vào cuối queue (`enqueue`).
4. Lặp bước 2–3 tới khi gặp đích hoặc queue rỗng (queue rỗng mà chưa gặp: không
   có đường).

Chạy với Hà Nội → Vinh:

| Lấy ra | Hàng xóm mới (đến từ) | Queue sau bước này |
|---|---|---|
| — | — | [Hà Nội] |
| Hà Nội | Hải Phòng, Ninh Bình, Lào Cai (từ Hà Nội) | [Hải Phòng, Ninh Bình, Lào Cai] |
| Hải Phòng | Quảng Ninh (từ Hải Phòng); Hà Nội, Ninh Bình đã thấy | [Ninh Bình, Lào Cai, Quảng Ninh] |
| Ninh Bình | Thanh Hóa (từ Ninh Bình) | [Lào Cai, Quảng Ninh, Thanh Hóa] |
| Lào Cai | không có | [Quảng Ninh, Thanh Hóa] |
| Quảng Ninh | Lạng Sơn (từ Quảng Ninh) | [Thanh Hóa, Lạng Sơn] |
| Thanh Hóa | **Vinh** (từ Thanh Hóa): gặp đích, dừng | |

Lần ngược cột "đến từ": Vinh ← Thanh Hóa ← Ninh Bình ← Hà Nội. Đường ít chặng
nhất: **Hà Nội → Ninh Bình → Thanh Hóa → Vinh, 3 chặng**.

Các lớp BFS đã đi qua:

```
lớp 0: Hà Nội
lớp 1: Hải Phòng, Ninh Bình, Lào Cai
lớp 2: Quảng Ninh, Thanh Hóa
lớp 3: Lạng Sơn, Vinh
```

## 6. Vì sao BFS cho đường ít chặng nhất?

Queue là **vào trước ra trước**. Mọi đỉnh lớp 1 vào queue trước mọi đỉnh lớp 2,
nên được xét xong trước; mọi đỉnh lớp 2 lại vào trước mọi đỉnh lớp 3… BFS xét
xong **toàn bộ** lớp `k` rồi mới chạm lớp `k + 1`. Vậy lần đầu gặp
đích, ta đang ở lớp nhỏ nhất có thể: không đường nào ngắn hơn.

Thay queue bằng **stack** thì sao? Stack lấy cái **mới nhất** trước, nên ta lao
theo một nhánh xuống thật sâu rồi mới quay lại. Cách đi đó có tên là **tìm kiếm
theo chiều sâu** (DFS); nó vẫn đi hết đồ thị, nhưng lần đầu gặp đích **không chắc**
là đường ngắn nhất. DFS sẽ được cài ở Phần B (bài 017).

## 7. Vì sao phải đánh dấu "đã thấy"?

Đồ thị có vòng. Không đánh dấu thì: Hà Nội cho Hải Phòng vào queue, Hải Phòng lại
cho Hà Nội vào, Hà Nội lại cho Hải Phòng vào… **chạy mãi**. Ngay cả khi không lặp
vô tận, một tỉnh vào queue nhiều lần cũng là làm lại việc cũ.

Đánh dấu ngay khi **cho vào queue** (không đợi lúc lấy ra) bảo đảm mỗi đỉnh vào
queue đúng một lần. Danh sách "đã thấy" thường là một **set** (bài 003): hỏi "thấy
chưa?" trong `O(1)` trung bình.

## 8. BFS tốn bao nhiêu?

- Mỗi đỉnh vào và ra queue **một lần**, mỗi lần `O(1)`: tổng `O(V)`.
- Mỗi đỉnh khi lấy ra thì xét hết danh sách hàng xóm của nó. Cộng lại, mỗi cạnh
  được xét một lần (vô hướng thì hai lần, mỗi đầu một lần): tổng `O(E)`.

Vậy BFS tốn **`O(V + E)`**, tức là tỷ lệ với cỡ của đồ thị.
Đi hết mạng lưới mà không lãng phí.

BFS đếm **chặng**, không đếm km. Tuyến xe có độ dài khác nhau thì "ít chặng" chưa
chắc là "ngắn nhất theo km"; bài toán đó cần thuật toán khác (Dijkstra), học ở
phần LeetCode.

# Ví dụ

Bài L0 không có code; chuẩn bị giấy bút để làm theo.

## Ví dụ mẫu (I Do): An quen Em qua mấy người?

Mỗi cạnh là "quen nhau" (vô hướng):

```
An    → [Bình, Chi]
Bình  → [An, Dũng]
Chi   → [An, Dũng]
Dũng  → [Bình, Chi, Em]
Em    → [Dũng]
```

Câu hỏi "ít chặng nhất" nên dùng BFS với queue. Bắt đầu ở An, đích là Em:

| Lấy ra | Hàng xóm mới (đến từ) | Queue sau bước này | Vì sao |
|---|---|---|---|
| — | — | [An] | An được đánh dấu đã thấy ngay |
| An | Bình, Chi (từ An) | [Bình, Chi] | Cả hai chưa thấy |
| Bình | Dũng (từ Bình) | [Chi, Dũng] | An đã thấy nên bỏ qua |
| Chi | không có | [Dũng] | Dũng đã thấy: giữ "đến từ Bình", không ghi đè |
| Dũng | **Em** (từ Dũng) | | Gặp đích, dừng |

Lần ngược: Em ← Dũng ← Bình ← An. Đường ít chặng nhất: **An → Bình → Dũng → Em, 3
chặng**. Đường qua Chi cũng 3 chặng; BFS chỉ trả về một trong các đường ngắn nhất.

## Cùng làm (We Do): đồ thị có hướng

Mạng xã hội, mũi tên nghĩa là "theo dõi":

```
Giang → [Hà, Khoa]
Hà    → [Linh]
Khoa  → [Linh, Minh]
Linh  → [Giang]
Minh  → []
```

Chạy BFS từ Giang tới Minh. Điền vào chỗ trống:

| Lấy ra | Hàng xóm mới (đến từ) | Queue sau bước này |
|---|---|---|
| — | — | [Giang] |
| Giang | Hà, Khoa (từ Giang) | [`____`, `____`] |
| Hà | `____` (từ Hà) | [`____`, `____`] |
| Khoa | `____` (từ Khoa): gặp đích, dừng | |

Đường ít chặng nhất: `____`, dài `____` chặng. Đi ngược từ Minh tới Giang có được
không? `____`

Đáp án: queue là [**Hà, Khoa**]; hàng xóm mới của Hà là **Linh**, queue thành
[**Khoa, Linh**]; hàng xóm mới của Khoa là **Minh** (Linh đã thấy nên bỏ qua). Đường:
**Giang → Khoa → Minh**, **2** chặng. Đi ngược **không được**: Minh không theo dõi ai,
nên không có mũi tên nào đi ra.

## Tự làm (You Do)

Làm bằng giấy với đồ thị ở mục 2 (đáp án ở `quiz.md`, câu
6, 7, 8):

1. Chạy BFS từ **Lạng Sơn** tới **Thanh Hóa**. Ghi bảng như mục 5 và đường ít
   chặng nhất.
2. Liệt kê các lớp BFS khi xuất phát từ **Lào Cai**.
3. Viết ma trận kề cho 4 đỉnh Hà Nội, Hải Phòng, Ninh Bình, Lào Cai (chỉ xét cạnh
   giữa 4 đỉnh này).

# Khác ở Java và Node.js

Cả ba ngôn ngữ đều **không** có kiểu "đồ thị" dựng sẵn; ta tự ghép danh sách kề
từ bảng băm và danh sách:

- Python: `dict` từ tên đỉnh tới `list` hàng xóm; queue là `collections.deque`
  (`append`, `popleft`); "đã thấy" là `set`.
- Java: `HashMap<String, List<String>>` cho danh sách kề; queue là `ArrayDeque`
  (`offer`, `poll`); "đã thấy" là `HashSet`.
- Node.js (JavaScript): `Map` từ tên đỉnh tới mảng hàng xóm; "đã thấy" là `Set`.
  Không có queue dựng sẵn: đồ thị lớn thì đừng dùng `shift()` (bài 002), mà giữ
  một chỉ số `head` chạy dọc mảng.

# Lỗi hay gặp

- **Quên đánh dấu "đã thấy".** Đồ thị có vòng thì BFS chạy mãi, hoặc một đỉnh
  vào queue nhiều lần.
- **Đánh dấu lúc lấy ra thay vì lúc cho vào.** Một đỉnh có thể bị cho vào queue
  nhiều lần trước khi tới lượt; vẫn ra đúng đáp án nhưng làm thừa việc.
- **Dùng stack mà mong ra đường ngắn nhất.** Stack cho DFS; chỉ queue mới giữ
  thứ tự "gần trước, xa sau".
- **Quên ghi "đến từ đâu".** Biết là tới được đích nhưng không dựng lại được
  đường đi.
- **Dùng BFS cho đường có trọng số.** BFS chỉ tối ưu số chặng; km, giá vé khác
  nhau thì cần thuật toán khác.
- **Ghi cạnh vô hướng một lần.** Trong danh sách kề, cạnh vô hướng phải có ở cả
  hai đầu, nếu không sẽ chỉ đi được một chiều.

# Tóm tắt

- **Đồ thị** = đỉnh + cạnh, mô tả quan hệ bất kỳ; được có vòng, không cần gốc.
  Cây là đồ thị liên thông, không có chu trình.
- **Vô hướng**: cạnh hai chiều. **Có hướng**: cạnh là mũi tên một chiều.
- Lưu bằng **danh sách kề** (`V + E`, mặc định, hợp đồ thị thưa) hoặc **ma trận
  kề** (`V²`, hỏi nối nhau `O(1)`, hợp đồ thị dày).
- **BFS** dùng queue, lan ra từng lớp, cho đường **ít chặng nhất**; phải đánh dấu
  đỉnh đã thấy; tốn `O(V + E)`.
- Bài tiếp theo: `007-searching-and-sorting-ideas`, quay lại tìm nhị phân ở bài
  000 và các cách sắp xếp dữ liệu.
