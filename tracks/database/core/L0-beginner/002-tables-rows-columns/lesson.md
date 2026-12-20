---
title: "Bảng, hàng, cột"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/001-what-is-database
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_createtable.html  # SQLite CREATE TABLE syntax and data types
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nói rõ bảng, hàng, cột và rằng mỗi cột có một kiểu dữ liệu.
2. Tạo bảng bằng `CREATE TABLE`, chọn kiểu dữ liệu (`INTEGER`, `TEXT`, `REAL`) cho từng cột.
3. Dùng `PRIMARY KEY` để đánh dấu cột khóa chính và `NOT NULL` để bắt buộc cột có giá trị.
4. Chạy được truy vấn và đọc lỗi khi chèn sai ràng buộc.

# Giải thích

Bài 001 đã giới thiệu cơ sở dữ liệu, bảng, hàng, cột và cách mở SQLite bằng Python.
Bài này dạy cách tự thiết kế một bảng: chọn kiểu cho từng cột và thêm ràng buộc.

## 1. Cột và kiểu dữ liệu

Mỗi cột trong bảng có một tên và một kiểu dữ liệu. SQLite hỗ trợ nhiều kiểu, nhưng L0
chỉ cần biết ba kiểu chính:

- `INTEGER`: số nguyên (ví dụ `ma`, `tuoi`, `so_tin_chi`).
- `TEXT`: chuỗi (ví dụ `ten`, `tieu_de`, `dia_chi`).
- `REAL`: số thập phân (ví dụ `diem`, `gia`, `luong`).

`NULL` **không phải kiểu dữ liệu của cột**; `NULL` là giá trị thiếu / chưa có, có thể
xuất hiện trong bất kỳ cột nào.

## 2. CREATE TABLE

Lệnh `CREATE TABLE` tạo bảng. Tên bảng viết sau `CREATE TABLE`; danh sách cột và kiểu
dữ liệu viết trong ngoặc, cách nhau bằng dấu phẩy.

## 3. PRIMARY KEY và NOT NULL

`PRIMARY KEY` đánh dấu cột khóa chính: giá trị của cột này dùng để nhận ra một hàng,
phải duy nhất, không trùng. Với cột `INTEGER PRIMARY KEY`, nếu bạn chèn `NULL`, SQLite
tự đánh số (ví dụ chèn `NULL` vào cột `ma` thì ma trở thành `1`). Để chắc chắn bắt
buộc cột phải có giá trị, dùng thêm `NOT NULL`. `NOT NULL` bắt buộc cột phải có giá
trị, không được bỏ trống (NULL) khi chèn dữ liệu.

Khác với PostgreSQL và MySQL: các hệ quản trị này dùng kiểu gõ tĩnh (static typing)
và thường kiểm tra chặt giá trị chèn vào cột; SQLite dùng kiểu gõ động (dynamic typing),
cho phép cột chứa nhiều kiểu giá trị. (Nguồn: https://sqlite.org/datatype3.html)

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE sinh_vien (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    diem REAL
);
INSERT INTO sinh_vien VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO sinh_vien VALUES (2, 'Trần Thị B', 9.0);
SELECT * FROM sinh_vien;
```

Chạy:

```
python3 run_sql.py demo.sql
```

Kết quả:

```
-- SELECT * FROM sinh_vien
1 | Nguyễn Văn A | 8.5
2 | Trần Thị B | 9.0
```

Lý do từng bước:

- `ma INTEGER PRIMARY KEY`: cột `ma` là khóa chính, số nguyên, duy nhất.
- `ten TEXT`: cột tên là chuỗi.
- `diem REAL`: cột điểm là số thập phân.
- `INSERT INTO` chèn hàng, `SELECT * FROM sinh_vien` đọc toàn bộ.

## Cùng làm (We Do): `we_do.sql`

Bạn hoàn thành chương trình dưới đây để tạo bảng `sinh_vien` với 3 cột, chèn 2 học
sinh, và chọn toàn bộ dữ liệu. Điền vào các kiểu dữ liệu trong chỗ trống, sau chạy
`python3 run_sql.py we_do.sql`.

Gợi ý: `ma` là số nguyên và là khóa chính, `ten` là chuỗi, `diem` là số thập phân.

```sql
CREATE TABLE sinh_vien (
    ma INTEGER ____,
    ten ____,
    diem ____
);
INSERT INTO sinh_vien VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO sinh_vien VALUES (2, 'Trần Thị B', 9.0);
SELECT * FROM sinh_vien;
```

Đáp án:

```sql
CREATE TABLE sinh_vien (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    diem REAL
);
INSERT INTO sinh_vien VALUES (1, 'Nguyễn Văn A', 8.5);
INSERT INTO sinh_vien VALUES (2, 'Trần Thị B', 9.0);
SELECT * FROM sinh_vien;
```

Kết quả:

```
-- SELECT * FROM sinh_vien
1 | Nguyễn Văn A | 8.5
2 | Trần Thị B | 9.0
```

## Tự làm (You Do) (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `you_do_1.sql`: tạo bảng `mon_hoc` (`ma`, `ten`, `so_tin_chi`) với kiểu dữ liệu phù
   hợp, chèn 2 môn học, chọn toàn bộ dữ liệu.
2. `you_do_2.sql`: tạo bảng `san_pham` (`ma`, `ten`, `gia`), chèn 2 sản phẩm, chọn
   `ma`, `ten`, `gia`.
3. `you_do_3.sql`: tạo bảng `nhan_vien` (`ma`, `ho_ten`, `luong`, `phong`) với 4 cột,
   chèn 2 nhân viên, chọn toàn bộ dữ liệu.

# Lỗi hay gặp

## 1. Tên cột trùng nhau

Sai (`broken_duplicate_col.sql`):

```sql
CREATE TABLE sinh_vien (
    ma INTEGER,
    ten TEXT,
    ma INTEGER
);
```

Lỗi thực:

```
-- ERROR: duplicate column name: ma
```

Vì sao: trong một bảng, tên cột phải duy nhất; cột `ma` xuất hai lần.

Sửa: đổi tên cột lần thứ hai (ví dụ `ma2`) hoặc xóa cột bị trùng.

## 2. Chèn NULL vào cột NOT NULL

Sai (`broken_notnull.sql`):

```sql
CREATE TABLE sinh_vien (
    ma INTEGER PRIMARY KEY,
    ten TEXT NOT NULL,
    diem REAL
);
INSERT INTO sinh_vien VALUES (1, NULL, 8.5);
```

Lỗi thực:

```
-- ERROR: NOT NULL constraint failed: sinh_vien.ten
```

Vì sao: cột `ten` có `NOT NULL`, nên không được chèn `NULL` vào.

Sửa: cung cấp giá trị chuỗi cho `ten`, ví dụ `'Nguyễn Văn A'`.

## 3. Chèn trùng khóa chính

Sai (`broken_dup_pk.sql`):

```sql
CREATE TABLE sinh_vien (
    ma INTEGER PRIMARY KEY,
    ten TEXT
);
INSERT INTO sinh_vien VALUES (1, 'Nguyễn Văn A');
INSERT INTO sinh_vien VALUES (1, 'Trần Thị B');
```

Lỗi thực:

```
-- ERROR: UNIQUE constraint failed: sinh_vien.ma
```

Vì sao: cột `ma` là `PRIMARY KEY`, giá trị `1` đã tồn tại, không được chèn lại.

Sửa: dùng giá trị `ma` khác cho mỗi hàng (ví dụ `2` cho `Trần Thị B`).

## 4. Đoán sai: SQLite bắt buộc kiểu dữ liệu khớp (không phải lỗi, là hiểu lầm)

Người mới học hay nghĩ SQLite bắt buộc kiểu dữ liệu của giá trị phải khớp kiểu cột
(ví dụ chỉ cho lưu số vào cột `INTEGER`).

Kết quả mong đợi: lưu chuỗi vào cột `INTEGER` bị lỗi.

Kết quả thực: SQLite kiểu gõ động, cho lưu chuỗi vào cột `INTEGER` mà không lỗi. Hiểu
lầm này không sinh lỗi máy tính, nhưng nên tự giữ đúng kiểu để CSDL rõ ràng, dễ đọc.

# Tóm tắt

- Mỗi cột có tên và kiểu dữ liệu: `INTEGER`, `TEXT`, `REAL`.
- `CREATE TABLE` tạo bảng với danh sách cột và kiểu.
- `PRIMARY KEY` đánh dấu cột khóa chính (duy nhất, dùng để nhận ra một hàng).
- `NOT NULL` bắt buộc cột có giá trị khi chèn.
- `NULL` là giá trị thiếu, không phải kiểu dữ liệu của cột.
- Tên cột trong một bảng phải duy nhất.

Bài tiếp theo: `003-select-basics` — lấy dữ liệu từ một bảng.
