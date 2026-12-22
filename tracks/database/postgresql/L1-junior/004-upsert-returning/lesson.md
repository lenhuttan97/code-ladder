---
title: "UPSERT và RETURNING"
track: database/postgresql
level: L1
prereqs:
  - tracks/database/postgresql/L1-junior/001-psql-and-data-types
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/sql-insert.html  # ON CONFLICT, EXCLUDED
  - https://www.postgresql.org/docs/current/dml-returning.html  # RETURNING, old và new từ bản 18
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết "chưa có thì thêm, có rồi thì cập nhật" trong một câu.
2. Dùng `EXCLUDED` để lấy giá trị định ghi.
3. Lấy lại dòng vừa thêm, sửa hoặc xóa bằng `RETURNING`.
4. Giải thích vì sao `SELECT` rồi `INSERT` không an toàn khi nhiều người cùng ghi.

# Giải thích

Đếm lượt xem mỗi trang: lần đầu phải `INSERT`, các lần sau phải `UPDATE`. Cách tự nhiên là hỏi trước: có dòng chưa? Hai người mở trang cùng lúc, cả hai cùng thấy "chưa có", cả hai cùng `INSERT`, một người bị lỗi trùng khóa.

## 1. `ON CONFLICT`

```sql
INSERT INTO page_views (page, views) VALUES ('/home', 1)
ON CONFLICT (page) DO UPDATE SET views = page_views.views + 1;
```

Cơ sở dữ liệu làm cả việc kiểm tra lẫn ghi trong một bước, không ai chen vào giữa được. Cách làm này thường gọi là **upsert**.

- `ON CONFLICT (page)`: cột (hoặc nhóm cột) này phải có `UNIQUE` hoặc là khóa chính.
- `DO UPDATE SET ...`: việc làm khi trùng.
- `DO NOTHING`: trùng thì bỏ qua, không báo lỗi.

## 2. `EXCLUDED`

Trong `DO UPDATE`, `page_views.views` là giá trị **đang có**, còn `EXCLUDED.views` là giá trị câu `INSERT` **định ghi**.

- Cộng dồn: `views = page_views.views + EXCLUDED.views`
- Ghi đè: `price = EXCLUDED.price`

## 3. `RETURNING`

Thêm vào cuối `INSERT`, `UPDATE`, `DELETE` để nhận lại các dòng vừa đụng tới, khỏi phải `SELECT` lần nữa. Từ PostgreSQL 18, viết được `old.cột` và `new.cột` để thấy cả trước và sau.

`DO NOTHING` khi trùng thì `RETURNING` **không trả về dòng nào**.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TABLE stock (
    sku text PRIMARY KEY,
    name text NOT NULL,
    quantity int NOT NULL CHECK (quantity >= 0),
    updated_at date NOT NULL DEFAULT '2026-01-01'
);
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 10), ('VO', 'Vở', 5);
```

## Ví dụ mẫu (I Do): `demo.sql`

Lô hàng mới về: 20 bút (đã có) và 7 thước (chưa có).

```sql
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút bi', 20), ('THUOC', 'Thước', 7)
ON CONFLICT (sku) DO UPDATE
SET quantity = stock.quantity + EXCLUDED.quantity,
    updated_at = '2026-03-02'
RETURNING sku, old.quantity AS before, new.quantity AS after;

SELECT sku, name, quantity, updated_at FROM stock ORDER BY sku;
```

```text
  sku  | before | after
-------+--------+-------
 BUT   |     10 |    30
 THUOC |   NULL |     7
(2 rows)

  sku  | name  | quantity | updated_at
-------+-------+----------+------------
 BUT   | Bút   |       30 | 2026-03-02
 THUOC | Thước |        7 | 2026-01-01
 VO    | Vở    |        5 | 2026-01-01
(3 rows)
```

- Một câu xử lý cả dòng cũ lẫn dòng mới, trong cùng một lần gửi.
- `before` của thước là `NULL`: trước đó chưa có dòng này. Nhờ vậy phân biệt được thêm mới với cập nhật.
- Tên vẫn là `Bút`, vì `SET` không nhắc tới `name`. Chỉ những cột bạn liệt kê mới đổi.
- Phải viết `stock.quantity`: `quantity` không thì mơ hồ giữa dòng đang có và `EXCLUDED`.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: đồng bộ tên từ hệ thống khác. Tên khác thì mới cập nhật; giống thì không đụng tới dòng. Rồi xóa hàng hết và in những gì đã xóa.

```sql
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút bi', 0), ('VO', 'Vở', 0)
ON CONFLICT (____) DO UPDATE SET name = ____.name
WHERE stock.name <> ____
RETURNING sku, name;

UPDATE stock SET quantity = 0 WHERE sku = 'VO';
DELETE FROM stock WHERE quantity = 0 ____ sku;
```

Gợi ý: `WHERE` ở cuối `DO UPDATE` chọn dòng nào thật sự được sửa.

Đáp án (`we_do.sql`):

```sql
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút bi', 0), ('VO', 'Vở', 0)
ON CONFLICT (sku) DO UPDATE SET name = EXCLUDED.name
WHERE stock.name <> EXCLUDED.name
RETURNING sku, name;

UPDATE stock SET quantity = 0 WHERE sku = 'VO';
DELETE FROM stock WHERE quantity = 0 RETURNING sku;
```

```text
 sku |  name
-----+--------
 BUT | Bút bi
(1 row)

 sku
-----
 VO
(1 row)
```

Chỉ `BUT` được trả về; `VO` trùng tên nên không bị ghi lại. Với hàng triệu dòng đồng bộ mỗi đêm, điều kiện này bớt rất nhiều lần ghi thừa.

## Tự làm (You Do)

1. **`you_do_1.sql`** — bảng `page_views (page, views)`; ghi `/home` ba lần bằng upsert, in số lượt. Kết quả: `/home | 3`.
2. **`you_do_2.sql`** — bảng `emails (address UNIQUE)`; thêm `a@x.vn` hai lần bằng `DO NOTHING`, rồi đếm. Kết quả: `1`.
3. **`you_do_3.sql`** — bảng `likes (user_id, post_id)` khóa chính gồm hai cột. Thích hai lần không lỗi; dùng `RETURNING` để biết lần nào thật sự thêm. Kết quả: lần đầu một dòng, lần sau không dòng nào.

# Lỗi hay gặp

## 1. `ON CONFLICT` trên cột không có ràng buộc duy nhất

Sai (`broken_no_unique.sql`):

```sql
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 1)
ON CONFLICT (name) DO UPDATE SET quantity = 1;
```

```text
ERROR:  there is no unique or exclusion constraint matching the ON CONFLICT specification
```

Vì sao: không có `UNIQUE` thì không có "trùng" để phát hiện. Cách sửa: dùng cột khóa, hoặc thêm `UNIQUE (name)` nếu đó đúng là quy tắc.

## 2. Hai dòng trùng nhau trong cùng câu lệnh

Sai (`broken_twice.sql`):

```sql
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 1), ('BUT', 'Bút', 2)
ON CONFLICT (sku) DO UPDATE SET quantity = EXCLUDED.quantity;
```

```text
ERROR:  ON CONFLICT DO UPDATE command cannot affect row a second time
HINT:  Ensure that no rows proposed for insertion within the same command have duplicate constrained values.
```

Vì sao: không biết giữ giá trị nào. Cách sửa: gộp dữ liệu trước (`GROUP BY sku`), rồi mới upsert.

## 3. Mong `DO NOTHING` trả về dòng có sẵn

Đoạn này không trả về gì (`wrong_do_nothing.sql`):

```sql
INSERT INTO stock (sku, name, quantity) VALUES ('BUT', 'Bút', 1)
ON CONFLICT (sku) DO NOTHING
RETURNING sku;
```

```text
 sku
-----
(0 rows)
```

Vì sao: không dòng nào bị đụng tới thì không có gì để trả. Cách sửa: không có kết quả thì `SELECT` theo khóa.

# Tóm tắt

- `INSERT ... ON CONFLICT (khóa) DO UPDATE` thay cho "hỏi rồi ghi", an toàn khi ghi đồng thời.
- `EXCLUDED` là giá trị định ghi; tên bảng là giá trị đang có.
- `RETURNING` lấy lại dòng vừa đụng; bản 18 có `old` và `new`.
- Cột trong `ON CONFLICT` phải có ràng buộc duy nhất.

Bài tiếp theo: `005-project-notes-api-db` — ghép cả ba bài vào một lược đồ ghi chú.
