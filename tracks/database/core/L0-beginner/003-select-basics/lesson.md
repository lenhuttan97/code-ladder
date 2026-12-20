---
title: "Truy vấn SELECT"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/002-tables-rows-columns
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # SQLite SELECT statement syntax
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết `SELECT * FROM bảng` đọc toàn bộ dữ liệu trong bảng.
2. Viết `SELECT cột1, cột2 FROM bảng` chọn lấy một số cột cần thiết.
3. Dùng `SELECT DISTINCT` lấy giá trị duy nhất, bỏ giá trị trùng lặp.
4. Viết biểu thức tính toán trong `SELECT` và đặt tên cột kết quả bằng `AS`.

# Giải thích

Bài 002 đã học tạo bảng (`CREATE TABLE`), chèn dữ liệu (`INSERT`), khóa chính
(`PRIMARY KEY`) và ràng buộc (`NOT NULL`). Bài này phát triển thêm: đọc dữ liệu ra
khỏi bảng — là thao tác thông thường nhất khi làm việc với CSDL.

## 1. Chọn toàn bộ dữ liệu (`SELECT *`)

`SELECT * FROM bảng` lấy tất cả cột và tất cả hàng của bảng. Dấu `*` ngầm hiểu là
"tất cả cột".

## 2. Chọn những cột cần thiết

`SELECT cột1, cột2 FROM bảng` chỉ lấy các cột cần thiết, bỏ cột còn lại. Dùng khi
bảng có nhiều cột nhưng chỉ cần một số cột.

## 3. Lấy giá trị duy nhất (`SELECT DISTINCT`)

`SELECT DISTINCT cột FROM bảng` lấy giá trị của cột, bỏ các giá trị trùng lặp. Dùng
để đếm hoặc liệt kê các giá trị phân biệt (ví dụ danh sách khách hàng đã đặt hàng).

## 4. Tính toán và đặt tên cột (`AS`)

Có thể tính toán trực tiếp trong `SELECT`, ví dụ `gia + 10000`, và dùng `AS` để đặt
tên mới cho cột kết quả.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia REAL,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000.5, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000.0, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Bàn phím', 450000.0, 'Thiết bị');
SELECT * FROM san_pham;
SELECT ten, gia FROM san_pham;
SELECT loai FROM san_pham;
SELECT DISTINCT loai FROM san_pham;
SELECT gia + 10000 AS gia_moi FROM san_pham;
```

Chạy:

```
python3 run_sql.py demo.sql
```

Kết quả:

```
-- SELECT * FROM san_pham
1 | Máy tính | 15000000.5 | Điện tử
2 | Chuột | 250000.0 | Điện tử
3 | Bàn phím | 450000.0 | Thiết bị
-- SELECT ten, gia FROM san_pham
Máy tính | 15000000.5
Chuột | 250000.0
Bàn phím | 450000.0
-- SELECT loai FROM san_pham
Điện tử
Điện tử
Thiết bị
-- SELECT DISTINCT loai FROM san_pham
Điện tử
Thiết bị
-- SELECT gia + 10000 AS gia_moi FROM san_pham
15010000.5
260000.0
460000.0
```

Lý do từng bước:

- `SELECT * FROM san_pham`: lấy toàn bộ 4 cột, 3 hàng.
- `SELECT ten, gia`: chỉ lấy 2 cột `ten` và `gia`.
- `SELECT loai`: lấy cột loại, có giá trị trùng lặp (`Điện tử` xuất 2 lần).
- `SELECT DISTINCT loai`: lấy loại, bỏ giá trị trùng → chỉ 2 hàng (`Điện tử`, `Thiết bị`).
- `SELECT gia + 10000 AS gia_moi`: tăng giá 10000, đặt tên cột kết quả là `gia_moi`.

## Cùng làm (We Do): `we_do.sql`

Bạn hoàn thành chương trình dưới đây để tạo bảng `san_pham`, chèn 3 sản phẩm, chọn
cột cần thiết, lấy giá trị duy nhất, và tính toán. Điền vào các chỗ trống, sau chạy
`python3 run_sql.py we_do.sql`.

Gợi ý: `ten` là chuỗi, `gia` là số thập phân; `AS` đặt tên mới cho cột kết quả.

```sql
CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia REAL,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000.5, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000.0, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Bàn phím', 450000.0, 'Thiết bị');
SELECT * FROM san_pham;
SELECT ten, gia FROM san_pham;
SELECT loai FROM san_pham;
SELECT DISTINCT loai FROM san_pham;
SELECT gia + 10000 AS gia_moi FROM san_pham;
```

Đáp án:

```sql
CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia REAL,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000.5, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000.0, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Bàn phím', 450000.0, 'Thiết bị');
SELECT * FROM san_pham;
SELECT ten, gia FROM san_pham;
SELECT loai FROM san_pham;
SELECT DISTINCT loai FROM san_pham;
SELECT gia + 10000 AS gia_moi FROM san_pham;
```

Kết quả:

```
-- SELECT * FROM san_pham
1 | Máy tính | 15000000.5 | Điện tử
2 | Chuột | 250000.0 | Điện tử
3 | Bàn phím | 450000.0 | Thiết bị
-- SELECT ten, gia FROM san_pham
Máy tính | 15000000.5
Chuột | 250000.0
Bàn phím | 450000.0
-- SELECT loai FROM san_pham
Điện tử
Điện tử
Thiết bị
-- SELECT DISTINCT loai FROM san_pham
Điện tử
Thiết bị
-- SELECT gia + 10000 AS gia_moi FROM san_pham
15010000.5
260000.0
460000.0
```

## Tự làm (You Do) (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `you_do_1.sql`: tạo bảng `sinh_vien` (`ma`, `ten`, `diem`), chèn 2 học sinh, chọn
   `*` và chọn `ten, diem`.
2. `you_do_2.sql`: tạo bảng `don_hang` (`ma`, `khach_hang`, `tong_tien`), chèn 3 đơn
   hàng, chọn toàn bộ và chọn `DISTINCT khach_hang`.
3. `you_do_3.sql`: tạo bảng `san_pham` (`ma`, `ten`, `gia`), chèn 2 sản phẩm, chọn
   `ma`, `ten`, và `gia * 2 AS gia_nhan`.

# Lỗi hay gặp

## 1. Chọn cột không tồn tại

Sai (`broken_no_column.sql`):

```sql
CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia REAL
);
SELECT ten_khong_ton_tai FROM san_pham;
```

Lỗi thực:

```
sqlite3.OperationalError: no such column: ten_khong_ton_tai
```

Vì sao: cột `ten_khong_ton_tai` không có trong bảng `san_pham`.

Sửa: viết đúng tên cột đã khai báo trong `CREATE TABLE`.

## 2. Sai cú pháp lệnh

Sai (`broken_syntax.sql`):

```sql
CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY
);
SELCET * FROM san_pham;
```

Lỗi thực:

```
sqlite3.OperationalError: near "SELCET": syntax error
```

Vì sao: `SELCET` không phải từ khóa hợp lệ của SQLite (sai `SELECT`).

Sửa: viết đúng `SELECT`.

## 3. Đoán sai: `SELECT` luôn trả toàn bộ cột (không phải lỗi, là hiểu lầm)

Người mới học hay nghĩ `SELECT` luôn trả toàn bộ cột và toàn bộ hàng.

Kết quả mong đợi: `SELECT` trả tất cả cột.

Kết quả thực: `SELECT cột1, cột2` chỉ trả 2 cột được nhắc đến; `SELECT *` mới trả
tất cả cột. Cũng vậy, `SELECT DISTINCT` bỏ hàng trùng lặp, nên không luôn trả toàn
bộ hàng. Hiểu lầm này không sinh lỗi máy tính, nhưng làm chậm CSDL vì truy vấn lấy
nhiều dữ liệu hơn cần thiết.

# Tóm tắt

- `SELECT * FROM bảng`: đọc toàn bộ cột, toàn bộ hàng.
- `SELECT cột1, cột2 FROM bảng`: chỉ lấy các cột cần thiết.
- `SELECT DISTINCT cột`: lấy giá trị duy nhất, bỏ trùng lặp.
- `SELECT biểu_thức AS tên_mới`: tính toán và đặt tên cột kết quả.
- Cột truy vấn phải tồn tại trong bảng; tên lệnh phải đúng (`SELECT`, không phải
  `SELCET`).

Bài tiếp theo: `004-where-filtering` — lọc dữ liệu theo điều kiện WHERE.
