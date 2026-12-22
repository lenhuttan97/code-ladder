---
title: "psql và kiểu dữ liệu của PostgreSQL"
track: database/postgresql
level: L1
prereqs:
  - tracks/database/core/L1-junior/015-compare-engines
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/app-psql.html
  - https://www.postgresql.org/docs/current/datatype.html
  - https://www.postgresql.org/docs/current/ddl-identity-columns.html
  - https://hub.docker.com/_/postgres
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy PostgreSQL bằng Docker và kết nối bằng `psql`.
2. Dùng các lệnh `\l`, `\dt`, `\d` để xem cơ sở dữ liệu.
3. Chọn kiểu cho khóa, chữ, tiền và thời điểm.
4. Giải thích vì sao nên dùng `timestamptz` thay cho `timestamp`.

# Giải thích

Bài `database/core#015` đã chạy thử PostgreSQL. Track này đi vào những gì PostgreSQL có riêng. Trước hết là công cụ và kiểu dữ liệu, vì kiểu chọn sai rất khó đổi khi bảng đã lớn.

## 1. Chạy và giữ dữ liệu

```bash
docker run -d --name pg -e POSTGRES_PASSWORD=learn -v pgdata:/var/lib/postgresql postgres:18
docker exec -it pg psql -U postgres
```

`-v pgdata:...` cất dữ liệu vào một volume, xóa container vẫn còn. Từ bản 18, image đặt volume ở `/var/lib/postgresql`; các bản trước dùng `/var/lib/postgresql/data`.

## 2. Lệnh của `psql`

Lệnh bắt đầu bằng `\` là của `psql`, không phải SQL, và không cần dấu `;`:

| Lệnh | Việc |
|---|---|
| `\l` | liệt kê cơ sở dữ liệu |
| `\c shop` | chuyển sang cơ sở dữ liệu `shop` |
| `\dt` | liệt kê bảng |
| `\d products` | cấu trúc một bảng |
| `\x` | bật/tắt hiển thị dọc, hợp với dòng nhiều cột |
| `\q` | thoát |

Câu SQL phải kết thúc bằng `;`. Dấu nhắc đổi từ `=#` sang `-#` nghĩa là `psql` đang chờ phần còn lại.

## 3. Chọn kiểu

| Dữ liệu | Kiểu | Tránh |
|---|---|---|
| khóa tự tăng | `bigint GENERATED ALWAYS AS IDENTITY` | `serial` (cách cũ) |
| khóa sinh ở nhiều nơi | `uuid` | chuỗi `text` |
| chữ | `text` | `varchar(255)` theo thói quen |
| tiền, số cần chính xác | `numeric(12, 2)` hoặc số nguyên | `real`, `double precision` |
| thời điểm | `timestamptz` | `timestamp` |
| ngày | `date` | chuỗi |
| đúng/sai | `boolean` | số 0/1 |

`text` và `varchar` nhanh như nhau trong PostgreSQL. Cần giới hạn độ dài thì dùng `CHECK (length(name) <= 100)`, đổi sau này dễ hơn.

## 4. `timestamptz`

Tên nghĩa là "timestamp with time zone", nhưng nó **không lưu** múi giờ. Nó đổi thời điểm sang UTC để lưu, và đổi sang múi giờ của phiên khi hiển thị. `timestamp` chỉ lưu con số trên đồng hồ, không biết ở đâu.

# Ví dụ

Mỗi file `.sql` trong `code/` chạy trong một cơ sở dữ liệu riêng. `bash code/run.sh` cần Docker.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE products (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL CHECK (length(name) <= 100),
    price numeric(12, 2) NOT NULL,
    active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now()
);
\d products
INSERT INTO products (name, price) VALUES ('Trà', 0.10), ('Bánh', 0.20);
SELECT id, name, price, active FROM products;
SELECT sum(price) AS exact, sum(price::double precision) AS approximate FROM products;
```

```text
                                   Table "public.products"
   Column   |           Type           | Collation | Nullable |           Default
------------+--------------------------+-----------+----------+------------------------------
 id         | bigint                   |           | not null | generated always as identity
 name       | text                     |           | not null |
 price      | numeric(12,2)            |           | not null |
 active     | boolean                  |           | not null | true
 created_at | timestamp with time zone |           | not null | now()
Indexes:
    "products_pkey" PRIMARY KEY, btree (id)
Check constraints:
    "products_name_check" CHECK (length(name) <= 100)

 id | name | price | active
----+------+-------+--------
  1 | Trà  |  0.10 | t
  2 | Bánh |  0.20 | t
(2 rows)

 exact |     approximate
-------+---------------------
  0.30 | 0.30000000000000004
(1 row)
```

- `\d` cho xem kiểu, ràng buộc và index. Khóa chính tự có index `products_pkey`.
- `numeric` cộng ra đúng `0.30`; `double precision` thì lệch. `::` là cách viết ngắn để ép kiểu.
- `boolean` hiện thành `t` và `f`.

## Ví dụ mẫu, tiếp: hai kiểu thời điểm, `time.sql`

```sql
CREATE TABLE meetings (plain timestamp, zoned timestamptz);
SET TIME ZONE 'Asia/Ho_Chi_Minh';
INSERT INTO meetings VALUES ('2026-03-02 09:00', '2026-03-02 09:00');
SELECT * FROM meetings;
SET TIME ZONE 'Asia/Tokyo';
SELECT * FROM meetings;
```

```text
        plain        |         zoned
---------------------+------------------------
 2026-03-02 09:00:00 | 2026-03-02 09:00:00+07
(1 row)

        plain        |         zoned
---------------------+------------------------
 2026-03-02 09:00:00 | 2026-03-02 11:00:00+09
(1 row)
```

Cùng một dòng, người ở Tokyo thấy `zoned` là 11:00, đúng thời điểm. Cột `plain` vẫn là 09:00, và không ai biết đó là 9 giờ ở đâu.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: bảng `orders` có khóa `uuid` tự sinh, tổng tiền là số nguyên đồng, ngày giao (chỉ ngày), và thời điểm tạo. In số ngày từ 1/3/2026 tới ngày giao.

```sql
CREATE TABLE orders (
    id ____ PRIMARY KEY DEFAULT uuidv7(),
    total_vnd ____ NOT NULL CHECK (total_vnd > 0),
    deliver_on ____ NOT NULL,
    created_at ____ NOT NULL DEFAULT now()
);
```

Gợi ý: tiền Việt không có phần lẻ, nhưng có thể vượt 2,1 tỷ.

Đáp án (`we_do.sql`):

```sql
CREATE TABLE orders (
    id uuid PRIMARY KEY DEFAULT uuidv7(),
    total_vnd bigint NOT NULL CHECK (total_vnd > 0),
    deliver_on date NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
INSERT INTO orders (total_vnd, deliver_on) VALUES (3500000000, '2026-03-05');
SELECT total_vnd, deliver_on - date '2026-03-01' AS days, length(id::text) AS id_length FROM orders;
```

```text
 total_vnd  | days | id_length
------------+------+-----------
 3500000000 |    4 |        36
(1 row)
```

`uuidv7()` có từ PostgreSQL 18, tạo mã tăng dần theo thời gian nên hợp với index hơn `gen_random_uuid()`. Trừ hai `date` cho số ngày.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in kết quả `7 / 2`, `7 / 2.0` và `round(7 / 2.0)`. Đoán trước. Vì sao cột đầu mất phần lẻ?
2. **`you_do_2.sql`** — in ngày đầu tiên của tháng chứa `2026-03-17`, dùng `date_trunc`, dạng `date`. Kết quả: `2026-03-01`.
3. Dùng `\d` xem một bảng có sẵn trong dự án của bạn. Cột nào đang dùng kiểu nên tránh?

# Lỗi hay gặp

## 1. Tự ghi giá trị cho cột identity

Sai (`broken_identity.sql`):

```sql
CREATE TABLE t (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY);
INSERT INTO t (id) VALUES (5);
```

```text
ERROR:  cannot insert a non-DEFAULT value into column "id"
DETAIL:  Column "id" is an identity column defined as GENERATED ALWAYS.
HINT:  Use OVERRIDING SYSTEM VALUE to override.
```

Vì sao: `ALWAYS` cấm tự ghi, để không trùng với số tự sinh về sau. Cách sửa: bỏ `id` khỏi `INSERT`.

## 2. Viết hoa tên bảng

Sai (`broken_case.sql`):

```sql
CREATE TABLE "Products" (id int);
SELECT * FROM Products;
```

```text
ERROR:  relation "products" does not exist
LINE 1: SELECT * FROM Products;
                      ^
```

Vì sao: tên không có nháy kép được đổi sang chữ thường; tên trong nháy kép giữ nguyên. Hai tên thành khác nhau. Cách sửa: luôn dùng chữ thường và gạch dưới, không dùng nháy kép.

## 3. Quên dấu `;`

Gõ xong Enter mà không có gì xảy ra, dấu nhắc thành `-#`. Cách sửa: gõ `;` rồi Enter. Muốn bỏ câu đang gõ dở thì `\r`.

# Tóm tắt

- `psql`: `\dt`, `\d bảng`, `\x`, `\q`; SQL kết thúc bằng `;`.
- Khóa: `identity` hoặc `uuid`; chữ: `text`; tiền: `numeric` hoặc `bigint`; thời điểm: `timestamptz`.
- `timestamptz` lưu một thời điểm, hiển thị theo múi giờ của phiên.
- Tên bảng chữ thường, không nháy kép.

Bài tiếp theo: `002-jsonb` — cột chứa dữ liệu có hình dạng thay đổi.
