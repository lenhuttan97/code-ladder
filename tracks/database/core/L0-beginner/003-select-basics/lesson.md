---
title: "Truy vấn SELECT"
track: database/core
level: L0
prereqs:
  - tracks/database/core/L0-beginner/002-tables-rows-columns
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # SELECT, DISTINCT, AS
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc toàn bộ bảng bằng `SELECT *` và đọc riêng vài cột.
2. Lấy danh sách giá trị không lặp bằng `SELECT DISTINCT`.
3. Tính một cột mới ngay trong `SELECT` và đặt tên bằng `AS`.
4. Phát hiện lỗi thiếu dấu phẩy giữa hai cột, lỗi mà SQLite không báo.

# Giải thích

Bài 002 đã tạo bảng và thêm dữ liệu. Phần lớn thời gian làm việc với CSDL là đọc
dữ liệu ra, và lệnh để đọc là `SELECT`. Một câu `SELECT` gọi là một **truy vấn**
(query).

## 1. Chọn cột

- `SELECT * FROM san_pham;` lấy mọi cột, mọi hàng.
- `SELECT ten, gia FROM san_pham;` chỉ lấy hai cột, theo đúng thứ tự bạn viết.

`*` tiện khi muốn xem nhanh. Trong chương trình thật, hãy ghi rõ tên cột: đỡ phải
chuyển dữ liệu thừa, và người đọc biết bạn cần gì.

## 2. Bỏ giá trị lặp: `DISTINCT`

`SELECT DISTINCT loai FROM san_pham;` trả về mỗi loại một lần, dù có bao nhiêu sản
phẩm cùng loại. Hợp với câu hỏi "có những loại nào?".

## 3. Tính toán và đặt tên: `AS`

Trong `SELECT` có thể viết phép tính `+ - * /` trên cột. SQLite tính cho từng hàng.
`AS` đặt tên cho cột vừa tính.

`SELECT` chỉ đọc. Dữ liệu trong bảng không đổi, dù bạn tính gì trong đó.

# Ví dụ

## Ví dụ mẫu (I Do): `demo.sql`

Dữ liệu đầu file:

```sql
CREATE TABLE san_pham (
    ma INTEGER PRIMARY KEY,
    ten TEXT,
    gia INTEGER,
    loai TEXT
);
INSERT INTO san_pham VALUES (1, 'Máy tính', 15000000, 'Điện tử');
INSERT INTO san_pham VALUES (2, 'Chuột', 250000, 'Điện tử');
INSERT INTO san_pham VALUES (3, 'Ghế', 900000, 'Nội thất');
```

Câu hỏi 1: trong bảng có gì?

```sql
SELECT * FROM san_pham;
```

```text
1 | Máy tính | 15000000 | Điện tử
2 | Chuột | 250000 | Điện tử
3 | Ghế | 900000 | Nội thất
```

Câu hỏi 2: cần làm bảng giá cho khách, chỉ có tên và giá.

```sql
SELECT ten, gia FROM san_pham;
```

```text
Máy tính | 15000000
Chuột | 250000
Ghế | 900000
```

Câu hỏi 3: cửa hàng có những loại hàng nào? Thử lấy cột `loai` trước:

```sql
SELECT loai FROM san_pham;
```

```text
Điện tử
Điện tử
Nội thất
```

`Điện tử` bị lặp vì mỗi hàng cho một dòng. Thêm `DISTINCT`:

```sql
SELECT DISTINCT loai FROM san_pham;
```

```text
Điện tử
Nội thất
```

Câu hỏi 4: nếu giảm 50.000 đồng mỗi món thì giá là bao nhiêu?

```sql
SELECT ten, gia - 50000 AS gia_giam FROM san_pham;
```

```text
Máy tính | 14950000
Chuột | 200000
Ghế | 850000
```

Đọc lại bảng để kiểm tra giá gốc:

```sql
SELECT ten, gia FROM san_pham;
```

```text
Máy tính | 15000000
Chuột | 250000
Ghế | 900000
```

Giá gốc còn nguyên. `gia_giam` chỉ có trong kết quả của câu truy vấn. `run_sql.py`
không in tên cột; công cụ khác sẽ hiện `gia_giam` ở đầu cột.

## Cùng làm (We Do): `we_do.sql`

Dữ liệu của một quán trà sữa:

```sql
CREATE TABLE don_hang (
    ma INTEGER PRIMARY KEY,
    khach_hang TEXT,
    so_luong INTEGER,
    don_gia INTEGER
);
INSERT INTO don_hang VALUES (1, 'Lan', 2, 35000);
INSERT INTO don_hang VALUES (2, 'Minh', 1, 25000);
INSERT INTO don_hang VALUES (3, 'Lan', 3, 30000);
```

Trả lời hai câu: có những khách nào, và mỗi đơn hết bao nhiêu tiền. Kết quả cần đạt:

```text
-- SELECT DISTINCT khach_hang FROM don_hang
Lan
Minh
-- SELECT ma, so_luong * don_gia AS thanh_tien FROM don_hang
1 | 70000
2 | 25000
3 | 90000
```

Chép phần dữ liệu, thêm khung dưới đây, điền các chỗ `____`, rồi chạy. Gợi ý: Lan có
hai đơn mà chỉ được hiện một lần; tiền một đơn tính từ hai cột nào?

```sql
SELECT ____ khach_hang FROM don_hang;
SELECT ma, ____ * ____ ____ thanh_tien FROM don_hang;
```

Đáp án (cuối file `we_do.sql`):

```sql
SELECT DISTINCT khach_hang FROM don_hang;
SELECT ma, so_luong * don_gia AS thanh_tien FROM don_hang;
```

## Tự làm (You Do)

Đáp án nằm trong `code/` và được `run.sh` kiểm tra.

1. `you_do_1.sql`: từ bảng `san_pham`, lấy `ma` và `ten`.
2. `you_do_2.sql`: từ bảng `don_hang`, lấy khách hàng và số lượng.
3. `you_do_3.sql`: từ bảng `san_pham`, lấy tên và giá tính bằng nghìn đồng, đặt tên
   cột là `gia_nghin_dong`. Máy tính phải ra `15000`.

# Lỗi hay gặp

Ba file dưới đây dùng cùng dữ liệu `san_pham` ở trên.

## 1. Gõ tên cột không có

Sai (`broken_no_column.sql`):

```sql
SELECT gia_ban FROM san_pham;
```

Lỗi thật:

```text
-- ERROR: no such column: gia_ban
```

Vì sao: bảng có `gia`, không có `gia_ban`. Cách sửa: xem lại tên cột trong
`CREATE TABLE`.

## 2. Gõ sai từ khóa

Sai (`broken_syntax.sql`):

```sql
SELCET * FROM san_pham;
```

Lỗi thật:

```text
-- ERROR: near "SELCET": syntax error
```

Vì sao: SQLite không hiểu `SELCET`. Chữ sau `near` là chỗ nó bắt đầu không hiểu, nên
hãy nhìn vào đó và chữ ngay trước đó. Cách sửa: `SELECT`.

## 3. Quên dấu phẩy giữa hai cột

Sai (`broken_missing_comma.sql`), định lấy tên và giá:

```sql
SELECT ten gia FROM san_pham;
```

Kết quả thật, không có lỗi nào:

```text
-- SELECT ten gia FROM san_pham
Máy tính
Chuột
Ghế
```

Vì sao: SQL cho phép bỏ chữ `AS`, nên `ten gia` được hiểu là "lấy `ten` và đặt tên nó
là `gia`". Cách sửa: `SELECT ten, gia`. Thấy kết quả thiếu cột thì kiểm tra dấu phẩy
trước.

# Tóm tắt

- `SELECT *` lấy mọi cột; `SELECT cot1, cot2` lấy đúng các cột đã ghi.
- `DISTINCT` bỏ giá trị lặp.
- Tính được ngay trong `SELECT`, đặt tên kết quả bằng `AS`.
- `SELECT` chỉ đọc, không sửa bảng.
- Thiếu dấu phẩy giữa hai cột không báo lỗi mà mất một cột.

Bài tiếp theo: `004-where-filtering` — chỉ lấy những hàng thỏa điều kiện.
