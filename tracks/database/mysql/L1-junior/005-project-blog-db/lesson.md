---
title: "Mini-project: cơ sở dữ liệu blog"
track: database/mysql
level: L1
prereqs:
  - tracks/database/mysql/L1-junior/001-mysql-client-and-utf8mb4
  - tracks/database/mysql/L1-junior/002-mysql-data-types
  - tracks/database/mysql/L1-junior/003-upsert
  - tracks/database/mysql/L1-junior/004-storage-engines
status: verified
scene3d: null
sources:
  - https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html
  - https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-sets.html
  - https://dev.mysql.com/doc/refman/8.4/en/insert-on-duplicate.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thiết kế lược đồ bài viết, bình luận, nhãn có khóa ngoại.
2. Chọn collation riêng cho cột tìm kiếm và cột định danh.
3. Gắn nhãn và đếm lượt xem bằng upsert.
4. Viết truy vấn trang chủ và tìm kiếm không dấu.

# Giải thích

Bài này ghép 001–004. Blog có bài viết, bình luận, nhãn, và số lượt xem mỗi ngày.

## 1. Quyết định chính

| Phần | Quyết định | Vì sao |
|---|---|---|
| `posts.slug` | `utf8mb4_0900_as_cs`, `UNIQUE` | nằm trong địa chỉ trang, phải khớp chính xác |
| `posts.title` | `utf8mb4_vi_0900_ai_ci` | tìm không dấu, sắp theo tiếng Việt |
| `tags.name` | `utf8mb4_0900_as_ci`, `UNIQUE` | "má" khác "ma", "SQL" giống "sql" |
| `created_at` | `DATETIME`, ghi UTC | không vướng mốc 2038 |
| lượt xem | bảng riêng theo ngày | không khóa dòng bài viết mỗi lần có người đọc |

## 2. Xóa bài viết

Bình luận và liên kết nhãn đi theo bài: `ON DELETE CASCADE`. Bản thân nhãn thì ở lại.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TABLE posts (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    slug VARCHAR(100) COLLATE utf8mb4_0900_as_cs NOT NULL UNIQUE,
    title VARCHAR(200) COLLATE utf8mb4_vi_0900_ai_ci NOT NULL,
    body TEXT NOT NULL,
    created_at DATETIME NOT NULL
);
CREATE TABLE comments (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    post_id BIGINT NOT NULL,
    author VARCHAR(50) NOT NULL,
    body VARCHAR(1000) NOT NULL,
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE
);
CREATE TABLE tags (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(30) COLLATE utf8mb4_0900_as_ci NOT NULL UNIQUE
);
CREATE TABLE post_tags (
    post_id BIGINT NOT NULL,
    tag_id INT NOT NULL,
    PRIMARY KEY (post_id, tag_id),
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tags (id) ON DELETE CASCADE
);
CREATE TABLE daily_views (
    post_id BIGINT NOT NULL,
    day DATE NOT NULL,
    views INT UNSIGNED NOT NULL,
    PRIMARY KEY (post_id, day),
    FOREIGN KEY (post_id) REFERENCES posts (id) ON DELETE CASCADE
);

INSERT INTO posts (slug, title, body, created_at) VALUES
    ('hoc-mysql', 'Học MySQL từ đầu', '...', '2026-03-01 02:00:00'),
    ('du-lich-hue', 'Du lịch Huế 😀', '...', '2026-03-02 02:00:00');
INSERT INTO comments (post_id, author, body) VALUES (1, 'Lan', 'Hay quá'), (1, 'Minh', 'Cảm ơn'), (2, 'Hoa', 'Đẹp');
```

## Ví dụ mẫu (I Do): gắn nhãn và đếm lượt xem, `demo.sql`

```sql
INSERT INTO tags (name) VALUES ('SQL'), ('học') AS new ON DUPLICATE KEY UPDATE id = tags.id;
INSERT INTO tags (name) VALUES ('sql') AS new ON DUPLICATE KEY UPDATE id = tags.id;
INSERT IGNORE INTO post_tags SELECT 1, id FROM tags WHERE name IN ('sql', 'học');
INSERT IGNORE INTO post_tags SELECT 1, id FROM tags WHERE name IN ('sql', 'học');
SELECT p.title, GROUP_CONCAT(t.name ORDER BY t.name) AS tags
FROM posts AS p
JOIN post_tags AS pt ON pt.post_id = p.id
JOIN tags AS t ON t.id = pt.tag_id
GROUP BY p.id;

INSERT INTO daily_views VALUES (1, '2026-03-02', 1) AS new ON DUPLICATE KEY UPDATE views = daily_views.views + new.views;
INSERT INTO daily_views VALUES (1, '2026-03-02', 1) AS new ON DUPLICATE KEY UPDATE views = daily_views.views + new.views;
SELECT * FROM daily_views;
```

```text
+-------------------------+-----------+
| title                   | tags      |
+-------------------------+-----------+
| Học MySQL từ đầu        | học,SQL   |
+-------------------------+-----------+
+---------+------------+-------+
| post_id | day        | views |
+---------+------------+-------+
|       1 | 2026-03-02 |     2 |
+---------+------------+-------+
```

- `'sql'` trùng với `'SQL'` nhờ collation `as_ci`, nên chỉ có một nhãn.
- `UPDATE id = tags.id` là cách nói "trùng thì để yên", chặt hơn `INSERT IGNORE` vì vẫn báo các lỗi khác.
- Gắn lại cùng nhãn lần hai không tạo dòng mới: khóa chính gồm hai cột đã chặn. Ở đây `IGNORE` an toàn vì dữ liệu lấy từ chính bảng `tags`.

## Trang chủ và tìm kiếm: `screens.sql`

```sql
SELECT p.title, COUNT(c.id) AS comments
FROM posts AS p
LEFT JOIN comments AS c ON c.post_id = p.id
GROUP BY p.id
ORDER BY p.created_at DESC
LIMIT 10;

SELECT title FROM posts WHERE title LIKE '%hue%';
SELECT title FROM posts WHERE slug = 'Hoc-MySQL';
```

```text
+-------------------------+----------+
| title                   | comments |
+-------------------------+----------+
| Du lịch Huế 😀            |        1 |
| Học MySQL từ đầu        |        2 |
+-------------------------+----------+
```

Gõ `hue` không dấu vẫn ra "Huế". Địa chỉ `Hoc-MySQL` sai hoa thường thì không ra gì: mỗi bài chỉ có một địa chỉ đúng.

## Cùng làm (We Do): bài xem nhiều nhất tuần, `we_do.sql`

Yêu cầu: tổng lượt xem từ 1/3 tới 7/3/2026 của mỗi bài, bài không ai xem vẫn hiện 0, nhiều nhất đứng trước.

```sql
SELECT p.title, ____(SUM(v.views), 0) AS week_views
FROM posts AS p
____ JOIN daily_views AS v
    ON v.post_id = p.id AND v.day ____ '2026-03-01' AND '2026-03-07'
GROUP BY ____
ORDER BY week_views DESC;
```

Gợi ý: điều kiện ngày nằm ở `ON`, vì sao không ở `WHERE`? (Bài `database/core#010`.)

Đáp án (`we_do.sql`):

```sql
INSERT INTO daily_views VALUES (1, '2026-03-02', 40), (1, '2026-03-05', 60), (1, '2026-02-20', 900);

SELECT p.title, COALESCE(SUM(v.views), 0) AS week_views
FROM posts AS p
LEFT JOIN daily_views AS v
    ON v.post_id = p.id AND v.day BETWEEN '2026-03-01' AND '2026-03-07'
GROUP BY p.id
ORDER BY week_views DESC;
```

```text
+-------------------------+------------+
| title                   | week_views |
+-------------------------+------------+
| Học MySQL từ đầu        |        100 |
| Du lịch Huế 😀            |          0 |
+-------------------------+------------+
```

## Tự làm (You Do)

1. **`you_do_1.sql`** — xóa bài 1, đếm bình luận còn lại. Kết quả: `1`.
2. **`you_do_2.sql`** — tạo hai bài `Đà Lạt` và `Dạo phố`, in mọi tiêu đề theo thứ tự tiếng Việt. Kết quả: `Dạo phố`, `Du lịch Huế 😀`, `Đà Lạt`, `Học MySQL từ đầu`.
3. **`broken_you_do_3.sql`** — thử thêm bình luận cho bài 99. Kết quả là lỗi khóa ngoại.
4. Thêm tính năng trả lời bình luận: cần cột gì, khóa ngoại trỏ tới đâu, xóa bình luận gốc thì sao?

# Lỗi hay gặp

## 1. Đếm lượt xem bằng cột trong `posts`

`UPDATE posts SET views = views + 1` mỗi lần có người đọc: hai người đọc cùng lúc phải chờ nhau, và mất thông tin theo ngày. Cách sửa: bảng riêng; lượng truy cập rất lớn thì gom trong Redis rồi ghi xuống từng đợt.

## 2. Khai báo khóa ngoại ngay tại cột

`post_id BIGINT REFERENCES posts (id)`: MySQL 8.4 đọc cú pháp này nhưng **bỏ qua**, không tạo khóa ngoại. Cách sửa: viết dòng `FOREIGN KEY (...) REFERENCES ...` riêng. Kiểm tra bằng `SHOW CREATE TABLE`.

## 3. `LIKE '%từ%'` trên bảng lớn

Phải đọc mọi dòng, index không giúp được khi có `%` ở đầu. Cách sửa: vài nghìn bài thì chưa sao; lớn hơn thì dùng index `FULLTEXT` hoặc công cụ tìm kiếm riêng.

# Tóm tắt

- Mỗi cột chữ chọn collation theo cách nó được so.
- Bảng nối với khóa chính hai cột, `CASCADE` cho dữ liệu phụ thuộc.
- Upsert cho nhãn và lượt xem.
- Khóa ngoại viết thành dòng riêng.

Đây là bài cuối L1. L2 bắt đầu với bài 006.
