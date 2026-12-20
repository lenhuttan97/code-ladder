---
title: "Cây: dữ liệu lồng nhau, và cây nhị phân tìm kiếm"
track: dsa/core
level: L0
prereqs:
  - tracks/dsa/core/L0-beginner/004-recursion
status: verified
scene3d: null
sources:
  - https://mitpress.mit.edu/9780262033848/introduction-to-algorithms/  # CLRS 3rd ed., §10.4 Representing rooted trees (pp. 246–248); ch. 12 Binary search trees, §12.1–12.3 (pp. 286–298)
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 6: a tree is a graph with no edges pointing back (p. 113)
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/TreeMap.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Gọi đúng tên các phần của một **cây**: nút, gốc, cha, con, lá, cây con, chiều cao.
- Thấy cây là cấu trúc **đệ quy**: mỗi nút con là gốc của một cây nhỏ hơn.
- Phân biệt **cây nhị phân** và **cây nhị phân tìm kiếm** (BST).
- Tìm và thêm được một giá trị vào BST bằng tay, và biết vì sao tốc độ phụ thuộc
  vào **chiều cao** của cây.
- Biết ba cách duyệt cây (trước, giữa, sau) và cách nào cho ra dãy đã sắp xếp.

# Giải thích

## 1. Dữ liệu không xếp thành hàng

Mảng, danh sách liên kết, stack, queue (bài 001, 002) đều xếp dữ liệu thành
**một hàng**: mỗi món có nhiều nhất một món "kế tiếp".

Nhưng nhiều thứ ngoài đời không xếp hàng mà **phân nhánh**. Mở ổ đĩa máy tính:

```
Ổ D
├── Học tập
│   ├── Toán
│   └── Văn
├── Ảnh
│   └── Tết 2026
└── Nhạc
```

Thư mục `Ổ D` chứa ba thư mục, `Học tập` lại chứa hai thư mục, cứ thế lồng xuống.
Sơ đồ phòng ban một công ty cũng vậy: giám đốc → các trưởng phòng → nhân viên.
Cấu trúc dữ liệu cho kiểu "một cái chứa nhiều cái, mỗi cái lại chứa nhiều cái"
gọi là **cây** (tree).

## 2. Gọi tên các phần của cây

Vẽ cây thư mục ở trên theo kiểu sách vở, gốc ở **trên cùng** (cây lộn ngược):

```
                 Ổ D                 ← gốc
              /   |    \
       Học tập   Ảnh    Nhạc         ← con của Ổ D
        /   \      |
     Toán   Văn  Tết 2026            ← lá: không có con
```

- **Nút** (node): mỗi ô (`Ổ D`, `Ảnh`, `Toán`…).
- **Cạnh**: đường nối hai nút.
- **Gốc** (root): nút trên cùng, không có cha. Cây chỉ có **một** gốc.
- **Cha / con**: `Học tập` là cha của `Toán` và `Văn`. Mỗi nút (trừ gốc) có
  **đúng một cha**.
- **Lá** (leaf): nút không có con (`Toán`, `Văn`, `Tết 2026`, `Nhạc`).
- **Cây con** (subtree): một nút cùng mọi thứ bên dưới nó. `Học tập`, `Toán`,
  `Văn` là một cây con.
- **Độ sâu** của một nút: số cạnh từ gốc xuống nó. `Ổ D` sâu 0, `Toán` sâu 2.
- **Chiều cao** của cây: độ sâu lớn nhất. Cây trên cao 2.

Điều làm cây khác các cấu trúc khác: đi từ gốc xuống một nút bất kỳ chỉ có
**đúng một đường**, và **không có vòng**: đi xuống mãi không bao giờ quay lại chỗ
cũ. (Bài 006 sẽ bỏ luật này và được **đồ thị**; nói cách khác, cây là một loại
đồ thị đặc biệt.)

## 3. Cây là cấu trúc đệ quy

Nhìn lại hình: cắt `Học tập` ra khỏi `Ổ D`, ta được một **cây nhỏ hơn** có gốc là
`Học tập`. Mỗi nút con là gốc của một cây con. Bên trong cây có cây y hệt, chỉ
nhỏ hơn: đúng dấu hiệu của đệ quy ở bài 004.

Vì vậy việc trên cây thường viết đệ quy rất gọn. Đếm số nút:

```
demNut(nút):
    nếu nút rỗng:   trả về 0                         ← trường hợp cơ sở
    ngược lại:      trả về 1 + tổng demNut(từng con)  ← trường hợp đệ quy
```

Chiều cao cũng vậy: chiều cao cây = 1 + chiều cao cây con **cao nhất** (cây chỉ có
gốc thì cao 0).

## 4. Cây nhị phân: mỗi nút tối đa hai con

**Cây nhị phân** (binary tree) là cây mà mỗi nút có **nhiều nhất hai con**, gọi
rõ là **con trái** và **con phải**.

Lưu cây nhị phân trong bộ nhớ giống danh sách liên kết ở bài 001, chỉ khác là mỗi
nút giữ **hai** mảnh giấy chỉ đường thay vì một (CLRS §10.4):

```
nút = [ giá trị | địa chỉ con trái | địa chỉ con phải ]
```

Con nào không có thì mảnh giấy để trống. Chỉ cần nhớ địa chỉ **gốc** là đi được
tới mọi nút, giống như chỉ cần nhớ `head` của danh sách liên kết.

## 5. Cây nhị phân tìm kiếm (BST)

Cây nhị phân tự nó chưa giúp tìm nhanh. Thêm **một luật** thì có:

> Với **mọi** nút: mọi giá trị ở cây con **trái** nhỏ hơn nó, mọi giá trị ở cây
> con **phải** lớn hơn nó.

Cây giữ luật này gọi là **cây nhị phân tìm kiếm** (binary search tree, BST; CLRS
§12.1). (Bài này giả sử không có giá trị trùng; sách cho phép trùng bằng "nhỏ hơn
hoặc bằng", ý tưởng không đổi.)

Ví dụ: kho hàng cất hộp theo **mã số**. Thủ kho xếp hộp thành BST:

```
                 50
              /      \
           30          70
          /  \        /  \
        20    40    60    80
```

Mọi số bên trái 50 đều nhỏ hơn 50, mọi số bên phải đều lớn hơn 50. Luật đúng ở
**mọi** nút, không chỉ ở gốc: bên trái 30 là 20, bên phải 30 là 40.

**Tìm mã 60:**

1. Ở 50: 60 > 50 → rẽ **phải**. Cả nửa trái bị bỏ.
2. Ở 70: 60 < 70 → rẽ **trái**.
3. Ở 60: thấy.

Mỗi bước bỏ hẳn một cây con, rất giống **tìm nhị phân** ở bài 000 (mở giữa, bỏ
một nửa). Tìm mã 65: đi 50 → 70 → 60 → định rẽ phải nhưng không có con: **không
có** mã 65.

**Thêm mã 65:** đi y như khi tìm, tới chỗ trống đó thì gắn 65 vào làm con phải
của 60. Luật BST vẫn giữ nguyên.

## 6. Chiều cao quyết định tốc độ

Tìm, thêm (và xóa) trong BST đều đi **một đường từ gốc xuống**, nên tốn số bước
bằng chiều cao `h` của cây: `O(h)` (CLRS ch. 12).

Chiều cao lại phụ thuộc vào **thứ tự thêm**:

- Thêm 50, 30, 70, 20, 40, 60, 80 → cây cân đối như hình trên, 7 nút mà chỉ cao 2.
  Cây cân đối có `n` nút thì cao khoảng `log n`: một triệu mã chỉ cần khoảng 20
  bước, giống tìm nhị phân.
- Thêm 20, 30, 40, 50, 60, 70, 80 (đã tăng dần) → mỗi số mới đều lớn hơn mọi số
  cũ, nên luôn rẽ phải:

```
20
  \
   30
     \
      40
        \
         …  80
```

Cây lệch thành một **danh sách liên kết**: cao `n − 1`, tìm tốn `O(n)`. Mất hết lợi
thế.

Các cây **tự cân bằng** (ví dụ cây đỏ-đen, CLRS ch. 13) tự xoay lại sau mỗi lần
thêm, xóa để chiều cao luôn khoảng `log n`. Thư viện chuẩn dùng loại này; bài
này chỉ cần nhớ: **BST nhanh khi cây cân đối**.

## 7. Ba cách duyệt cây

**Duyệt** là ghé thăm mọi nút, mỗi nút một lần. Với cây nhị phân, ở mỗi nút ta
phải làm ba việc: thăm **nút này**, duyệt cây con **trái**, duyệt cây con
**phải**. Đổi thứ tự ba việc đó ta được ba cách (CLRS §12.1):

| Cách duyệt | Thứ tự | Với cây ở mục 5 |
|---|---|---|
| **Trước** (preorder) | nút → trái → phải | 50, 30, 20, 40, 70, 60, 80 |
| **Giữa** (inorder) | trái → nút → phải | 20, 30, 40, 50, 60, 70, 80 |
| **Sau** (postorder) | trái → phải → nút | 20, 40, 30, 60, 80, 70, 50 |

Duyệt **giữa** một BST cho ra các giá trị **theo thứ tự tăng dần**: mọi thứ bên
trái nhỏ hơn được in trước, rồi tới nút, rồi mọi thứ bên phải lớn hơn. Duyệt
nào cũng ghé mỗi nút một lần: `O(n)`.

Cả ba đều viết đệ quy tự nhiên, ví dụ duyệt giữa:

```
duyetGiua(nút):
    nếu nút rỗng: dừng
    duyetGiua(con trái)
    thăm nút
    duyetGiua(con phải)
```

## 8. BST, bảng băm hay mảng đã sắp xếp?

| | Mảng đã sắp xếp | Bảng băm (bài 003) | BST cân đối |
|---|---|---|---|
| Tìm | `O(log n)` (tìm nhị phân) | `O(1)` trung bình | `O(log n)` |
| Thêm, xóa | `O(n)` (phải dời) | `O(1)` trung bình | `O(log n)` |
| Giữ thứ tự | Có | **Không** | Có |
| Hỏi "số nhỏ nhất", "mã gần 65 nhất" | Nhanh | Phải xét hết | Nhanh: `O(log n)` |

Chỉ cần tra theo khóa thì bảng băm thắng. Cần **vừa** thêm, xóa nhanh **vừa** giữ
thứ tự (liệt kê theo mã, tìm mã nhỏ nhất, tìm mã gần nhất) thì dùng BST cân đối.

# Ví dụ

Bài L0 không có code. Làm bằng giấy (đáp án ở `quiz.md`, câu 6, 7, 8):

1. Thêm lần lượt 40, 20, 60, 10, 30, 50, 70, 35 vào một BST rỗng. Vẽ cây. Chiều
   cao bao nhiêu?
2. Trên cây vừa vẽ, ghi đường đi khi tìm 35 và khi tìm 55.
3. Viết kết quả duyệt trước, giữa, sau của cây đó.

# Khác ở Java và Node.js

- Python không có sẵn BST: `dict` và `set` là bảng băm, không giữ thứ tự khóa.
  Cần dãy có thứ tự thì sắp xếp riêng, hoặc tự cài BST ở Phần B (bài 015).
- Java có sẵn `TreeMap` và `TreeSet`: cây đỏ-đen (một loại BST tự cân bằng), giữ
  khóa theo thứ tự, tìm, thêm, xóa `O(log n)` (theo tài liệu Java). Chúng còn trả
  lời được câu "khóa nhỏ nhất", "khóa gần nhất lớn hơn hoặc bằng x".
- Node.js (JavaScript): như Python, `Map` và `Set` không phải cây và không sắp
  khóa theo giá trị (chỉ nhớ thứ tự thêm vào). Không có BST dựng sẵn.

# Lỗi hay gặp

- **Chỉ kiểm luật BST ở nút cha với con trực tiếp.** Luật áp cho **cả cây con**:
  một số nằm ở cây con trái của 50 thì phải nhỏ hơn 50, dù nó là "con phải" của
  30.
- **Nghĩ BST lúc nào cũng `O(log n)`.** Chỉ khi cây cân đối. Thêm dữ liệu đã sắp
  xếp vào BST thường làm cây lệch thành danh sách, tốn `O(n)`.
- **Nhầm cây nhị phân với BST.** Cây nhị phân chỉ giới hạn số con; BST thêm luật
  trái nhỏ, phải lớn.
- **Nhầm chiều cao với số nút.** 7 nút cân đối cao 2; 7 nút xếp thành một nhánh
  cao 6.
- **Nhầm ba cách duyệt.** Mẹo: tên gọi chỉ **vị trí của nút** so với hai cây con
  (trước, giữa, sau); trái luôn đi trước phải.

# Tóm tắt

- **Cây**: dữ liệu phân nhánh, một gốc, mỗi nút một cha, không có vòng.
- Cây là cấu trúc **đệ quy**: mỗi con là gốc một cây con. Việc trên cây viết đệ
  quy rất gọn.
- **Cây nhị phân**: mỗi nút tối đa hai con. **BST**: thêm luật trái nhỏ, phải lớn
  ở mọi nút.
- Tìm, thêm trong BST tốn `O(h)`: cân đối thì `O(log n)`, lệch thì `O(n)`.
- Ba cách duyệt: trước, giữa, sau. Duyệt giữa BST cho dãy tăng dần.
- Bài tiếp theo: `006-graphs`, bỏ luật "một cha, không vòng" của cây để mô tả
  mạng lưới bất kỳ.
