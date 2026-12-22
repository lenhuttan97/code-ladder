---
title: "ON DUPLICATE KEY UPDATE và REPLACE"
track: database/mysql
level: L1
prereqs:
  - tracks/database/mysql/L1-junior/002-mysql-data-types
status: verified
scene3d: null
sources:
  - https://dev.mysql.com/doc/refman/8.4/en/insert-on-duplicate.html  # bí danh new, số dòng bị ảnh hưởng
  - https://dev.mysql.com/doc/refman/8.4/en/replace.html  # xóa rồi thêm
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết upsert bằng `INSERT ... ON DUPLICATE KEY UPDATE`.
2. Dùng bí danh cho giá trị định ghi.
3. Giải thích vì sao `REPLACE` nguy hiểm.
4. Chọn giữa cập nhật, bỏ qua và báo lỗi khi trùng khóa.

# Giải thích

Đếm lượt xem trang, đồng bộ tồn kho: chưa có thì thêm, có rồi thì cập nhật. Hỏi trước rồi mới ghi thì hai người cùng hỏi sẽ cùng thấy "chưa có". Phải làm trong **một** câu lệnh.

## 1. Cú pháp

```sql
INSERT INTO page_views (page, views) VALUES ('/home', 1) AS new
ON DUPLICATE KEY UPDATE views = page_views.views + new.views;
```

- Trùng được phát hiện qua **bất kỳ** khóa chính hay `UNIQUE` nào của bảng. Không chọn được khóa nào, khác với PostgreSQL.
- `AS new` đặt bí danh cho dòng **định ghi**. Code cũ dùng `VALUES(views)`; cách đó đã bị đánh dấu lỗi thời.

## 2. Trùng thì làm gì

| Cách | Khi trùng |
|---|---|
| `INSERT` | báo lỗi `Duplicate entry` |
| `INSERT IGNORE` | bỏ qua; nhưng cũng nuốt luôn **vài lỗi khác** thành cảnh báo |
| `ON DUPLICATE KEY UPDATE` | sửa dòng đang có |
| `REPLACE` | **xóa** dòng cũ rồi thêm dòng mới |

## 3. `REPLACE` không phải là cập nhật

Vì xóa rồi thêm, nên:

- cột không nhắc tới về giá trị mặc định, dữ liệu cũ mất;
- `id` tự tăng đổi sang số mới;
- khóa ngoại có `ON DELETE CASCADE` thì dòng con bị xóa theo.

Hầu như không có lý do để dùng nó thay cho `ON DUPLICATE KEY UPDATE`.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TABLE stock (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sku VARCHAR(20) NOT NULL UNIQUE,
    quantity INT NOT NULL DEFAULT 0,
    note VARCHAR(50)
);
INSERT INTO stock (sku, quantity, note) VALUES ('BUT', 10, 'kệ A1'), ('VO', 5, 'kệ B2');
```

## Ví dụ mẫu (I Do): `demo.sql`

```sql
INSERT INTO stock (sku, quantity) VALUES ('BUT', 20), ('THUOC', 7) AS new
ON DUPLICATE KEY UPDATE quantity = stock.quantity + new.quantity;
SELECT * FROM stock ORDER BY id;
```

```text
+----+-------+----------+---------+
| id | sku   | quantity | note    |
+----+-------+----------+---------+
|  1 | BUT   |       30 | kệ A1   |
|  2 | VO    |        5 | kệ B2   |
|  3 | THUOC |        7 | NULL    |
+----+-------+----------+---------+
```

- `BUT` được cộng thành 30, `id` và ghi chú kệ hàng giữ nguyên.
- `THUOC` là dòng mới. Các `id` sinh sau đó có thể nhảy cách, vì câu `INSERT` lấy trước số cho cả dòng bị trùng.

## Ví dụ mẫu, tiếp: `REPLACE` làm mất gì, `replace.sql`

```sql
REPLACE INTO stock (sku, quantity) VALUES ('BUT', 30);
SELECT * FROM stock ORDER BY id;
```

```text
+----+-----+----------+---------+
| id | sku | quantity | note    |
+----+-----+----------+---------+
|  2 | VO  |        5 | kệ B2   |
|  3 | BUT |       30 | NULL    |
+----+-----+----------+---------+
```

`note` thành `NULL` và `id` đổi. Bảng khác đang trỏ tới `id = 1` sẽ hỏng.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: điểm danh hằng ngày. Mỗi người mỗi ngày một dòng; quét thẻ lần nữa thì giữ giờ vào sớm nhất và cập nhật giờ ra muộn nhất.

```sql
CREATE TABLE attendance (
    user_id INT, day DATE, first_in TIME, last_out TIME,
    PRIMARY KEY (____)
);
INSERT INTO attendance VALUES (1, '2026-03-02', '08:05', '08:05') AS new
ON DUPLICATE KEY UPDATE
    first_in = ____(attendance.first_in, new.first_in),
    last_out = ____(attendance.last_out, new.last_out);
```

Gợi ý: `LEAST` và `GREATEST` chọn trong hai giá trị của một dòng; `MIN` và `MAX` gộp nhiều dòng.

Đáp án (`we_do.sql`):

```sql
CREATE TABLE attendance (
    user_id INT, day DATE, first_in TIME, last_out TIME,
    PRIMARY KEY (user_id, day)
);
INSERT INTO attendance VALUES (1, '2026-03-02', '08:05', '08:05');
INSERT INTO attendance VALUES (1, '2026-03-02', '17:30', '17:30') AS new
ON DUPLICATE KEY UPDATE
    first_in = LEAST(attendance.first_in, new.first_in),
    last_out = GREATEST(attendance.last_out, new.last_out);
SELECT * FROM attendance;
```

```text
+---------+------------+----------+----------+
| user_id | day        | first_in | last_out |
+---------+------------+----------+----------+
|       1 | 2026-03-02 | 08:05:00 | 17:30:00 |
+---------+------------+----------+----------+
```

Chạy lại câu thứ hai bao nhiêu lần kết quả vẫn vậy. Đó là idempotent (`queue/core#009`), khác với cộng dồn ở ví dụ mẫu.

## Tự làm (You Do)

1. **`you_do_1.sql`** — ghi `/home` ba lần vào `page_views` bằng upsert. Kết quả: `/home | 3`.
2. **`you_do_2.sql`** — thêm `VO` bằng `INSERT IGNORE` với số lượng 99, rồi in số lượng. Kết quả: `5`.
3. **`you_do_3.sql`** — chứng minh `REPLACE` xóa dòng con: bảng `movements` có khóa ngoại tới `stock(id)` với `ON DELETE CASCADE`, một dòng cho `BUT`. Sau `REPLACE`, đếm `movements`. Kết quả: `0`.

# Lỗi hay gặp

## 1. Trùng khóa mà không xử lý

Sai (`broken_duplicate.sql`):

```sql
INSERT INTO stock (sku, quantity) VALUES ('BUT', 1);
```

```text
ERROR 1062 (23000) at line 1: Duplicate entry 'BUT' for key 'stock.sku'
```

Vì sao: `sku` là `UNIQUE`. Thông báo ghi rõ giá trị và tên khóa. Cách sửa: chọn một trong các cách ở mục 2 theo ý nghĩa nghiệp vụ.

## 2. Bảng có hai khóa duy nhất

`users` có `UNIQUE(email)` và `UNIQUE(phone)`. Upsert với email mới nhưng số điện thoại của người khác sẽ **sửa nhầm** người đó. Cách sửa: với bảng nhiều khóa duy nhất, tìm dòng theo khóa mình muốn trong một transaction.

## 3. Dùng `INSERT IGNORE` để "cho hết lỗi"

Đoạn này ghi dữ liệu sai mà không báo (`wrong_ignore.sql`):

```sql
INSERT IGNORE INTO stock (sku, quantity) VALUES ('KEO', 'mười');
SELECT sku, quantity FROM stock WHERE sku = 'KEO';
```

```text
+-----+----------+
| sku | quantity |
+-----+----------+
| KEO |        0 |
+-----+----------+
```

Vì sao: `IGNORE` hạ lỗi kiểu dữ liệu thành cảnh báo và ghi 0. Cách sửa: chỉ dùng khi chắc chắn lỗi duy nhất có thể xảy ra là trùng khóa.

# Tóm tắt

- `INSERT ... AS new ON DUPLICATE KEY UPDATE` là upsert của MySQL.
- Trùng tính trên mọi khóa duy nhất của bảng.
- `REPLACE` xóa rồi thêm: mất cột không nhắc tới, đổi `id`, kéo theo dòng con.
- `INSERT IGNORE` nuốt nhiều hơn lỗi trùng.

Bài tiếp theo: `004-storage-engines` — bên dưới bảng là gì.
