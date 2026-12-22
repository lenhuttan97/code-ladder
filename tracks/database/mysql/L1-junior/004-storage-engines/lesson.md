---
title: "Storage engine: InnoDB và MyISAM"
track: database/mysql
level: L1
prereqs:
  - tracks/database/mysql/L1-junior/001-mysql-client-and-utf8mb4
status: verified
scene3d: null
sources:
  - https://dev.mysql.com/doc/refman/8.4/en/storage-engines.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-introduction.html
  - https://dev.mysql.com/doc/refman/8.4/en/myisam-storage-engine.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích storage engine là gì.
2. Nêu bốn thứ InnoDB có mà MyISAM thiếu, và chứng minh hai trong số đó.
3. Kiểm tra một bảng đang dùng engine nào.
4. Chuyển một bảng cũ sang InnoDB.

# Giải thích

MySQL tách làm hai tầng. Tầng trên đọc SQL, kiểm tra quyền, lập kế hoạch. Tầng dưới, **storage engine**, thật sự đọc ghi dữ liệu xuống đĩa. Mỗi bảng chọn được một engine. PostgreSQL và SQLite không có lựa chọn này.

## 1. Vì sao cần biết

Bạn sẽ hầu như luôn dùng **InnoDB**, mặc định từ năm 2010. Nhưng hệ thống cũ và bài hướng dẫn cũ còn nhiều bảng **MyISAM**, và khác biệt chỉ lộ ra khi có sự cố.

## 2. So sánh

| | InnoDB | MyISAM |
|---|---|---|
| Transaction (`ROLLBACK`) | có | **không**, lệnh bị bỏ qua |
| Khóa ngoại | có | **không**, khai báo bị bỏ qua |
| Khóa khi ghi | từng dòng | **cả bảng** |
| Mất điện giữa chừng | tự phục hồi | có thể hỏng bảng, phải sửa tay |

Điều nguy hiểm là MyISAM **không báo lỗi** khi bạn dùng thứ nó không hỗ trợ.

## 3. Engine khác

`MEMORY` giữ bảng trong RAM, mất khi khởi động lại. `ARCHIVE`, `CSV` cho nhu cầu rất riêng. Khi học và làm việc thường ngày, chỉ cần InnoDB.

# Ví dụ

Mỗi file `.sql` chạy trong một cơ sở dữ liệu riêng.

## Ví dụ mẫu (I Do): transaction, `demo.sql`

```sql
CREATE TABLE safe_accounts (name VARCHAR(10) PRIMARY KEY, balance INT) ENGINE = InnoDB;
CREATE TABLE old_accounts (name VARCHAR(10) PRIMARY KEY, balance INT) ENGINE = MyISAM;
INSERT INTO safe_accounts VALUES ('Lan', 100), ('Minh', 0);
INSERT INTO old_accounts VALUES ('Lan', 100), ('Minh', 0);

START TRANSACTION;
UPDATE safe_accounts SET balance = balance - 50 WHERE name = 'Lan';
UPDATE old_accounts SET balance = balance - 50 WHERE name = 'Lan';
ROLLBACK;

SELECT 'InnoDB' AS engine, SUM(balance) AS total FROM safe_accounts
UNION ALL
SELECT 'MyISAM', SUM(balance) FROM old_accounts;
```

```text
+--------+-------+
| engine | total |
+--------+-------+
| InnoDB |   100 |
| MyISAM |    50 |
+--------+-------+
```

Hỏng giữa chừng, chưa kịp cộng cho Minh. InnoDB trả lại 100. Ở MyISAM, `ROLLBACK` không có tác dụng: 50 đồng biến mất, và không lệnh nào báo lỗi.

## Ví dụ mẫu, tiếp: khóa ngoại, `foreign_key.sql`

```sql
CREATE TABLE parents (id INT PRIMARY KEY) ENGINE = MyISAM;
CREATE TABLE children (
    id INT PRIMARY KEY,
    parent_id INT,
    FOREIGN KEY (parent_id) REFERENCES parents (id)
) ENGINE = MyISAM;
INSERT INTO children VALUES (1, 999);
SELECT * FROM children;
```

```text
+----+-----------+
| id | parent_id |
+----+-----------+
|  1 |       999 |
+----+-----------+
```

Cha 999 không tồn tại mà vẫn ghi được. `FOREIGN KEY` trong câu lệnh đã bị lặng lẽ bỏ đi.

## Cùng làm (We Do): tìm và chuyển bảng cũ, `we_do.sql`

Yêu cầu: liệt kê các bảng trong cơ sở dữ liệu hiện tại không dùng InnoDB, rồi chuyển.

```sql
SELECT table_name AS name, engine
FROM information_schema.____
WHERE table_schema = DATABASE() AND engine ____ 'InnoDB';

ALTER TABLE logs ____ = InnoDB;
```

Gợi ý: `information_schema` là cơ sở dữ liệu mô tả mọi bảng.

Đáp án (`we_do.sql`):

```sql
CREATE TABLE users (id INT PRIMARY KEY) ENGINE = InnoDB;
CREATE TABLE logs (id INT PRIMARY KEY) ENGINE = MyISAM;

SELECT table_name AS name, engine
FROM information_schema.tables
WHERE table_schema = DATABASE() AND engine <> 'InnoDB';

ALTER TABLE logs ENGINE = InnoDB;

SELECT table_name AS name, engine
FROM information_schema.tables
WHERE table_schema = DATABASE()
ORDER BY name;
```

```text
+------+--------+
| name | ENGINE |
+------+--------+
| logs | MyISAM |
+------+--------+
+-------+--------+
| name  | ENGINE |
+-------+--------+
| logs  | InnoDB |
| users | InnoDB |
+-------+--------+
```

`ALTER TABLE ... ENGINE` chép lại cả bảng và khóa ghi trong lúc chạy. Bảng lớn thì sao lưu trước và làm ngoài giờ.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in engine mặc định bằng `SELECT @@default_storage_engine`. Kết quả: `InnoDB`.
2. **`you_do_2.sql`** — làm lại ví dụ khóa ngoại với InnoDB và dùng `INSERT IGNORE` cho dòng sai, rồi đếm số dòng trong `children`. Kết quả: `0`.
3. Bạn tiếp quản một website cũ có 40 bảng MyISAM. Viết kế hoạch chuyển: thứ tự các bước, cách quay lại nếu hỏng.

# Lỗi hay gặp

## 1. Tin vào `ROLLBACK` mà không xem engine

Cách sửa: chạy truy vấn ở phần We Do trên mọi cơ sở dữ liệu cũ. Trộn bảng InnoDB và MyISAM trong một transaction thì chỉ một nửa được hoàn tác.

## 2. Chuyển sang InnoDB rồi thêm khóa ngoại bị lỗi

Sai (`broken_orphans.sql`):

```sql
CREATE TABLE parents (id INT PRIMARY KEY);
CREATE TABLE children (id INT PRIMARY KEY, parent_id INT);
INSERT INTO children VALUES (1, 999);
ALTER TABLE children ADD FOREIGN KEY (parent_id) REFERENCES parents (id);
```

```text
ERROR 1452 (23000) at line 4: Cannot add or update a child row: a foreign key constraint fails (`broken_orphans`.`#sql-temp`, CONSTRAINT `children_ibfk_1` FOREIGN KEY (`parent_id`) REFERENCES `parents` (`id`))
```

Vì sao: dữ liệu cũ có dòng con mồ côi, tích lại từ thời không ai kiểm tra. Cách sửa: tìm bằng `LEFT JOIN ... WHERE parents.id IS NULL`, quyết định xóa hay sửa, rồi mới thêm khóa.

## 3. Chọn MyISAM vì "đọc nhanh hơn"

Lời khuyên từ mười mấy năm trước. Vì sao không còn đúng: một lần ghi khóa cả bảng, mọi người đọc phải chờ; InnoDB giữ cả dữ liệu lẫn index trong bộ nhớ đệm. Cách sửa: dùng InnoDB, rồi thêm index cho truy vấn chậm.

# Tóm tắt

- Storage engine là tầng đọc ghi dữ liệu, chọn theo từng bảng.
- InnoDB: transaction, khóa ngoại, khóa từng dòng, tự phục hồi. Luôn dùng nó.
- MyISAM bỏ qua `ROLLBACK` và khóa ngoại mà không báo.
- `information_schema.tables` để kiểm tra, `ALTER TABLE ... ENGINE = InnoDB` để chuyển.

Bài tiếp theo: `005-project-blog-db` — ghép mọi thứ thành cơ sở dữ liệu blog.
