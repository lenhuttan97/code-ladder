---
title: "Sắp xếp và giới hạn"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/004-where-filtering
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # SQLite SELECT: ORDER BY, LIMIT, OFFSET
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Sắp xếp kết quả bằng `ORDER BY` (tăng dần `ASC`, giảm dần `DESC`).
2. Giới hạn số dòng trả về bằng `LIMIT`.
3. Bỏ qua số dòng đầu bằng `OFFSET`.
4. Kết hợp `ORDER BY` với `LIMIT`/`OFFSET` để lấy Top-N.

# Giải thích

Bài 004 đã học lọc hàng bằng `WHERE`. Bài này phát triển thêm: sắp xếp thứ tự các
hàng trong kết quả và giới hạn số dòng xem.

## 1. Sắp xếp (`ORDER BY`)

`ORDER BY cột` sắp xếp kết quả theo cột đó. Mặc định là tăng dần (`ASC`); dùng
`DESC` để sắp xếp giảm dần.

## 2. Giới hạn số dòng (`LIMIT`)

`LIMIT n` chỉ lấy tối đa `n` dòng đầu tiên của kết quả. Dùng khi chỉ muốn xem một
số lượng giới hạn, ví dụ Top-N.

## 3. Bỏ qua dòng đầu (`OFFSET`)

`OFFSET n` bỏ qua `n` dòng đầu trước khi bắt đầu lấy. Thường dùng cùng `LIMIT` để
phân trang (xem trang tiếp theo).

## 4. Kết hợp `ORDER BY` + `LIMIT`/`OFFSET`

Luôn dùng `ORDER BY` trước khi `LIMIT`/`OFFSET`, để kết quả được sắp xếp trước khi
chọn dòng. Ví dụ `ORDER BY gia DESC LIMIT 5` lấy 5 sách đắt nhất.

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
SELECT ma, tieu_de, gia FROM sach ORDER BY gia ASC;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 3;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 2 OFFSET 2;
```

Chạy:

```
python3 run_sql.py demo.sql
```

Kết quả:

```
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia ASC
8 | NULL | 50000.0
4 | Dế Mười Phiêu Ký | 60000.0
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
2 | Cơ sở dữ liệu | 95000.0
5 | Hóa học cơ bản | 110000.0
1 | Lập trình Python | 120000.0
7 | Python nâng cao | 150000.0
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC
7 | Python nâng cao | 150000.0
1 | Lập trình Python | 120000.0
5 | Hóa học cơ bản | 110000.0
2 | Cơ sở dữ liệu | 95000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
6 | Văn học thế giới | 70000.0
4 | Dế Mười Phiêu Ký | 60000.0
8 | NULL | 50000.0
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 3
8 | NULL | 50000.0
4 | Dế Mười Phiêu Ký | 60000.0
6 | Văn học thế giới | 70000.0
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 2 OFFSET 2
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
```

Lý do từng bước:

- `ORDER BY gia ASC`: sắp xếp tăng dần theo giá (rẻ nhất trước).
- `ORDER BY gia DESC`: sắp xếp giảm dần theo giá (đắt nhất trước).
- `ORDER BY gia LIMIT 3`: lấy 3 sách rẻ nhất.
- `ORDER BY gia LIMIT 2 OFFSET 2`: bỏ qua 2 sách rẻ nhất, lấy 2 sách tiếp theo.

## Cùng làm (We Do): `we_do.sql`

Bạn hoàn thành chương trình dưới đây để sắp sách tăng dần theo giá và lấy 5 sách
rẻ nhất. Điền vào chỗ trống, sau chạy `python3 run_sql.py we_do.sql`.

Gợi ý: dùng `ORDER BY gia` và `LIMIT 5`.

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de, gia FROM sach ORDER BY ____;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT ____;
```

Đáp án:

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de, gia FROM sach ORDER BY gia;
SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 5;
```

Kết quả:

```
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia
8 | NULL | 50000.0
4 | Dế Mười Phiêu Ký | 60000.0
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
2 | Cơ sở dữ liệu | 95000.0
5 | Hóa học cơ bản | 110000.0
1 | Lập trình Python | 120000.0
7 | Python nâng cao | 150000.0
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 5
8 | NULL | 50000.0
4 | Dế Mười Phiêu Ký | 60000.0
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
2 | Cơ sở dữ liệu | 95000.0
```

## Tự làm (You Do) (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `you_do_1.sql`: liệt kê `ma`, `tieu_de`, `tac_gia` sắp xếp theo tên tác giả
   (`tac_gia`) tăng dần.
2. `you_do_2.sql`: liệt kê `ma`, `tieu_de`, `gia` sắp xếp giảm dần theo giá và
   lấy 5 sách đắt nhất (`ORDER BY gia DESC LIMIT 5`).
3. `you_do_3.sql`: liệt kê `ma`, `tieu_de`, `nam_xuat_ban` sắp xếp theo năm xuất
   bản (`nam_xuat_ban`) tăng dần (sách cũ trước).

# Lỗi hay gặp

## 1. `ORDER BY` cột có `NULL`: `NULL` xếp đầu (khi sắp xếp tăng dần)

Sai (`broken_order_null.sql`):

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de, nam_xuat_ban FROM sach ORDER BY nam_xuat_ban;
```

Kết quả thực:

```
-- SELECT ma, tieu_de, nam_xuat_ban FROM sach ORDER BY nam_xuat_ban
4 | Dế Mười Phiêu Ký | NULL
1 | Lập trình Python | 2021
```

Vì sao: trong SQLite, `NULL` được coi là nhỏ nhất khi sắp xếp tăng dần, nên hàng
có `nam_xuat_ban` là `NULL` xếp trước.

Sửa: nếu muốn `NULL` xếp cuối, dùng `ORDER BY nam_xuat_ban IS NULL, nam_xuat_ban`.

## 2. Đoán sai: `LIMIT 2 OFFSET 2` lấy hàng thứ 2 và 3 (không phải lỗi, là hiểu lầm)

Sai (`misconception_offset.sql`):

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 2 OFFSET 2;
```

Kết quả thực:

```
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia LIMIT 2 OFFSET 2
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
```

Vì sao: `OFFSET 2` bỏ qua 2 hàng đầu tiên (mã 8 và mã 4, hai cuốn rẻ nhất), sau đó lấy 2 hàng tiếp theo (mã 6 và mã 3). Người mới hay nghĩ là lấy hàng thứ 2 và thứ 3, nhưng thực tế OFFSET bỏ qua các hàng đầu. Đây không phải lỗi, nhưng cần hiểu rõ để phân trang đúng.

# Tóm tắt

- `ORDER BY cột`: sắp xếp kết quả (mặc định tăng dần).
- `ORDER BY cột DESC`: sắp xếp giảm dần.
- `LIMIT n`: lấy tối đa `n` dòng đầu.
- `OFFSET n`: bỏ qua `n` dòng đầu.
- Luôn dùng `ORDER BY` trước `LIMIT`/`OFFSET` để kết quả có thứ tự ổn định.

Bài tiếp theo: `006-project-library-queries` — trả lời 5 câu hỏi thật bằng truy vấn
trên một bảng sách mẫu.
