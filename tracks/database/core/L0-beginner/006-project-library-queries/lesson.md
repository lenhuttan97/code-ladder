---
title: "Tra cứu thư viện sách"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/005-order-by-limit
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # SQLite SELECT: WHERE, ORDER BY, LIMIT, OFFSET
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết truy vấn tra cứu thực tế trên một bảng sách mẫu (WHERE, AND/OR, LIKE, IN, IS NULL).
2. Sắp xếp kết quả và giới hạn số dòng (ORDER BY, LIMIT, OFFSET).
3. Chọn đúng mệnh đề (WHERE, ORDER BY, LIMIT) cho từng câu hỏi.
4. Đọc và xác nhận kết quả trả về của mỗi câu hỏi.

# Giải thích

Bài 005 đã học sắp xếp (`ORDER BY`) và giới hạn số dòng (`LIMIT`, `OFFSET`). Bài này là
dự án nhỏ (mini-project): áp dụng tất cả câu lệnh đã học (003-005) để trả lời 5 câu hỏi
thực tế trên một bảng sách mẫu. Không có cú pháp mới.

## Dự án: Tra cứu thư viện sách

Bảng `sach` gồm 8 cuốn sách với cột: `ma`, `tieu_de`, `tac_gia`, `gia`, `loai`,
`nam_xuat_ban`. Nhiệm vụ: viết 5 truy vấn trả lời 5 câu hỏi sau:

1. Sách loại 'Tin học' có gì?
2. 3 cuốn sách đắt nhất là gì?
3. Cuốn sách nào chưa có năm xuất bản?
4. Sách của tác giả 'Nguyễn Văn A' hoặc loại 'Khoa học' có gì?
5. Sách có giá từ 70000 đến 100000, sắp xếp tăng dần theo giá, là gì?

Mỗi câu hỏi một truy vấn, sử dụng chỉ câu lệnh đã học (003-005).

## Từ câu hỏi đến truy vấn (phân tích câu hỏi 1)

Để viết truy vấn, hãy phân tích từng bước:

- Câu hỏi: "Sách loại 'Tin học' có gì?"
- Lấy cột nào (`SELECT`): `ma, tieu_de, gia`
- Từ bảng nào (`FROM`): `sach`
- Lọc gì (`WHERE`): `loai = 'Tin học'`
- Sắp xếp/giới hạn (`ORDER BY`, `LIMIT`): không cần

Kết quả: `SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Tin học';`

4 câu hỏi còn lại tự viết theo cùng quy trình (xem phần Cùng làm và Tự làm).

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
SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Tin học';
SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3;
SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL;
SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học';
SELECT ma, tieu_de, gia FROM sach WHERE gia >= 70000 AND gia <= 100000 ORDER BY gia;
```

Chạy:

```
python3 run_sql.py demo.sql
```

Kết quả:

```
-- SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Tin học'
1 | Lập trình Python | 120000.0
2 | Cơ sở dữ liệu | 95000.0
7 | Python nâng cao | 150000.0
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3
7 | Python nâng cao | 150000.0
1 | Lập trình Python | 120000.0
5 | Hóa học cơ bản | 110000.0
-- SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL
4 | Dế Mười Phiêu Ký
-- SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học'
1 | Lập trình Python
5 | Hóa học cơ bản
6 | Văn học thế giới
7 | Python nâng cao
8 | NULL
-- SELECT ma, tieu_de, gia FROM sach WHERE gia >= 70000 AND gia <= 100000 ORDER BY gia
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
2 | Cơ sở dữ liệu | 95000.0
```

Lý do từng bước:

- Câu 1 (`WHERE loai = 'Tin học'`): 3 cuốn sách Tin học.
- Câu 2 (`ORDER BY gia DESC LIMIT 3`): 3 cuốn đắt nhất.
- Câu 3 (`WHERE nam_xuat_ban IS NULL`): 1 cuốn chưa có năm xuất bản.
- Câu 4 (`WHERE ... OR ...`): 4 cuốn (3 cuốn của Nguyễn Văn A + 1 cuốn Khoa học + 1 cuốn tiêu đề NULL).
- Câu 5 (`WHERE gia >= 70000 AND gia <= 100000 ORDER BY gia`): 4 cuốn trong khoảng giá, sắp xếp tăng dần.

## Cùng làm (We Do): `we_do.sql`

Bạn hoàn thành 5 truy vấn dưới đây. Mỗi câu hỏi một truy vấn, sử dụng câu lệnh đã học.
Điền vào chỗ trống, sau chạy `python3 run_sql.py we_do.sql`.

Gợi ý: câu 1 dùng `WHERE loai = ...`; câu 2 dùng `ORDER BY ... DESC LIMIT 3`; câu 3
dùng `WHERE ... IS NULL`; câu 4 dùng `WHERE ... OR ...`; câu 5 dùng `WHERE ... AND ... ORDER BY`.

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ____ FROM sach WHERE ____ = 'Tin học';
SELECT ____ FROM sach ORDER BY ____ DESC LIMIT ____;
SELECT ____ FROM sach WHERE ____ IS NULL;
SELECT ____ FROM sach WHERE ____ = 'Nguyễn Văn A' OR ____ = 'Khoa học';
SELECT ____ FROM sach WHERE ____ >= 70000 AND ____ <= 100000 ORDER BY ____;
```

Đáp án:

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Tin học';
SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3;
SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL;
SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học';
SELECT ma, tieu_de, gia FROM sach WHERE gia >= 70000 AND gia <= 100000 ORDER BY gia;
```

Kết quả:

```
-- SELECT ma, tieu_de, gia FROM sach WHERE loai = 'Tin học'
1 | Lập trình Python | 120000.0
2 | Cơ sở dữ liệu | 95000.0
7 | Python nâng cao | 150000.0
-- SELECT ma, tieu_de, gia FROM sach ORDER BY gia DESC LIMIT 3
7 | Python nâng cao | 150000.0
1 | Lập trình Python | 120000.0
5 | Hóa học cơ bản | 110000.0
-- SELECT ma, tieu_de FROM sach WHERE nam_xuat_ban IS NULL
4 | Dế Mười Phiêu Ký
-- SELECT ma, tieu_de FROM sach WHERE tac_gia = 'Nguyễn Văn A' OR loai = 'Khoa học'
1 | Lập trình Python
5 | Hóa học cơ bản
6 | Văn học thế giới
7 | Python nâng cao
8 | NULL
-- SELECT ma, tieu_de, gia FROM sach WHERE gia >= 70000 AND gia <= 100000 ORDER BY gia
6 | Văn học thế giới | 70000.0
3 | Tôi thấy hoa vàng trên cỏ xanh | 85000.0
2 | Cơ sở dữ liệu | 95000.0
```

## Tự làm (You Do) (giải pháp trong `code/`, chạy bằng `run.sh`)

Hai câu hỏi mới, tự viết truy vấn theo quy trình câu hỏi → cột → bảng → lọc → sắp xếp:

1. `you_do_1.sql`: sách của tác giả `Lê Văn C` có giá dưới 100000 là gì? (lấy `ma`, `tieu_de`, `gia`)
2. `you_do_2.sql`: hai cuốn sách xuất bản mới nhất là gì? (lấy `ma`, `tieu_de`, `nam_xuat_ban`; gợi ý: `DESC`)

Kết quả đúng của câu 1:

```
-- SELECT ma, tieu_de, gia FROM sach WHERE tac_gia = 'Lê Văn C' AND gia < 100000
8 | NULL | 50000.0
```

Kết quả đúng của câu 2 (cuốn chưa có năm xuất bản nằm cuối khi sắp xếp giảm dần):

```
-- SELECT ma, tieu_de, nam_xuat_ban FROM sach ORDER BY nam_xuat_ban DESC LIMIT 2
7 | Python nâng cao | 2022
1 | Lập trình Python | 2021
```

# Lỗi hay gặp

## 1. Sử dụng `= NULL` thay cho `IS NULL` (không trả kết quả)

Sai (`broken_equals_null.sql`):

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT * FROM sach WHERE nam_xuat_ban = NULL;
```

Kết quả thực: không in hàng nào (kết quả rỗng).

Vì sao: `NULL` không bằng bất kỳ giá trị nào, nên `WHERE cột = NULL` luôn sai.

Sửa: dùng `WHERE cột IS NULL`.

## 2. Sai thứ tự mệnh đề (`LIMIT` trước `ORDER BY`)

Sai (`broken_clause_order.sql`):

```sql
-- (tạo bảng sách và chèn dữ liệu như ở ví dụ mẫu)
SELECT ma, tieu_de, gia FROM sach LIMIT 3 ORDER BY gia;
```

Kết quả thực:

```
-- ERROR: near "ORDER": syntax error
```

Vì sao: trong SQLite, `ORDER BY` phải đặt trước `LIMIT`. `LIMIT 3 ORDER BY gia` vi phạm
cú pháp.

Sửa: viết `ORDER BY gia LIMIT 3`.

# Tóm tắt

- Áp dụng WHERE, AND/OR, LIKE, IN, IS NULL để lọc dữ liệu.
- Áp dụng ORDER BY, LIMIT, OFFSET để sắp xếp và giới hạn số dòng.
- Không có cú pháp mới; bài này áp dụng tất cả đã học (003-005).
- Mỗi câu hỏi thực tế một truy vấn; xác nhận kết quả bằng run.sh.

Bài tiếp theo: `007-insert` — thêm dữ liệu (một và nhiều bản ghi).
