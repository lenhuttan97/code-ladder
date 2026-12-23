---
title: "Cơ sở dữ liệu là gì"
track: database/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://sqlite.org/about.html  # SQLite không có server riêng, đọc ghi thẳng vào file
  - https://sqlite.org/lang_createtable.html  # CREATE TABLE
  - https://docs.python.org/3/library/sqlite3.html  # module sqlite3 có sẵn trong Python
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích cơ sở dữ liệu là gì và nêu một ví dụ thực tế.
2. Chỉ ra đâu là bảng, cột, hàng và ô trong một bảng mẫu.
3. Tạo một bảng đơn giản, thêm hai hàng và đọc lại bằng `SELECT`.
4. Mở một file cơ sở dữ liệu SQLite và kiểm tra dữ liệu còn đó sau khi đóng.

# Giải thích

Đây là bài đầu tiên của track `database/core`. Bạn cần máy đã cài Python 3 để
chạy ví dụ (cách cài ở `python/core#001`), không cần biết lập trình Python.

Hãy tưởng tượng một quán trà sữa ghi đơn hàng vào sổ tay. Vài chục đơn thì vẫn
tìm được. Khi có vài nghìn đơn, câu hỏi "tháng này Lan mua mấy lần?" sẽ mất cả
buổi lật sổ. Cơ sở dữ liệu giải quyết đúng việc đó: cất dữ liệu có trật tự để hỏi
là có câu trả lời.

## 1. Cơ sở dữ liệu, bảng, hàng, cột

**Cơ sở dữ liệu** (CSDL, database) là nơi cất dữ liệu của một ứng dụng theo cấu
trúc rõ ràng. Loại phổ biến nhất là CSDL **quan hệ**: dữ liệu nằm trong các
**bảng**, mỗi bảng chứa một loại đối tượng như sách, khách hàng hay đơn hàng.

Bảng `books`:

| id | title | price |
|---|---|---|
| 1 | Lập trình Python | 120000 |
| 2 | Cơ sở dữ liệu | 95000 |

- **Cột** (column) là một tính chất: `id`, `title`, `price`. Bảng này có 3 cột.
- **Hàng** (row), còn gọi là bản ghi, là một đối tượng cụ thể: một cuốn sách.
  Bảng này có 2 hàng; dòng tên cột không tính là hàng.
- **Ô** là chỗ một hàng gặp một cột, chứa một giá trị, ví dụ `95000`.

## 2. SQL và SQLite

**SQL** là ngôn ngữ để ra lệnh cho CSDL. Bài này dùng ba lệnh: `CREATE TABLE` tạo
bảng, `INSERT INTO` thêm hàng, `SELECT` đọc dữ liệu.

**SQLite** là phần mềm hiểu SQL. Nó cất cả CSDL trong một file, và Python có sẵn
nó nên bạn không phải cài gì thêm. PostgreSQL và MySQL cũng hiểu SQL nhưng chạy
thành một chương trình riêng, gọi là server; bạn sẽ gặp chúng ở bài 015.

## 3. Cách chạy ví dụ

Trong thư mục `code/` có `run_sql.py`. Chương trình này đọc một file `.sql`, chạy
từng lệnh rồi in kết quả. Bạn chỉ cần biết cách gọi:

```bash
python3 run_sql.py demo.sql
```

Trên Windows, nếu máy không nhận `python3` thì gõ `python`. Mỗi lần chạy,
`run_sql.py` bắt đầu với một CSDL trống, nên bạn chạy lại bao nhiêu lần cũng được.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE books (
    id INTEGER,
    title TEXT,
    price INTEGER
);
INSERT INTO books VALUES (1, 'Lập trình Python', 120000);
INSERT INTO books VALUES (2, 'Cơ sở dữ liệu', 95000);
SELECT * FROM books;
```

Kết quả:

```text
-- SELECT * FROM books
1 | Lập trình Python | 120000
2 | Cơ sở dữ liệu | 95000
```

Dòng bắt đầu bằng `--` là câu lệnh vừa chạy, các dòng dưới là dữ liệu.

Vì sao viết thế này?

- Tạo bảng trước, vì phải có bảng mới có chỗ để thêm hàng.
- Mỗi cột ghi tên rồi tới kiểu: `INTEGER` là số nguyên, `TEXT` là chữ. Bài 002
  nói kỹ về kiểu.
- Các giá trị trong `VALUES` xếp đúng thứ tự cột. Chữ nằm trong nháy đơn `' '`,
  số thì không.
- Dấu `*` nghĩa là "mọi cột".
- Mỗi lệnh kết thúc bằng dấu `;`.

## Mở một file `.db` thật: `open_db_file.py`

`run_sql.py` cất dữ liệu trong bộ nhớ, chạy xong là mất. Chương trình dưới đây ghi
vào file `library.db`, đóng lại, rồi mở lần nữa để xem dữ liệu còn không.

```python
import os
import sqlite3
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "library.db")

    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE books (id INTEGER, title TEXT, price INTEGER)")
    conn.execute("INSERT INTO books VALUES (1, 'Lập trình Python', 120000)")
    conn.commit()
    conn.close()

    conn = sqlite3.connect(path)
    for row in conn.execute("SELECT * FROM books"):
        print(row)
    conn.close()
```

Kết quả:

```text
(1, 'Lập trình Python', 120000)
```

Chưa cần hiểu từng dòng Python. Hãy để ý hai lần `sqlite3.connect(path)`: lần đầu
tạo file và ghi, lần sau mở lại đúng file đó và vẫn đọc được cuốn sách. Không có
server nào phải bật. Ví dụ đặt file trong thư mục tạm để không để lại rác.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: lập một danh bạ có hai người. Kết quả cần đạt:

```text
-- SELECT * FROM contacts
1 | Lan | 0901234567
2 | Minh | 0912345678
```

Chép khung dưới đây vào một file mới, điền các chỗ `____`, rồi chạy bằng
`run_sql.py`. Gợi ý: số điện thoại bắt đầu bằng 0 và không ai đem cộng trừ nó, vậy
nó là số hay là chữ?

```sql
CREATE TABLE contacts (
    id INTEGER,
    name ____,
    phone ____
);
INSERT INTO contacts VALUES (1, 'Lan', '0901234567');
INSERT INTO contacts VALUES (____, ____, ____);
SELECT ____ FROM ____;
```

Đáp án (`we_do.sql`):

```sql
CREATE TABLE contacts (
    id INTEGER,
    name TEXT,
    phone TEXT
);
INSERT INTO contacts VALUES (1, 'Lan', '0901234567');
INSERT INTO contacts VALUES (2, 'Minh', '0912345678');
SELECT * FROM contacts;
```

Số điện thoại phải là `TEXT`. Nếu cất như số, số 0 ở đầu sẽ biến mất.

## Tự làm (You Do)

Đáp án nằm trong `code/` và được `run.sh` kiểm tra.

1. `you_do_1.sql`: tạo bảng `courses` (`id`, `name`, `credits`), thêm 2 môn học,
   đọc toàn bộ.
2. `you_do_2.sql`: tạo bảng `customers` (`id`, `name`, `age`), thêm 3 người, đọc
   toàn bộ. Trước khi chạy, đoán xem có mấy hàng, mấy cột.
3. `you_do_3.sql`: tự chọn cột cho bảng `orders` của quán trà sữa (ai mua, mua
   món gì, bao nhiêu tiền), thêm 2 đơn, đọc toàn bộ.

# Lỗi hay gặp

## 1. Hỏi một bảng chưa có

Sai (`broken_missing_table.sql`):

```sql
SELECT * FROM missing_table;
```

Lỗi thật:

```text
-- ERROR: no such table: missing_table
```

Vì sao: chưa có bảng nào tên như vậy, do chưa tạo hoặc gõ sai tên. Cách sửa: so lại
tên bảng với lệnh `CREATE TABLE`.

## 2. Tạo hai bảng trùng tên

Sai (`broken_duplicate_table.sql`):

```sql
CREATE TABLE books (
    id INTEGER,
    title TEXT,
    price INTEGER
);
CREATE TABLE books (
    id INTEGER,
    title TEXT,
    price INTEGER
);
```

Lỗi thật:

```text
-- ERROR: table books already exists
```

Vì sao: trong một CSDL, mỗi bảng phải có tên riêng. Cách sửa: bỏ lệnh thứ hai, hoặc
đặt tên khác nếu bạn cần thêm một bảng nữa.

## 3. Thiếu giá trị khi thêm hàng

Sai (`broken_missing_value.sql`):

```sql
CREATE TABLE books (
    id INTEGER,
    title TEXT,
    price INTEGER
);
INSERT INTO books VALUES (1, 'Lập trình Python');
```

Lỗi thật:

```text
-- ERROR: table books has 3 columns but 2 values were supplied
```

Vì sao: bảng có 3 cột mà lệnh chỉ đưa 2 giá trị. SQLite không tự đoán cột nào bị
thiếu. Cách sửa: đưa đủ 3 giá trị, ví dụ `(1, 'Lập trình Python', 120000)`.

# Tóm tắt

- Cơ sở dữ liệu cất dữ liệu có cấu trúc để hỏi lại nhanh.
- Bảng chứa một loại đối tượng; cột là tính chất; hàng là một đối tượng cụ thể.
- `CREATE TABLE` tạo bảng, `INSERT INTO` thêm hàng, `SELECT` đọc dữ liệu.
- SQLite cất CSDL trong một file và không cần server.
- Số giá trị trong `VALUES` phải bằng số cột.

Bài tiếp theo: `002-tables-rows-columns` — chọn kiểu cho từng cột và ngăn dữ liệu
sai bằng ràng buộc.
