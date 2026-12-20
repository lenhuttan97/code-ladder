---
title: "Cơ sở dữ liệu là gì"
track: database/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://sqlite.org/about.html  # SQLite About: serverless, self-contained, zero-configuration
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích cơ sở dữ liệu là gì và đưa ví dụ thực tế (danh bạ, đơn hàng, thư viện).
2. Mở một cơ sở dữ liệu SQLite bằng Python (`sqlite3.connect`) và chạy một truy vấn.
3. Chỉ ra trong một bảng mẫu đâu là cột, hàng và ô.
4. Tạo một bảng đơn giản, chèn một bản ghi và đọc lại bằng SELECT.

# Giải thích

Bài này là bài đầu tiên của track `database/core`, chưa có bài học trước.
Cơ sở dữ liệu quan trọng vì ứng dụng thực tế (cửa hàng, ngân hàng, mạng xã hội) lưu
dữ liệu có cấu trúc và cần truy vấn nhanh, chính xác.

## 1. Cơ sở dữ liệu, bảng, hàng, cột

Cơ sở dữ liệu (CSDL) là nơi lưu toàn bộ dữ liệu của một ứng dụng, được tổ chức theo
cấu trúc. Trong CSDL quan hệ (relational database), dữ liệu được lưu trong **bảng**:
mỗi bảng có tên và lưu một loại đối tượng (sách, khách hàng, đơn hàng).

- **Cột** (column): một tính chất, ví dụ `tieu_de` hoặc `gia`. Mỗi cột có kiểu dữ liệu.
- **Hàng** (row / record): một bản ghi, ví dụ một cuốn sách cụ thể.
- Ô giao nhau của một hàng và một cột là một **ô** (cell), chứa một giá trị.

Ví dụ: bảng `sach` có 3 cột (`id`, `tieu_de`, `gia`) và 2 hàng (2 cuốn sách).

## 2. SQLite là gì?

SQLite là một thư viện C, **không cần cài đặt server**. Nó lưu toàn bộ dữ liệu vào
một tập tin (hoặc trong bộ nhớ) và được Python gọi thông qua `sqlite3.connect`.
Khác với PostgreSQL và MySQL (các hệ quản trị cơ sở dữ liệu khác dùng kiểu gõ tĩnh
và thường chạy như một máy chủ riêng), SQLite không có tiến trình server riêng: nó
đọc và ghi trực tiếp vào tập tin. (Nguồn: https://sqlite.org/about.html)

## 3. File `run_sql.py` làm gì?

`run_sql.py` là tập lệnh Python ngắn (hộp đen — bạn không cần chi tiết ngay).
Nó dùng `sqlite3.connect` để mở CSDL, chạy từng lệnh SQL trong file `.sql`,
và in kết quả của các lệnh `SELECT`. Tất cả ví dụ chạy bằng:

```
python3 run_sql.py demo.sql
```

## 4. Mở một file `.db` thực (dữ liệu được lưu)

Ngoài bộ nhớ (`:memory:`), SQLite lưu dữ liệu vào tập tin `.db` trên ổ cứng.
Tập lệnh `open_db_file.py` tạo một file, ghi dữ liệu, đóng kết nối, rồi mở
lại cùng một file để chứng minh dữ liệu vẫn còn.

```python
import sqlite3, tempfile, os
tmpdir = tempfile.mkdtemp()
db_path = os.path.join(tmpdir, "thuvien.db")
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("CREATE TABLE sach (id INTEGER, tieu_de TEXT, gia INTEGER)")
cur.execute("INSERT INTO sach VALUES (1, 'Lap trinh Python', 120000)")
conn.commit()
conn.close()
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT * FROM sach")
for row in cur.fetchall():
    print(" | ".join("" if c is None else str(c) for c in row))
conn.close()
```

Chạy:

```
python3 open_db_file.py
```
Kết quả:

```
1 | Lap trinh Python | 120000
```

Dữ liệu vẫn còn sau khi đóng và mở lại file, vì SQLite ghi vào tập tin `.db`.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE sach (
    id INTEGER,
    tieu_de TEXT,
    gia INTEGER
);
INSERT INTO sach VALUES (1, 'Lap trinh Python', 120000);
INSERT INTO sach VALUES (2, 'Co so du lieu', 95000);
SELECT * FROM sach;
```

Chạy:

```
python3 run_sql.py demo.sql
```
Kết quả:

```
-- SELECT * FROM sach
1 | Lap trinh Python | 120000
2 | Co so du lieu | 95000
```

Lý do từng bước:

- `CREATE TABLE` tạo bảng với 3 cột và kiểu dữ liệu.
- `INSERT INTO` chèn mỗi hàng vào bảng.
- `SELECT * FROM sach` lấy tất cả cột, tất cả hàng; `run_sql.py` in từng hàng.

## Cùng làm (We Do): `we_do.sql`

Bạn hoàn thành chương trình dưới đây để tạo bảng `sach`, chèn 2 cuốn sách, và chọn
toàn bộ cột. Điền vào các chỗ trống, sau chạy `python3 run_sql.py we_do.sql`.

Gợi ý: `id` là số nguyên, `tieu_de` là chuỗi (ghi trong `' '`), `gia` là số.

```sql
CREATE TABLE sach (
    id ____,
    tieu_de ____,
    gia ____
);
INSERT INTO sach VALUES (____, '____', ____);
INSERT INTO sach VALUES (____, '____', ____);
SELECT ____ FROM sach;
```
Đáp án:

```sql
CREATE TABLE sach (
    id INTEGER,
    tieu_de TEXT,
    gia INTEGER
);
INSERT INTO sach VALUES (1, 'Lap trinh Python', 120000);
INSERT INTO sach VALUES (2, 'Co so du lieu', 95000);
SELECT * FROM sach;
```
Kết quả:

```
-- SELECT * FROM sach
1 | Lap trinh Python | 120000
2 | Co so du lieu | 95000
```

## Tự làm (You Do) (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `you_do_1.sql`: tạo bảng `mon_hoc` (`ma`, `ten`, `so_tin_chi`), chèn 2 môn học,
   chọn toàn bộ dữ liệu.
2. `you_do_2.sql`: tạo bảng `khach_hang` (`id`, `ten`, `tuoi`), chèn 3 khách hàng,
   chọn cột `ten` và `tuoi`.
3. `you_do_3.sql`: tạo bảng `san_pham` (`ma`, `ten`, `gia` kiểu `REAL`), chèn 2 sản
   phẩm có giá thập phân, chọn toàn bộ dữ liệu.

# Lỗi hay gặp

## 1. Truy vấn bảng không tồn tại

Sai (`broken_khong_ton_tai.sql`):

```sql
SELECT * FROM khong_ton_tai;
```
Lỗi thực:

```
-- ERROR: no such table: khong_ton_tai
```

Vì sao: bảng `khong_ton_tai` chưa được tạo, nên SQLite không tìm thấy.
Sửa: tạo bảng trước khi truy vấn, hoặc viết lại tên bảng đúng.

## 2. Tạo bảng trùng tên

Sai (`broken_trung_ten.sql`):

```sql
CREATE TABLE sach (
    id INTEGER,
    tieu_de TEXT,
    gia INTEGER
);
CREATE TABLE sach (
    id INTEGER,
    tieu_de TEXT,
    gia INTEGER
);
```
Lỗi thực:

```
-- ERROR: table sach already exists
```

Vì sao: trong một cơ sở dữ liệu, tên bảng phải duy nhất; tạo lại bảng trùng tên bị
lỗi. Sửa: xóa bảng cũ (`DROP TABLE sach`) hoặc đổi tên bảng lần thứ hai.

## 3. Chèn sai số cột

Sai (`broken_sai_cot.sql`):

```sql
CREATE TABLE sach (
    id INTEGER,
    tieu_de TEXT,
    gia INTEGER
);
INSERT INTO sach VALUES (1, 'X');
```
Lỗi thực:

```
-- ERROR: table sach has 3 columns but 2 values were supplied
```

Vì sao: bảng `sach` có 3 cột nhưng lệnh `INSERT` chỉ cung cấp 2 giá trị.
Sửa: cung cấp đúng 3 giá trị theo thứ tự cột, ví dụ `(1, 'X', 50000)`.

## 4. Đoán sai: cần cài server (không phải lỗi, là hiểu lầm)

Người mới học hay nghĩ phải cài đặt máy chủ server (như MySQL) trước khi dùng CSDL.
Kết quả mong đợi: cài đặt phức tạp, cần một máy chủ server chạy riêng.
Kết quả thực: `sqlite3.connect("thuvien.db")` mở một tập tin `.db` trực tiếp, không
cần server nào chạy. Chương trình `open_db_file.py` ở trên đã chạy thành công trên
máy này mà không cần khởi động server MySQL hay PostgreSQL.
Hiểu lầm này không sinh lỗi máy tính nhưng sinh lỗi thiết kế (chọn hệ quản trị
không dùng được).

# Tóm tắt

- Cơ sở dữ liệu lưu dữ liệu có cấu trúc; bảng chứa dữ liệu, cột là tính chất,
  hàng là một bản ghi.
- SQLite không cần server, lưu dữ liệu vào tập tin (hoặc bộ nhớ).
- `sqlite3.connect` mở CSDL; `CREATE TABLE` tạo bảng, `INSERT` thêm hàng,
  `SELECT` đọc dữ liệu. Tên bảng phải duy nhất; số giá trị INSERT phải khớp
  số cột.

Bài tiếp theo: `002-tables-rows-columns` — tạo bảng và chọn kiểu dữ liệu cho cột.
