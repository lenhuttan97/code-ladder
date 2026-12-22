---
title: ""Bên trong B-tree: vì sao vài lần đọc là đủ cho một tỷ hàng""
track: database/core
level: L4
prereqs:
  - tracks/database/core/L2-mid/018-indexes-basics
  - tracks/database/core/L3-senior/026-explain-basics
status: verified
scene3d: null
sources:
  - https://use-the-index-luke.com/sql/anatomy/the-tree
  - https://sqlite.org/fileformat2.html  # b-tree page types, page header
  - https://www.postgresql.org/docs/current/btree.html  # leaf links, page split
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ một B-tree nhỏ và chỉ đường đi khi tìm một khóa.
2. Mô tả việc tách trang (page split) khi chèn vào một trang đầy.
3. Ước lượng số tầng của cây từ số hàng và số khóa mỗi trang.
4. Giải thích vì sao truy vấn khoảng rẻ hơn nhiều lần tra riêng lẻ.

# Giải thích

Bài 018 tạo index, bài 026 đọc `SEARCH` trong kế hoạch truy vấn. Cả hai coi index như hộp đen: đưa khóa vào, hàng hiện ra. Bài này mở hộp đó, để bạn đoán được khi nào index nhanh và khi nào nó phình to.

## Ổ đĩa đọc theo trang

Cơ sở dữ liệu không đọc từng hàng từ đĩa. Nó đọc cả **trang** (page), một khối có kích thước cố định: SQLite mặc định 4 KB, PostgreSQL 8 KB, InnoDB của MySQL 16 KB. Vì vậy chi phí được đếm bằng số trang phải đọc.

Cây nhị phân có mỗi nút một khóa, nên một triệu khóa cần khoảng 20 bước, mỗi bước có thể là một trang khác. **B-tree** nhét hàng trăm khóa vào một trang. Cây vì thế rất thấp.

## Hai loại trang

- **Trang trong** (inner page) chứa khóa phân cách và con trỏ tới trang con. Nó chỉ để dẫn đường.
- **Trang lá** (leaf page) chứa các khóa thật, đã sắp thứ tự, kèm hàng hoặc địa chỉ của hàng.

Kiểu cây để toàn bộ dữ liệu ở lá có tên riêng là **B+tree**. Các cơ sở dữ liệu quen gọi chung là B-tree.

## Tách trang

Chèn vào trang đầy thì trang bị **tách** đôi: nửa sau chuyển sang trang mới, và khóa đầu của trang mới được báo lên trang cha. Nếu trang cha cũng đầy, nó lại tách. Khi gốc tách, cây cao thêm một tầng. Cây mọc từ gốc lên, nên mọi lá luôn ở cùng độ sâu.

## Lá nối với nhau

Mỗi lá trong PostgreSQL và InnoDB giữ liên kết tới lá kế bên. Tìm khoảng chỉ cần đi từ gốc xuống một lần, rồi đi ngang. SQLite không lưu liên kết này; nó quay lại trang cha đang giữ sẵn trong bộ nhớ để tìm lá kế tiếp. Hiệu quả gần như nhau.

# Ví dụ

`btree.py` là một B+tree chạy được, khoảng 80 dòng. Hai hàm quan trọng nhất là chèn và tách trang. Các ví dụ dùng trang chứa tối đa 4 khóa để vẽ được ra giấy.

## Ví dụ mẫu (I Do): chèn rồi tìm

```python
    def _split(self, page):
        self.splits += 1
        middle = len(page.keys) // 2
        separator = page.keys[middle]
        if page.is_leaf:
            right = Page(page.keys[middle:])
            right.next_leaf, page.next_leaf = page.next_leaf, right
        else:
            right = Page(page.keys[middle + 1:], page.children[middle + 1:])
            page.children = page.children[:middle + 1]
        page.keys = page.keys[:middle]
        return separator, right
```

Lá và trang trong tách hơi khác nhau:

- Lá giữ lại khóa phân cách (`middle:`), vì khóa đó gắn với dữ liệu thật.
- Trang trong đẩy hẳn khóa phân cách lên cha (`middle + 1:`), vì nó chỉ dùng để dẫn đường.

Chạy `demo.py`:

```python
from btree import BTree

tree = BTree(capacity=4)
for key in [10, 20, 30, 40]:
    tree.insert(key)
print("4 keys   ", list(tree.levels()))

tree.insert(25)
print("insert 25", list(tree.levels()))

for key in [50, 60, 35, 70, 80, 90, 45, 55, 65]:
    tree.insert(key)
for depth, pages in enumerate(tree.levels()):
    print(f"level {depth}  ", pages)

print("contains 55:", tree.contains(55))
print("between 35 and 60:", tree.between(35, 60))
```

```
4 keys    [[[10, 20, 30, 40]]]
insert 25 [[[25]], [[10, 20], [25, 30, 40]]]
level 0   [[25, 40, 60, 70]]
level 1   [[10, 20], [25, 30, 35], [40, 45, 50, 55], [60, 65], [70, 80, 90]]
contains 55: (True, 2)
between 35 and 60: ([35, 40, 45, 50, 55, 60], 4)
```

Đọc từng bước:

1. Bốn khóa đầu vừa một trang. Trang đó vừa là gốc vừa là lá.
2. Chèn 25 thì trang có 5 khóa, quá sức chứa. Nó tách thành `[10, 20]` và `[25, 30, 40]`. Số 25 được báo lên gốc mới. Số 25 xuất hiện hai lần: ở gốc để dẫn đường, ở lá để giữ dữ liệu.
3. Tìm 55: ở gốc `[25, 40, 60, 70]`, 55 nằm giữa 40 và 60, nên xuống trang con thứ ba. Tổng cộng 2 trang.
4. Tìm khoảng 35–60: xuống lá chứa 35 mất 2 trang, rồi đi ngang thêm 2 lá. Bảy khóa mà chỉ đọc 4 trang.

## Cây cao bao nhiêu?

Giả sử mỗi lá chứa 100 hàng và mỗi trang trong trỏ tới 400 trang con (`height.py`):

```python
def height(rows, rows_per_leaf, children_per_page):
    pages = -(-rows // rows_per_leaf)
    levels = 1
    while pages > 1:
        pages = -(-pages // children_per_page)
        levels += 1
    return levels
```

```
        1,000 rows: 2 levels, binary tree: 10
    1,000,000 rows: 3 levels, binary tree: 20
  100,000,000 rows: 4 levels, binary tree: 27
1,000,000,000 rows: 4 levels, binary tree: 30
```

Mỗi tầng nhân sức chứa lên 400 lần. Đi từ 100 triệu lên một tỷ hàng mà cây không cao thêm tầng nào. Gốc và các trang trong thường nằm sẵn trong bộ nhớ đệm, nên một lần tra thường chỉ đọc đĩa một hai lần.

## Nhìn cây thật trong file SQLite

Con số trên có thực tế không? File SQLite là một dãy trang liên tiếp, và byte đầu của mỗi trang B-tree cho biết loại trang. `sqlite_pages.py` tạo bảng 100 000 hàng rồi đếm:

```python
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path

PAGE_TYPES = {2: "inner index", 5: "inner table", 10: "leaf index", 13: "leaf table"}

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "shop.db"
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA page_size = 4096")
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, note TEXT NOT NULL)")
    conn.executemany("INSERT INTO orders VALUES (?, ?)", ((n, "x" * 80) for n in range(1, 100_001)))
    conn.commit()
    conn.close()

    data = path.read_bytes()

page_size = int.from_bytes(data[16:18], "big")
print("page size:", page_size)
print("pages:", len(data) // page_size)

counts = Counter()
for start in range(page_size, len(data), page_size):
    counts[PAGE_TYPES[data[start]]] += 1
for name, count in sorted(counts.items()):
    print(f"{name}: {count}")
print("rows per leaf:", 100_000 // counts["leaf table"])
print("leaves per inner page:", round(counts["leaf table"] / counts["inner table"]))
```

```
page size: 4096
pages: 2231
inner table: 7
leaf table: 2223
rows per leaf: 44
leaves per inner page: 318
```

Hơn 2200 lá chỉ cần 7 trang trong để dẫn đường. Bảy trang là 28 KB, giữ trong bộ nhớ thoải mái. Script bỏ qua trang đầu tiên của file, vì trang đó có thêm phần đầu file dài 100 byte.

## Cùng làm (We Do): chèn 65 vào cây

Lá `[60, 62, 64, 66]` đã đầy, cha của nó là `[60, 80]`. Chèn 65. Điền vào chỗ trống:

```
1. Sau khi chèn, lá tạm thời là  [60, 62, 64, 65, 66]
2. middle = 5 // 2 = 2, nên khóa phân cách là  ____
3. Lá trái: ____          Lá phải: ____
4. Trang cha thành: ____
```

Gợi ý: khóa phân cách có ở lại lá phải không? Trang cha còn chỗ không?

Đáp án: khóa phân cách là 64; lá trái `[60, 62]`, lá phải `[64, 65, 66]`; cha thành `[60, 64, 80]`. Cha có 3 khóa, chưa quá 4, nên việc tách dừng ở đây. Phần lớn lần chèn không tách trang nào, và khi có tách thì hiếm khi lan tới gốc.

## Tự làm (You Do)

Làm trên giấy trước, rồi so với `you_do.py`.

1. Trang chứa tối đa 2 khóa. Chèn lần lượt 1 đến 7. Những lần chèn nào gây tách trang?
2. Bảng một triệu hàng, 100 hàng mỗi lá, 400 con mỗi trang trong. Lấy 1000 hàng có khóa liền nhau: tra riêng 1000 lần thì đọc bao nhiêu trang? Đọc một khoảng thì bao nhiêu?
3. Cây 3 tầng với cùng thông số chứa được tối đa bao nhiêu hàng?

```python
from btree import BTree
from height import height


def split_positions(keys, capacity):
    """Exercise 1: which inserts cause at least one split?"""
    tree, positions = BTree(capacity), []
    for key in keys:
        before = tree.splits
        tree.insert(key)
        if tree.splits > before:
            positions.append(key)
    return positions


def lookup_cost(rows, wanted, rows_per_leaf, children_per_page):
    """Exercise 2: pages read by `wanted` separate lookups and by one range scan."""
    levels = height(rows, rows_per_leaf, children_per_page)
    separate = wanted * levels
    scan = levels + -(-wanted // rows_per_leaf) - 1
    return separate, scan


def largest_table(levels, rows_per_leaf, children_per_page):
    """Exercise 3: the most rows a tree with this many levels can hold."""
    return rows_per_leaf * children_per_page ** (levels - 1)


if __name__ == "__main__":
    print(split_positions([1, 2, 3, 4, 5, 6, 7], capacity=2))
    print(lookup_cost(1_000_000, 1_000, 100, 400))
    print(f"{largest_table(3, 100, 400):,}")
```

```
[3, 4, 5, 6, 7]
(3000, 12)
16,000,000
```

Bài 2 cho thấy khác biệt lớn: 3000 trang so với 12 trang.

# Lỗi hay gặp

## 1. "Khóa tăng dần luôn cho cây gọn, khóa ngẫu nhiên luôn làm cây phình"

`misconception_random_keys.py` chèn cùng 20 000 khóa theo hai thứ tự, vào cây nhỏ của ta và vào SQLite:

```
increasing: small tree 399 leaves, SQLite 447 pages
random: small tree 285 leaves, SQLite 502 pages
```

Cây của ta cho kết quả ngược với lời truyền miệng: khóa tăng dần tốn **nhiều** lá hơn. Luôn tách ở giữa thì nửa trái bị bỏ lại vơi một nửa, và không khóa nào quay lại lấp chỗ đó.

Trong SQLite thì khóa tăng dần gọn hơn, nhưng chỉ khoảng 11%. SQLite có xử lý riêng khi chèn vào cuối bảng: để trang cũ đầy và mở trang mới. Với khóa ngẫu nhiên, nó chia lại hàng với các trang bên cạnh trước khi mở trang mới, nên cũng không phình nhiều. PostgreSQL và InnoDB có cách xử lý riêng của chúng, và con số sẽ khác.

Vậy độ gọn phụ thuộc vào cách sản phẩm tách trang, không phải tính chất tự có của B-tree. Khóa ngẫu nhiên có một cái giá khác thường đáng lo hơn: mỗi lần chèn rơi vào một lá khác nhau, nên bộ nhớ đệm phải giữ gần như cả index.

## 2. "Một triệu hàng thì phải khoảng 20 lần đọc đĩa"

Con số 20 là log cơ số 2, đúng với cây nhị phân. B-tree rẽ hàng trăm nhánh mỗi trang, nên chỉ có 3 tầng. Sửa: đếm bằng trang, dùng cơ số là số con của một trang.

## 3. "Xóa nửa bảng thì file nhỏ đi một nửa"

Xóa hàng để lại chỗ trống trong trang. Chỗ đó được dùng lại cho lần chèn sau, còn file thường giữ nguyên kích thước. Muốn trả chỗ cho hệ điều hành phải dựng lại bảng, như `VACUUM` của SQLite hoặc `VACUUM FULL` của PostgreSQL (lệnh sau khóa bảng trong lúc chạy).

## 4. Đánh index cho cột rất dài mà không nghĩ tới sức chứa

Khóa càng dài thì mỗi trang chứa càng ít, cây càng cao và index càng to. UUID dạng chuỗi dài 36 byte; dạng nhị phân chỉ 16 byte. Sửa: dùng kiểu gọn nhất biểu diễn đúng dữ liệu.

# Tóm tắt

- Chi phí của index tính bằng số trang phải đọc.
- Trang trong dẫn đường, trang lá giữ dữ liệu đã sắp.
- Trang đầy thì tách đôi và báo một khóa lên cha; cây mọc từ gốc nên mọi lá cùng độ sâu.
- Mỗi trang rẽ hàng trăm nhánh, nên một tỷ hàng chỉ cần khoảng 4 tầng.
- Truy vấn khoảng đi xuống một lần rồi đi ngang qua các lá.

Bài tiếp theo: `034-mvcc-wal-concepts`, làm sao đọc và ghi cùng lúc mà không mất dữ liệu.
