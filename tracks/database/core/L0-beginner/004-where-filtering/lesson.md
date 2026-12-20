---
title: "Lọc với WHERE"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/003-select-basics
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_expr.html  # SQLite expressions: WHERE, comparison, LIKE, IN, NULL
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết `WHERE` với các phép so sánh (`=`, `<`, `>`, `<=`, `>=`, `<>`) để lọc hàng.
2. Kết hợp nhiều điều kiện bằng `AND` và `OR`.
3. Dùng `LIKE` tìm chuỗi và `IN` chọn nhiều giá trị.
4. Phân biệt `IS NULL` (tìm hàng thiếu giá trị) và `= NULL` (không trả hàng nào).

# Giải thích

Bài 003 đã học lấy toàn bộ dữ liệu từ một bảng bằng `SELECT`. Bài này phát triển thêm:
lọc chỉ lấy những hàng thỏa mãn điều kiện bằng mệnh đề `WHERE`.

## 1. Lọc theo điều kiện (`WHERE`)

`WHERE` đặt sau `FROM bảng` và chỉ giữ những hàng làm đúng điều kiện.

## 2. Kết hợp nhiều điều kiện (`AND`, `OR`)

`AND` yêu cầu tất cả điều kiện đúng; `OR` yêu cầu ít nhất một điều kiện đúng.

## 3. Tìm chuỗi (`LIKE`) và chọn nhiều giá trị (`IN`)

`LIKE` tìm chuỗi khớp mẫu (`%` đại diện cho chuỗi nào đó). `IN` chọn những hàng có
giá trị cột nằm trong một danh sách.

## 4. Xử lý giá trị thiếu (`IS NULL` vs `= NULL`)

`NULL` là giá trị chưa có. `WHERE cột IS NULL` tìm hàng có giá trị thiếu. Còn
`WHERE cột = NULL` **không trả hàng nào**, vì `NULL` không bằng bất cứ giá trị
nào, kể cả chính nó.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE sach (
    ma INTEGER PRIMARY KEY,
    tieu_de TEXT,
    tac_gia TEXT,
    gia REAL,
    loai TEXT,
    nam_xuat_ban INTEGER
);
INSERT INTO sach VALUES (1, 'Lập trình Python', 'Nguyễn Văn A', 120000, 'Tin học', 2021);
INSERT INTO sach VALUES (2, 'Cơ sở dữ liệu', 'Trần Thị B', 95000, 'Tin học', 2020);
INSERT INTO sach VALUES (3, 'Tôi thấy hoa vàng trên cỏ xanh', 'Nguyễn Nhật Ánh', 85000, 'Văn học', 2010);
INSERT INTO sach VALUES (4, 'Dế Mười Phiêu Ký', 'Tô Hoài', 60000, 'Văn học', NULL);
INSERT INTO sach VALUES (5, 'Hóa học cơ bản', 'Lê Văn C', 110000, 'Khoa học', 2019);
INSERT INTO sach VALUES (6, 'Văn học thế giới', 'Nguyễn Văn A', 70000, 'Văn học', 2015);
INSERT INTO sach VALUES (7, 'Python nâng cao', 'Nguyễn Văn A', 150000, 'Tin học', 2022);
INSERT INTO sach VALUES (8, NULL, 'Lê Văn C', 50000, 'Khoa học', 2018);
SELECT * FROM sach WHERE gia > 100000;
SELECT ma, tieu_de FROM sach WHERE loai = 'Văn học' AND gia < 80000;
SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học';
SELECT ma, tieu_de FROM sach WHERE tieu_de LIKE '%python%';
SELECT ma, tieu_de FROM sach WHERE loai IN ('Tin học', 'Khoa học');
SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL;
```

Chạy:

```
python3 run_sql.py demo.sql
```

Kết quả:

```
-- SELECT * FROM sach WHERE gia > 100000
1 | Lập trình Python | Nguyễn Văn A | 120000.0 | Tin học | 2021
5 | Hóa học cơ bản | Lê Văn C | 110000.0 | Khoa học | 2019
7 | Python nâng cao | Nguyễn Văn A | 150000.0 | Tin học | 2022
-- SELECT ma, tieu_de FROM sach WHERE loai = 'Văn học' AND gia < 80000
4 | Dế Mười Phiêu Ký
6 | Văn học thế giới
-- SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học'
1 | Lập trình Python
5 | Hóa học cơ bản
6 | Văn học thế giới
7 | Python nâng cao
8 | NULL
-- SELECT ma, tieu_de FROM sach WHERE tieu_de LIKE '%python%'
1 | Lập trình Python
7 | Python nâng cao
-- SELECT ma, tieu_de FROM sach WHERE loai IN ('Tin học', 'Khoa học')
1 | Lập trình Python
2 | Cơ sở dữ liệu
5 | Hóa học cơ bản
7 | Python nâng cao
8 | NULL
-- SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL
4 | Dế Mười Phiêu Ký
```

Lý do từng bước:

- `WHERE gia > 100000`: giữ hàng có giá lớn hơn 100000 (3 hàng).
- `WHERE loai = 'Văn học' AND gia < 80000`: sách Văn học rẻ hơn 80000 (2 hàng).
- `WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học'`: sách của tác giả hoặc Khoa học (4 hàng).
- `WHERE tieu_de LIKE '%python%'`: tiêu đề chứa "python" (không phân biệt hoa thường với chữ cái ASCII), 2 hàng.
- `WHERE loai IN ('Tin học', 'Khoa học')`: loại là Tin học hoặc Khoa học (5 hàng).
- `WHERE nam_xuat_ban IS NULL`: sách chưa có năm xuất bản (1 hàng).

## Cùng làm (We Do): `we_do.sql`

Bạn hoàn thành chương trình dưới đây để lọc sách đắt hơn 100000, sách Văn học
rẻ hơn 80000, và sách chưa có năm xuất bản. Điền vào chỗ trống, sau chạy
`python3 run_sql.py we_do.sql`.

Gợi ý: dùng `gia > 100000`, `loai = 'Văn học' AND gia < 80000`, `nam_xuat_ban IS NULL`.

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT * FROM sach WHERE ____ > 100000;
SELECT ma, tieu_de FROM sach WHERE loai = ____ AND gia < ____;
SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban ____ NULL;
```

Đáp án:

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT * FROM sach WHERE gia > 100000;
SELECT ma, tieu_de FROM sach WHERE loai = 'Văn học' AND gia < 80000;
SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL;
```

Kết quả:

```
-- SELECT * FROM sach WHERE gia > 100000
1 | Lập trình Python | Nguyễn Văn A | 120000.0 | Tin học | 2021
5 | Hóa học cơ bản | Lê Văn C | 110000.0 | Khoa học | 2019
7 | Python nâng cao | Nguyễn Văn A | 150000.0 | Tin học | 2022
-- SELECT ma, tieu_de FROM sach WHERE loai = 'Văn học' AND gia < 80000
4 | Dế Mười Phiêu Ký
6 | Văn học thế giới
-- SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL
4 | Dế Mười Phiêu Ký
```

## Tự làm (You Do) (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `you_do_1.sql`: liệt kê toàn bộ sách loại `Tin học`.
2. `you_do_2.sql`: liệt kê `ma`, `tieu_de` của sách của tác giả `Nguyễn Văn A` hoặc
   có giá lớn hơn 120000.
3. `you_do_3.sql`: liệt kê `ma`, `tieu_de` của sách chưa có năm xuất bản.

# Lỗi hay gặp

## 1. So sánh `= NULL` không trả hàng nào

Sai (`broken_equals_null.sql`):

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT * FROM sach WHERE nam_xuat_ban = NULL;
```

Kết quả thực: không in hàng nào (kết quả rỗng).

Vì sao: `NULL` không bằng bất kỳ giá trị nào, kể cả chính nó. `WHERE cột = NULL`
luôn sai.

Sửa: dùng `WHERE cột IS NULL`.

## 2. Đoán sai: `LIKE` phân biệt chữ hoa chữ thường như dấu `=`

Sai (`misconception_like.sql`):

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de FROM sach WHERE tieu_de = 'python';
SELECT ma, tieu_de FROM sach WHERE tieu_de LIKE '%python%';
```

Kết quả thực:

```
-- SELECT ma, tieu_de FROM sach WHERE tieu_de = 'python'
-- SELECT ma, tieu_de FROM sach WHERE tieu_de LIKE '%python%'
1 | Lập trình Python
```

Vì sao: `LIKE` không phân biệt chữ hoa chữ thường với chữ cái ASCII (chỉ áp
dụng cho ASCII), nên `'%python%'` khớp cả `'Lập trình Python'` và `'Python nâng
cao'`; nhưng `=` phân biệt chính xác, nên `tieu_de = 'python'` không khớp hàng
nào. Đây không phải lỗi, nhưng nên biết để tránh bỏ sót kết quả. (Nguồn:
https://www.sqlite.org/lang_expr.html)

# Tóm tắt

- `WHERE` giữ những hàng thỏa mãn điều kiện.
- `AND` yêu cầu tất cả điều kiện đúng; `OR` yêu cầu ít nhất một điều kiện đúng.
- `LIKE` tìm chuỗi khớp mẫu (`%` đại diện chuỗi nào đó); `IN` chọn giá trị trong
  danh sách.
- `IS NULL` tìm giá trị thiếu; `= NULL` không trả hàng nào.

Bài tiếp theo: `005-order-by-limit` — sắp xếp và giới hạn số dòng trả về.
