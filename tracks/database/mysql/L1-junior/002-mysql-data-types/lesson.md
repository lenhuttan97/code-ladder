---
title: "Kiểu dữ liệu của MySQL"
track: database/mysql
level: L1
prereqs:
  - tracks/database/mysql/L1-junior/001-mysql-client-and-utf8mb4
status: verified
scene3d: null
sources:
  - https://dev.mysql.com/doc/refman/8.4/en/data-types.html
  - https://dev.mysql.com/doc/refman/8.4/en/datetime.html  # DATETIME, TIMESTAMP, giới hạn 2038
  - https://dev.mysql.com/doc/refman/8.4/en/example-auto-increment.html
  - https://dev.mysql.com/doc/refman/8.4/en/sql-mode.html  # chế độ nghiêm ngặt
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn kiểu số nguyên đủ lớn và biết khi nào dùng `DECIMAL`.
2. Phân biệt `DATETIME` với `TIMESTAMP` và chọn đúng.
3. Dùng `AUTO_INCREMENT` và lấy lại mã vừa sinh.
4. Đọc lỗi khi giá trị không vừa kiểu.

# Giải thích

Khái niệm chọn kiểu giống các hệ khác. Bài này tập trung vào tên gọi và bẫy riêng của MySQL.

## 1. Số

| Kiểu | Khoảng (có dấu) | Dùng cho |
|---|---|---|
| `TINYINT` | −128 … 127 | số rất nhỏ; `BOOLEAN` chính là `TINYINT(1)` |
| `INT` | ±2,1 tỷ | số đếm thông thường |
| `BIGINT` | ±9,2 × 10¹⁸ | khóa chính, tiền đồng |
| `DECIMAL(12, 2)` | 12 chữ số, 2 sau dấu phẩy | tiền có phần lẻ, chính xác |
| `DOUBLE` | gần đúng | đo đạc, khoa học |

Thêm `UNSIGNED` thì bỏ số âm và tăng gấp đôi phần dương.

## 2. Chữ

`VARCHAR(n)` cho chữ ngắn có giới hạn, `TEXT` cho bài viết dài. `TEXT` không đặt được giá trị `DEFAULT` kiểu thường và muốn tạo index phải ghi độ dài.

## 3. `DATETIME` và `TIMESTAMP`

| | `DATETIME` | `TIMESTAMP` |
|---|---|---|
| Lưu | con số trên đồng hồ | thời điểm, quy về UTC |
| Đổi múi giờ phiên | không đổi | **đổi theo** |
| Khoảng năm | 1000 – 9999 | 1970 – **2038** |

Không có kiểu nào hoàn hảo. Cách làm phổ biến: dùng `DATETIME` và **quy ước luôn ghi UTC** từ ứng dụng. Ngày sinh, lịch hẹn theo giờ địa phương thì `DATE`, `DATETIME`.

## 4. `AUTO_INCREMENT`

Tự tăng cho mỗi dòng mới. `LAST_INSERT_ID()` cho mã vừa sinh **trong kết nối của bạn**, không bị người khác chen vào. MySQL không có `RETURNING`.

Dãy số có thể có lỗ hổng: thêm lỗi hay rollback vẫn tốn số. Đừng dùng nó làm số hóa đơn liên tục.

# Ví dụ

Mỗi file `.sql` chạy trong một cơ sở dữ liệu riêng.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE products (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(12, 2) NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE
);
INSERT INTO products (name, price) VALUES ('Trà', 0.10), ('Bánh', 0.20);
SELECT LAST_INSERT_ID() AS last_id;
INSERT INTO products (name, price) VALUES ('Kẹo', 1.999);
SELECT * FROM products;
SELECT SUM(price) AS exact, 0.1E0 + 0.2E0 AS approximate FROM products WHERE id <= 2;
```

```text
+---------+
| last_id |
+---------+
|       1 |
+---------+
+----+-------+-------+--------+
| id | name  | price | active |
+----+-------+-------+--------+
|  1 | Trà   |  0.10 |      1 |
|  2 | Bánh  |  0.20 |      1 |
|  3 | Kẹo   |  2.00 |      1 |
+----+-------+-------+--------+
+-------+---------------------+
| exact | approximate         |
+-------+---------------------+
|  0.30 | 0.30000000000000004 |
+-------+---------------------+
```

- `LAST_INSERT_ID()` sau khi thêm **hai** dòng trả về mã của dòng **đầu tiên** trong câu đó.
- `1.999` được làm tròn thành `2.00` mà không báo lỗi. Muốn chặt chẽ thì kiểm tra ở ứng dụng.
- `BOOLEAN` hiện thành 1.

## Ví dụ mẫu, tiếp: đổi múi giờ, `time.sql`

```sql
CREATE TABLE meetings (plain DATETIME, stamped TIMESTAMP);
SET time_zone = '+07:00';
INSERT INTO meetings VALUES ('2026-03-02 09:00:00', '2026-03-02 09:00:00');
SET time_zone = '+09:00';
SELECT * FROM meetings;
```

```text
+---------------------+---------------------+
| plain               | stamped             |
+---------------------+---------------------+
| 2026-03-02 09:00:00 | 2026-03-02 11:00:00 |
+---------------------+---------------------+
```

Phiên ở Tokyo thấy `TIMESTAMP` là 11:00, còn `DATETIME` giữ nguyên 09:00.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: bảng `orders` có tổng tiền đồng (có thể vài tỷ), giảm giá phần trăm từ 0 tới 100, ngày giao, và thời điểm tạo theo UTC tự điền.

```sql
CREATE TABLE orders (
    id BIGINT ____ PRIMARY KEY,
    total_vnd ____ NOT NULL,
    discount_percent TINYINT ____ NOT NULL DEFAULT 0 CHECK (discount_percent ____),
    deliver_on ____ NOT NULL,
    created_at DATETIME NOT NULL DEFAULT (____)
);
```

Gợi ý: hàm trả về giờ UTC hiện tại là `UTC_TIMESTAMP()`.

Đáp án (`we_do.sql`):

```sql
CREATE TABLE orders (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    total_vnd BIGINT NOT NULL,
    discount_percent TINYINT UNSIGNED NOT NULL DEFAULT 0 CHECK (discount_percent <= 100),
    deliver_on DATE NOT NULL,
    created_at DATETIME NOT NULL DEFAULT (UTC_TIMESTAMP())
);
INSERT INTO orders (total_vnd, discount_percent, deliver_on) VALUES (3500000000, 15, '2026-03-05');
SELECT total_vnd, discount_percent, DATEDIFF(deliver_on, '2026-03-01') AS days, created_at IS NOT NULL AS has_time FROM orders;
```

```text
+------------+------------------+------+----------+
| total_vnd  | discount_percent | days | has_time |
+------------+------------------+------+----------+
| 3500000000 |               15 |    4 |        1 |
+------------+------------------+------+----------+
```

`UNSIGNED` chặn số âm, `CHECK` chặn trên 100. Giá trị mặc định là một biểu thức thì phải đặt trong ngoặc.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in `7 / 2`, `7 DIV 2`, `7 % 2`. Khác PostgreSQL ở cột nào? Kết quả: `3.5000 3 1`.
2. **`you_do_2.sql`** — thêm ba dòng vào bảng có `AUTO_INCREMENT`, xóa dòng cuối, thêm dòng mới. In các `id`. Kết quả: `1`, `2`, `4`.
3. Cột `phone` nên là `BIGINT` hay `VARCHAR(20)`? Nêu hai lý do.

# Lỗi hay gặp

## 1. Vượt giới hạn của `INT`

Sai (`broken_int.sql`):

```sql
CREATE TABLE wallets (balance INT NOT NULL);
INSERT INTO wallets VALUES (3000000000);
```

```text
ERROR 1264 (22003) at line 2: Out of range value for column 'balance' at row 1
```

Vì sao: ba tỷ lớn hơn 2.147.483.647. Cách sửa: `BIGINT`. Máy chủ cũ tắt chế độ nghiêm ngặt thì còn tệ hơn: nó lặng lẽ ghi 2147483647.

## 2. `TIMESTAMP` sau năm 2038

Sai (`broken_2038.sql`):

```sql
CREATE TABLE contracts (ends_at TIMESTAMP);
INSERT INTO contracts VALUES ('2040-01-01 00:00:00');
```

```text
ERROR 1292 (22007) at line 2: Incorrect datetime value: '2040-01-01 00:00:00' for column 'ends_at' at row 1
```

Vì sao: `TIMESTAMP` đếm giây bằng số 32 bit. Cách sửa: `DATETIME`.

## 3. Lưu tiền bằng `DOUBLE`

Đoạn này so sánh ra sai (`wrong_double.sql`):

```sql
CREATE TABLE payments (amount DOUBLE);
INSERT INTO payments VALUES (0.1), (0.2);
SELECT SUM(amount) = 0.3 AS equal_to_expected FROM payments;
```

```text
+-------------------+
| equal_to_expected |
+-------------------+
|                 0 |
+-------------------+
```

Vì sao: `DOUBLE` lưu gần đúng. Cách sửa: `DECIMAL`, hoặc `BIGINT` theo đơn vị nhỏ nhất.

# Tóm tắt

- `BIGINT` cho khóa và tiền đồng, `DECIMAL` cho tiền có phần lẻ.
- `DATETIME` (ghi UTC) là lựa chọn an toàn; `TIMESTAMP` đổi theo phiên và dừng ở 2038.
- `AUTO_INCREMENT` có thể có lỗ hổng; `LAST_INSERT_ID()` lấy mã vừa sinh.
- `/` cho số thập phân, `DIV` cho số nguyên.

Bài tiếp theo: `003-upsert` — thêm hoặc cập nhật trong một câu.
