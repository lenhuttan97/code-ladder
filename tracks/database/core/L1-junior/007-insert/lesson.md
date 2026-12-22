---
title: "INSERT: thêm dữ liệu vào bảng"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L0-beginner/006-project-library-queries
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_insert.html  # INSERT, nhiều dòng VALUES, INSERT ... SELECT
  - https://sqlite.org/lang_returning.html  # RETURNING
  - https://sqlite.org/autoinc.html  # INTEGER PRIMARY KEY tự sinh id
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thêm một dòng bằng `INSERT`, có ghi rõ tên cột.
2. Thêm nhiều dòng trong một câu lệnh.
3. Để cơ sở dữ liệu tự sinh `id` và lấy lại `id` đó.
4. Chép dữ liệu từ bảng này sang bảng khác bằng `INSERT ... SELECT`.

# Giải thích

Ở L0, dữ liệu mẫu đã nằm sẵn trong bảng và ta chỉ đọc. Ứng dụng thật phải ghi: khách
đăng ký, đơn hàng mới, bình luận mới. Lệnh ghi thêm dòng là `INSERT`.

## 1. Thêm một dòng

```sql
INSERT INTO products (name, price) VALUES ('Bút', 5000);
```

Danh sách trong ngoặc thứ nhất là cột, trong ngoặc thứ hai là giá trị, khớp nhau theo
thứ tự. Bỏ danh sách cột vẫn chạy (`INSERT INTO products VALUES (...)`), nhưng khi đó
phải đưa đủ mọi cột đúng thứ tự tạo bảng. Mai này bảng thêm một cột là câu lệnh hỏng.
Trong ứng dụng, luôn ghi tên cột.

## 2. Cột không nhắc tới thì sao

Cột vắng mặt nhận giá trị `DEFAULT` nếu bảng có khai báo, không có thì là `NULL`. Riêng
cột `INTEGER PRIMARY KEY` của SQLite tự nhận một số mới, thường là số lớn nhất hiện có
cộng 1. Vì vậy thường không tự ghi `id`.

## 3. Nhiều dòng một lần

Viết nhiều nhóm giá trị, cách nhau bởi dấu phẩy. Cả câu lệnh thành công hoặc thất bại
cùng nhau: một dòng sai thì không dòng nào được thêm. Cách này cũng nhanh hơn hẳn nhiều
câu lệnh riêng.

## 4. Lấy lại `id`, và chép từ bảng khác

- `RETURNING id` ở cuối `INSERT` trả về giá trị vừa sinh. SQLite và PostgreSQL có; MySQL
  dùng cách khác.
- `INSERT INTO a (...) SELECT ... FROM b` thêm kết quả của một truy vấn, không cần
  `VALUES`.

# Ví dụ

Các file nằm trong `code/`. Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
);
```

`run_sql.py` in tên cột sau dấu `--`, rồi tới các
dòng kết quả.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
INSERT INTO products (name, price, stock) VALUES ('Bút', 5000, 100);
INSERT INTO products (name, price) VALUES ('Vở', 12000);
INSERT INTO products (name, price, stock) VALUES
    ('Thước', 8000, 20),
    ('Tẩy', 3000, 50);
SELECT id, name, price, stock FROM products ORDER BY id;

INSERT INTO products (name, price) VALUES ('Cặp', 250000) RETURNING id;
```

Chạy `python3 run_sql.py setup.sql demo.sql`:

```text
-- id | name | price | stock
1 | Bút | 5000 | 100
2 | Vở | 12000 | 0
3 | Thước | 8000 | 20
4 | Tẩy | 3000 | 50
-- id
5
```

Lý do của từng quyết định:

- Không câu nào ghi `id`: hai người cùng thêm hàng sẽ không tranh nhau một số.
- Dòng "Vở" không nhắc `stock` nên nhận `DEFAULT 0`.
- "Thước" và "Tẩy" thêm trong một câu vì chúng đến cùng lúc.
- `RETURNING id` cần khi bước sau phải dùng `id` này, ví dụ thêm ảnh cho sản phẩm vừa
  tạo. Đọc `MAX(id)` để đoán là sai khi có người khác thêm cùng lúc.

## Cùng làm (We Do): lưu lại hàng ngừng bán

Yêu cầu: thêm ba sản phẩm, rồi chép những sản phẩm hết hàng sang bảng `archived_products`
chỉ gồm tên và giá.

```sql
CREATE TABLE archived_products (name TEXT NOT NULL, price INTEGER NOT NULL);
INSERT INTO products (____) VALUES
    ('Bút', 5000, 100)____
    ('Mực', 15000, 0),
    ('Phấn', 2000, 0);

INSERT INTO archived_products (name, price)
____ name, price FROM products WHERE ____;
SELECT name, price FROM archived_products ORDER BY name;
```

Gợi ý: câu `INSERT` thứ hai lấy dữ liệu từ truy vấn nên không có `VALUES`.

Đáp án (`we_do.sql`):

```sql
CREATE TABLE archived_products (name TEXT NOT NULL, price INTEGER NOT NULL);
INSERT INTO products (name, price, stock) VALUES
    ('Bút', 5000, 100),
    ('Mực', 15000, 0),
    ('Phấn', 2000, 0);

INSERT INTO archived_products (name, price)
SELECT name, price FROM products WHERE stock = 0;
SELECT name, price FROM archived_products ORDER BY name;
```

```text
-- name | price
Mực | 15000
Phấn | 2000
```

Dữ liệu trong `products` vẫn còn nguyên: đây là chép, không phải chuyển.

## Tự làm (You Do)

1. **`you_do_1.sql`** — thêm `'Kéo'` giá 18000 với `stock` mặc định, rồi in tên và
   `stock`. Kết quả: `Kéo | 0`.
2. **`you_do_2.sql`** — trong một câu, thêm `'Hồ'` 7000 tồn 5 và `'Giấy'` 60000 tồn 9; in
   tổng số dòng bằng `COUNT(*)`. Kết quả: `2`.
3. **`you_do_3.sql`** — tạo bảng `price_list (label, price)`, chép mọi sản phẩm từ 10000
   trở lên. Tự thêm vài sản phẩm trước. Đáp án dùng `Vở` 12000 và `Bút` 5000, kết quả:
   `Vở | 12000`.

# Lỗi hay gặp

## 1. Số giá trị không khớp số cột

Sai (`broken_count.sql`):

```sql
INSERT INTO products (name, price, stock) VALUES ('Bút', 5000);
```

```text
ERROR: 2 values for 3 columns
```

Vì sao: ba cột nhưng chỉ có hai giá trị. Cách sửa: bỏ `stock` khỏi danh sách cột, hoặc
thêm giá trị thứ ba.

## 2. Bỏ trống cột bắt buộc

Sai (`broken_not_null.sql`):

```sql
INSERT INTO products (name) VALUES ('Bút');
```

```text
ERROR: NOT NULL constraint failed: products.price
```

Vì sao: `price` không có `DEFAULT` nên nhận `NULL`, mà cột này cấm `NULL`. Thông báo ghi
rõ bảng và cột. Cách sửa: thêm `price`.

## 3. Một dòng sai làm mất cả nhóm

Chạy (`broken_all_or_nothing.sql`):

```sql
INSERT INTO products (name, price) VALUES ('Bút', 5000), ('Vở', NULL);
SELECT COUNT(*) AS total FROM products;
```

```text
ERROR: NOT NULL constraint failed: products.price
-- total
0
```

Vì sao: một câu lệnh là một khối, hỏng một dòng thì hủy hết. Đây là điều tốt: không có
dữ liệu nửa chừng. Cách sửa: sửa dòng sai rồi chạy lại cả câu, không sợ bị trùng.

# Tóm tắt

- `INSERT INTO bảng (cột...) VALUES (giá trị...)`; luôn ghi tên cột.
- Cột vắng mặt nhận `DEFAULT` hoặc `NULL`; `INTEGER PRIMARY KEY` tự sinh số.
- Nhiều dòng trong một câu: nhanh hơn, và cùng thành công hoặc cùng thất bại.
- `RETURNING id` lấy khóa vừa sinh; `INSERT ... SELECT` chép từ truy vấn.

Bài tiếp theo: `008-update-delete` — sửa và xóa dữ liệu mà không đụng nhầm cả bảng.
