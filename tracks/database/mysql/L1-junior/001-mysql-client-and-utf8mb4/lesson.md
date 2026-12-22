---
title: "Client mysql và bảng mã utf8mb4"
track: database/mysql
level: L1
prereqs:
  - tracks/database/core/L1-junior/015-compare-engines
status: verified
scene3d: null
sources:
  - https://dev.mysql.com/doc/refman/8.4/en/mysql.html
  - https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-utf8mb4.html
  - https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-sets.html  # ai_ci, as_cs, vi_0900
  - https://hub.docker.com/_/mysql
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy MySQL bằng Docker và kết nối bằng client `mysql`.
2. Dùng `SHOW` và `DESCRIBE` để xem cơ sở dữ liệu.
3. Phân biệt bảng mã (charset) với quy tắc so chữ (collation).
4. Chọn collation phù hợp cho cột tiếng Việt.

# Giải thích

`database/core#015` đã so ba hệ. Track này dạy phần riêng của MySQL. Thứ đầu tiên người Việt vấp phải là chữ có dấu.

## 1. Chạy và kết nối

```bash
docker run -d --name my -e MYSQL_ROOT_PASSWORD=learn -v mydata:/var/lib/mysql mysql:8.4
docker exec -it my mysql -uroot -p --default-character-set=utf8mb4
```

Lần đầu máy chủ cần vài chục giây để khởi tạo. Lệnh hay dùng:

| Lệnh | Việc |
|---|---|
| `SHOW DATABASES;` | liệt kê cơ sở dữ liệu |
| `USE shop;` | chọn cơ sở dữ liệu |
| `SHOW TABLES;` | liệt kê bảng |
| `DESCRIBE users;` | các cột của bảng |
| `SHOW CREATE TABLE users;` | câu lệnh tạo bảng đầy đủ |

Kết thúc câu bằng `\G` thay cho `;` để hiện từng dòng theo chiều dọc.

## 2. Bảng mã: `utf8mb4`

**Bảng mã** quy định chữ được lưu thành byte nào. Trong MySQL, `utf8mb4` là UTF-8 thật. Tên `utf8` (hay `utf8mb3`) là bản cũ chỉ chứa tối đa 3 byte mỗi chữ, nên **không lưu được emoji**. Luôn dùng `utf8mb4`; từ MySQL 8.0 nó là mặc định.

## 3. Collation: so chữ thế nào

**Collation** quy định hai chuỗi có bằng nhau không và cái nào đứng trước. Đọc tên:

- `ai` / `as`: bỏ qua dấu / phân biệt dấu (accent insensitive / sensitive)
- `ci` / `cs`: bỏ qua hoa thường / phân biệt hoa thường

Mặc định là `utf8mb4_0900_ai_ci`: **bỏ qua cả dấu lẫn hoa thường**. `'Hoa'`, `'hoa'`, `'Hòa'`, `'Hỏa'` đều bằng nhau. Tiện cho ô tìm kiếm, nguy hiểm cho cột `UNIQUE`.

`utf8mb4_vi_0900_ai_ci` và `utf8mb4_vi_0900_as_cs` xếp đúng thứ tự bảng chữ cái tiếng Việt, trong đó `đ` là một chữ riêng đứng sau `d`.

# Ví dụ

Mỗi file `.sql` chạy trong một cơ sở dữ liệu riêng. `bash code/run.sh` cần Docker, mất khoảng nửa phút để MySQL khởi động.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
CREATE TABLE people (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL);
INSERT INTO people (name) VALUES ('Hoa'), ('Hòa'), ('Đức'), ('Dung'), ('An 😀');
DESCRIBE people;

SELECT name FROM people WHERE name = 'hoa';
SELECT name FROM people WHERE name = 'hoa' COLLATE utf8mb4_0900_as_ci;
SELECT name, CHAR_LENGTH(name) AS chars, LENGTH(name) AS bytes FROM people WHERE id IN (2, 5);
```

```text
+-------+-------------+------+-----+---------+----------------+
| Field | Type        | Null | Key | Default | Extra          |
+-------+-------------+------+-----+---------+----------------+
| id    | int         | NO   | PRI | NULL    | auto_increment |
| name  | varchar(50) | NO   |     | NULL    |                |
+-------+-------------+------+-----+---------+----------------+
+------+
| name |
+------+
| Hoa  |
| Hòa  |
+------+
+------+
| name |
+------+
| Hoa  |
+------+
+---------+-------+-------+
| name    | chars | bytes |
+---------+-------+-------+
| Hòa     |     3 |     4 |
| An 😀     |     4 |     7 |
+---------+-------+-------+
```

- Câu đầu trả về cả Hoa lẫn Hòa: collation mặc định bỏ qua dấu.
- `COLLATE ..._as_ci` đổi cách so cho riêng câu đó: phân biệt dấu, vẫn bỏ qua hoa thường.
- `LENGTH` đếm byte, `CHAR_LENGTH` đếm chữ. `ò` 2 byte, emoji 4 byte. Giới hạn của `VARCHAR(50)` tính theo **chữ**.

## Ví dụ mẫu, tiếp: thứ tự tiếng Việt, `sort.sql`

```sql
CREATE TABLE people (name VARCHAR(50) NOT NULL);
INSERT INTO people VALUES ('Đức'), ('Dung'), ('Em'), ('Đan'), ('Dương');
SELECT GROUP_CONCAT(name ORDER BY name COLLATE utf8mb4_0900_ai_ci) AS default_order,
       GROUP_CONCAT(name ORDER BY name COLLATE utf8mb4_vi_0900_ai_ci) AS vietnamese_order
FROM people;
```

```text
+-----------------------------+-----------------------------+
| default_order               | vietnamese_order            |
+-----------------------------+-----------------------------+
| Đan,Đức,Dung,Dương,Em       | Dung,Dương,Đan,Đức,Em       |
+-----------------------------+-----------------------------+
```

Với collation tiếng Việt, mọi tên vần D đứng trước mọi tên vần Đ, đúng như danh bạ.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: `username` phải phân biệt dấu nhưng không phân biệt hoa thường (`Lan` và `lan` là một, `Hoa` và `Hòa` là hai). `full_name` sắp theo tiếng Việt.

```sql
CREATE TABLE users (
    username VARCHAR(30) CHARACTER SET utf8mb4 COLLATE ____ PRIMARY KEY,
    full_name VARCHAR(100) COLLATE ____ NOT NULL
);
```

Gợi ý: ghép từ `as`/`ai` và `cs`/`ci`.

Đáp án (`we_do.sql`):

```sql
CREATE TABLE users (
    username VARCHAR(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci PRIMARY KEY,
    full_name VARCHAR(100) COLLATE utf8mb4_vi_0900_ai_ci NOT NULL
);
INSERT INTO users VALUES ('hoa', 'Trần Hoa'), ('hòa', 'Lê Hòa');
INSERT IGNORE INTO users VALUES ('HOA', 'Người thứ ba');
SELECT username, full_name FROM users ORDER BY full_name;
```

```text
+----------+------------+
| username | full_name  |
+----------+------------+
| hòa      | Lê Hòa     |
| hoa      | Trần Hoa   |
+----------+------------+
```

`hoa` và `hòa` cùng tồn tại; `HOA` bị coi là trùng với `hoa` nên `INSERT IGNORE` bỏ qua.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in kết quả `'a' = 'A'`, `'a' = 'á'` với collation mặc định, và `'a' = 'á' COLLATE utf8mb4_0900_as_cs`. Kết quả: `1 1 0`.
2. **`you_do_2.sql`** — in collation mặc định của `utf8mb4` bằng `SELECT @@collation_database`. Kết quả: `utf8mb4_0900_ai_ci`.
3. Kiểm tra một cơ sở dữ liệu có sẵn: bảng nào còn dùng `utf8mb3`? Gợi ý: `information_schema.columns`.

# Lỗi hay gặp

## 1. Email hay tên bị coi là trùng

Sai (`broken_unique_accent.sql`):

```sql
CREATE TABLE tags (name VARCHAR(30) UNIQUE);
INSERT INTO tags VALUES ('má');
INSERT INTO tags VALUES ('ma');
```

```text
ERROR 1062 (23000) at line 3: Duplicate entry 'ma' for key 'tags.name'
```

Vì sao: với collation bỏ qua dấu, `má` bằng `ma`. Cách sửa: cột cần duy nhất chính xác thì dùng `as_cs` hoặc `as_ci`.

## 2. Bảng dùng `utf8` cũ

Sai (`broken_emoji.sql`):

```sql
CREATE TABLE comments (body VARCHAR(50)) CHARACTER SET utf8mb3;
INSERT INTO comments VALUES ('Tuyệt 😀');
```

```text
ERROR 1366 (HY000) at line 2: Incorrect string value: '\xF0\x9F\x98\x80' for column 'body' at row 1
```

Vì sao: `utf8mb3` không chứa được chữ 4 byte. Cách sửa: `ALTER TABLE comments CONVERT TO CHARACTER SET utf8mb4;`.

## 3. Chữ thành dấu hỏi hay ký tự lạ

Bảng đúng `utf8mb4` mà vẫn thấy `Tr?`. Vì sao: **kết nối** dùng bảng mã khác. Cách sửa: client thêm `--default-character-set=utf8mb4`; trong code đặt charset của kết nối.

# Tóm tắt

- `SHOW TABLES`, `DESCRIBE`, `SHOW CREATE TABLE`, `\G`.
- Luôn `utf8mb4`, ở cả bảng lẫn kết nối.
- Mặc định so chữ bỏ qua dấu và hoa thường; cột duy nhất cần xem lại.
- `utf8mb4_vi_0900_ai_ci` để sắp theo tiếng Việt.

Bài tiếp theo: `002-mysql-data-types` — chọn kiểu cho từng cột.
