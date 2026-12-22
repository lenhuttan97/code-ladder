---
title: "SQLite, PostgreSQL và MySQL: chạy thử và chọn"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/014-project-todo-schema
status: verified
scene3d: null
sources:
  - https://sqlite.org/whentouse.html  # khi nào SQLite hợp, khi nào không
  - https://sqlite.org/stricttables.html  # bảng STRICT, từ 3.37.0
  - https://docs.docker.com/get-started/  # image, container
  - https://hub.docker.com/_/postgres  # POSTGRES_PASSWORD
  - https://hub.docker.com/_/mysql  # MYSQL_ROOT_PASSWORD
  - https://www.postgresql.org/docs/current/sql-syntax-lexical.html  # nháy đơn, nháy kép
  - https://dev.mysql.com/doc/refman/9.7/en/sql-mode.html  # ANSI_QUOTES, PIPES_AS_CONCAT
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích khác biệt giữa SQLite (một file) và hệ client/server.
2. Chạy PostgreSQL và MySQL trong container rồi gõ SQL vào đó.
3. Chỉ ra bốn chỗ cùng một câu SQL cho kết quả khác nhau.
4. Chọn một hệ cho một tình huống và nêu lý do.

# Giải thích

Từ đầu track ta dùng SQLite, và nhiều bài đã ghi "PostgreSQL thì báo lỗi". Bài này chạy thật để
thấy sự khác nhau. Phần lớn những gì bạn đã học (`SELECT`, `JOIN`, `GROUP BY`, ràng buộc) giữ
nguyên.

## 1. Hai kiểu kiến trúc

- **SQLite** là một thư viện nằm trong chương trình của bạn. Toàn bộ dữ liệu là một file. Không
  cài máy chủ, không mật khẩu.
- **PostgreSQL, MySQL** là máy chủ chạy riêng. Chương trình kết nối qua mạng, có tài khoản và
  quyền. Nhiều chương trình, nhiều máy cùng dùng một cơ sở dữ liệu.

SQLite chỉ cho **một** nơi ghi tại một thời điểm, đọc thì nhiều. PostgreSQL và MySQL (InnoDB)
cho nhiều nơi ghi cùng lúc vào các dòng khác nhau.

## 2. Docker: chạy máy chủ mà không cài vào máy

**Image** là gói phần mềm đóng sẵn, **container** là một bản đang chạy của nó. Xóa container thì
máy sạch như cũ. Cài Docker một lần theo https://docs.docker.com/get-started/; các track sau
(`postgresql`, `mysql`, `redis`, `queue`) đều dùng lại.

## 3. Bốn khác biệt hay gặp

| Việc | SQLite | PostgreSQL | MySQL |
|---|---|---|---|
| Ghi chữ vào cột số | cho qua | báo lỗi | báo lỗi (chế độ mặc định) |
| `'A' LIKE 'a'` | đúng | sai | đúng (bảng so chữ mặc định) |
| `"abc"` trong nháy kép | tên cột, không có thì thành chuỗi | tên cột | chuỗi |
| `'a' \|\| 'b'` | `ab` | `ab` | phép "hoặc", không nối chuỗi |

Vì vậy: chuỗi luôn dùng nháy **đơn**, và thử truy vấn trên đúng hệ sẽ chạy thật. Muốn SQLite
kiểm tra kiểu, thêm `STRICT` ở cuối `CREATE TABLE`.

## 4. Chọn hệ nào

| Tình huống | Gợi ý |
|---|---|
| App điện thoại, công cụ dòng lệnh, học SQL, website nhỏ một máy chủ | SQLite |
| Dịch vụ web nhiều người ghi cùng lúc, nhiều máy chủ ứng dụng | PostgreSQL hoặc MySQL |
| Cần kiểu dữ liệu phong phú, truy vấn phức tạp, chưa biết sẽ cần gì | PostgreSQL |
| Hệ thống có sẵn hoặc đội đã quen MySQL | MySQL |

Kinh nghiệm của đội và hệ thống đang có thường quan trọng hơn khác biệt tính năng.

# Ví dụ

## Ví dụ mẫu (I Do): cùng một bảng trên hai hệ

Trên SQLite, file `demo.sql`:

```sql
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL);
INSERT INTO products (name, price) VALUES ('Bút', 5000), ('Tẩy', 'ba nghìn');
SELECT name, price, typeof(price) AS type FROM products;
SELECT name FROM products WHERE name LIKE 'b%';
```

```text
-- name | price | type
Bút | 5000 | integer
Tẩy | ba nghìn | text
-- name
Bút
```

Giờ tới PostgreSQL. Bật máy chủ, rồi mở `psql`, công cụ dòng lệnh của nó:

```bash
docker run -d --rm --name learn-pg -e POSTGRES_PASSWORD=learn postgres:18
docker exec -it learn-pg psql -U postgres
```

Bên trong `psql`, chạy từng câu:

```
postgres=# CREATE TABLE products (
postgres(#   id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
postgres(#   name TEXT NOT NULL, price INTEGER NOT NULL);
CREATE TABLE
postgres=# INSERT INTO products (name, price) VALUES ('Bút', 5000);
INSERT 0 1
postgres=# INSERT INTO products (name, price) VALUES ('Tẩy', 'ba nghìn');
ERROR:  invalid input syntax for type integer: "ba nghìn"
postgres=# SELECT name FROM products WHERE name LIKE 'b%';
 name
------
(0 rows)
```

Gõ `\q` để thoát, rồi `docker stop learn-pg` để tắt và xóa container.

Lý do của từng quyết định:

- `--rm` tự xóa container khi tắt, hợp để học. Dữ liệu mất theo; muốn giữ thì cần volume (track
  `database/postgresql`).
- `postgres:18` ghi rõ bản. `latest` hôm nay và năm sau là hai bản khác nhau.
- Không mở cổng ra ngoài (`-p`), vì ta gõ lệnh từ bên trong container. Mật khẩu `learn` chỉ dùng
  để học.
- `id` khai báo khác: chỉ SQLite hiểu `INTEGER PRIMARY KEY` là tự tăng. PostgreSQL dùng
  `GENERATED ALWAYS AS IDENTITY`, MySQL dùng `AUTO_INCREMENT`.
- `LIKE 'b%'` không ra gì vì PostgreSQL phân biệt hoa thường; dùng `ILIKE` nếu muốn bỏ qua.

## Cùng làm (We Do): tới lượt MySQL

```bash
docker run -d --rm --name learn-mysql -e MYSQL_ROOT_PASSWORD=____ mysql:8.4
docker exec -it ____ mysql -uroot -plearn
```

```
mysql> CREATE DATABASE shop; USE shop;
mysql> CREATE TABLE products (
    ->   id INTEGER ____ PRIMARY KEY,
    ->   name VARCHAR(100) NOT NULL, price INTEGER NOT NULL);
mysql> INSERT INTO products (name, price) VALUES ('Bút', 5000);
mysql> SELECT name FROM products WHERE name LIKE 'b%';
mysql> SELECT CONCAT('a', 'b');
```

Gợi ý: xem lại lý do về `id` ở trên. Lần đầu máy chủ cần vài chục giây để khởi động; báo lỗi kết
nối thì chờ rồi thử lại.

Đáp án: `learn`, `learn-mysql`, `AUTO_INCREMENT`.

Kết quả của hai câu `SELECT` (chạy trên MySQL 8.4.13):

```text
+------+
| name |
+------+
| Bút  |
+------+
+------------------+
| CONCAT('a', 'b') |
+------------------+
| ab               |
+------------------+
```

Đúng như bảng ở mục 3, `LIKE 'b%'` tìm ra `Bút`. Nối chuỗi dùng `CONCAT` vì `||` có nghĩa khác.

## Tự làm (You Do)

1. **`broken_strict.sql`** — trong SQLite, tạo lại bảng `products` có `STRICT` và thử ghi
   `'ba nghìn'` vào `price`. Kết quả là lỗi
   `cannot store TEXT value in INTEGER column products.price`.
2. Chạy `setup.sql` của bài 014 trên PostgreSQL. Ghi lại những dòng phải sửa. Gợi ý: `PRAGMA`,
   khóa chính tự tăng.
3. Chọn hệ và viết hai câu lý do cho: (a) app ghi chú trên điện thoại, dùng cả khi mất mạng; (b)
   trang bán vé có hàng nghìn người mua cùng phút.

# Lỗi hay gặp

## 1. Dùng nháy kép cho chuỗi

Đoạn này chạy trong SQLite nên dễ thành thói quen (`misconception_double_quotes.sql`):

```sql
SELECT "xin chào" AS greeting;
```

```text
-- greeting
xin chào
```

Trên PostgreSQL, `WHERE name = "Bút"` báo:

```
ERROR:  column "Bút" does not exist
```

Vì sao: theo chuẩn SQL, nháy kép dành cho tên bảng và cột. SQLite không tìm thấy cột nên tạm coi
là chuỗi để tương thích với code cũ. Cách sửa: chuỗi luôn dùng nháy đơn.

## 2. Tin rằng chạy được trên SQLite là chạy được mọi nơi

Đoạn này chạy trong SQLite (`misconception_portable.sql`):

```sql
SELECT 1 / 0 AS result;
```

```text
-- result
NULL
```

PostgreSQL báo `ERROR:  division by zero`. Vì sao: mỗi hệ có lựa chọn riêng ở những chỗ này. Cách
sửa: phát triển và kiểm tra trên cùng loại, cùng phiên bản với máy chủ thật.

## 3. Tắt container rồi mất dữ liệu

Không báo lỗi, chỉ là bảng biến mất. Vì sao: dữ liệu nằm trong container, `--rm` xóa nó khi tắt.
Cách sửa: chấp nhận khi học; khi cần giữ thì gắn volume.

# Tóm tắt

- SQLite: thư viện và một file. PostgreSQL, MySQL: máy chủ nhiều người dùng.
- Phần lõi SQL giống nhau; khác ở kiểm tra kiểu, hoa thường, dấu nháy, khóa tự tăng.
- Docker chạy máy chủ mà không cài vào máy; ghi rõ phiên bản image.
- Thử trên đúng hệ sẽ dùng thật.

Đây là bài cuối L1. L2 bắt đầu với `016-schema-design`. Muốn đi sâu một hệ: track
`database/postgresql` hoặc `database/mysql`.
