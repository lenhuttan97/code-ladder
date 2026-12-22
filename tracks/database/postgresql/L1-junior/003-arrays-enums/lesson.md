---
title: "Cột mảng và kiểu enum"
track: database/postgresql
level: L1
prereqs:
  - tracks/database/postgresql/L1-junior/001-psql-and-data-types
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/arrays.html
  - https://www.postgresql.org/docs/current/datatype-enum.html  # thứ tự, thêm giá trị
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo cột mảng, tìm theo phần tử và tách mảng thành dòng.
2. Tạo kiểu `enum` và thêm giá trị mới.
3. Quyết định dùng mảng hay bảng nối.
4. Quyết định dùng enum hay `CHECK` hay bảng tra.

# Giải thích

Bài viết có vài nhãn, ngày làm việc có vài ca. PostgreSQL cho một ô chứa **mảng** các giá trị cùng kiểu, và cho tự định nghĩa kiểu **enum** chỉ nhận vài giá trị.

## 1. Mảng

- Khai báo: `tags text[]`. Ghi: `ARRAY['sql', 'web']` hoặc `'{sql,web}'`.
- Đọc phần tử: `tags[1]`. Vị trí đếm từ **1**, khác hầu hết ngôn ngữ lập trình.
- Có chứa không: `'sql' = ANY (tags)`, hoặc `tags @> ARRAY['sql']` (dùng được index GIN).
- Thành dòng: `unnest(tags)`. Thêm, bỏ: `array_append`, `array_remove`.

## 2. Mảng hay bảng nối?

| | Mảng | Bảng nối |
|---|---|---|
| Đọc cùng bài viết | có sẵn, không cần `JOIN` | cần `JOIN` |
| Khóa ngoại cho từng phần tử | **không** | có |
| Thông tin thêm (ai gắn, lúc nào) | không | có |
| Đổi tên nhãn | sửa mọi dòng | sửa một dòng |

Mảng hợp với danh sách ngắn, chỉ là giá trị đơn thuần. Phần tử mà trỏ tới dòng ở bảng khác thì dùng bảng nối (bài `database/core#014`).

## 3. Enum

`CREATE TYPE order_status AS ENUM ('new', 'paid', 'shipped')`. Ghi sai là bị từ chối. Thứ tự so sánh là thứ tự **khai báo**, nên `status > 'new'` có nghĩa.

Thêm giá trị thì dễ (`ALTER TYPE ... ADD VALUE`), nhưng **không xóa được** giá trị.

## 4. Enum, `CHECK`, hay bảng tra?

- Tập giá trị rất ít đổi: enum.
- Có thể phải bỏ bớt giá trị: `text` với `CHECK (status IN (...))`.
- Người dùng tự thêm giá trị, hoặc mỗi giá trị có thông tin riêng (tên hiển thị, màu): bảng tra với khóa ngoại.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TYPE post_status AS ENUM ('draft', 'review', 'published');
CREATE TABLE posts (
    id int PRIMARY KEY,
    title text NOT NULL,
    status post_status NOT NULL DEFAULT 'draft',
    tags text[] NOT NULL DEFAULT '{}'
);
INSERT INTO posts VALUES
    (1, 'Học SQL', 'published', '{sql,beginner}'),
    (2, 'Index là gì', 'review', '{sql,performance}'),
    (3, 'Ghi chú', 'draft', '{}');
```

## Ví dụ mẫu (I Do): `demo.sql`

```sql
SELECT title, tags[1] AS first_tag, cardinality(tags) AS tag_count FROM posts ORDER BY id;
SELECT title FROM posts WHERE 'sql' = ANY (tags) ORDER BY id;
SELECT tag, count(*) FROM posts, unnest(tags) AS tag GROUP BY tag ORDER BY count(*) DESC, tag;
SELECT title, status FROM posts WHERE status >= 'review' ORDER BY status DESC;
```

```text
    title    | first_tag | tag_count
-------------+-----------+-----------
 Học SQL     | sql       |         2
 Index là gì | sql       |         2
 Ghi chú     | NULL      |         0
(3 rows)

    title
-------------
 Học SQL
 Index là gì
(2 rows)

     tag     | count
-------------+-------
 sql         |     2
 beginner    |     1
 performance |     1
(3 rows)

    title    |  status
-------------+-----------
 Học SQL     | published
 Index là gì | review
(2 rows)
```

- `tags[1]` của mảng rỗng là `NULL`, không báo lỗi. `cardinality` đếm phần tử, mảng rỗng cho 0.
- `unnest` biến mỗi phần tử thành một dòng, rồi `GROUP BY` như bình thường. Bài "Ghi chú" không có nhãn nên không góp dòng nào.
- `status >= 'review'` theo thứ tự khai báo. So theo chữ cái thì `'published' < 'review'` và kết quả sẽ khác.

## Cùng làm (We Do): `we_do.sql`

Yêu cầu: thêm nhãn `web` cho bài 3, bỏ nhãn `beginner` khỏi bài 1, rồi thêm trạng thái `archived` vào sau `published` và dùng nó cho bài 1.

```sql
UPDATE posts SET tags = ____(tags, 'web') WHERE id = 3;
UPDATE posts SET tags = ____(tags, 'beginner') WHERE id = 1;
ALTER TYPE post_status ____ 'archived' AFTER 'published';
UPDATE posts SET status = ____ WHERE id = 1;
```

Gợi ý: tên hàm nằm ở mục 1.

Đáp án (`we_do.sql`):

```sql
UPDATE posts SET tags = array_append(tags, 'web') WHERE id = 3;
UPDATE posts SET tags = array_remove(tags, 'beginner') WHERE id = 1;
ALTER TYPE post_status ADD VALUE 'archived' AFTER 'published';
UPDATE posts SET status = 'archived' WHERE id = 1;
SELECT id, status, tags FROM posts ORDER BY id;
```

```text
 id |  status  |       tags
----+----------+-------------------
  1 | archived | {sql}
  2 | review   | {sql,performance}
  3 | draft    | {web}
(3 rows)
```

`array_append` không kiểm tra trùng: gọi hai lần thì có hai nhãn `web`.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in các bài có **cả hai** nhãn `sql` và `performance`. Kết quả: `Index là gì`.
2. **`you_do_2.sql`** — gộp ngược lại: từ các dòng `(1, 'a')`, `(1, 'b')`, `(2, 'c')`, tạo mỗi nhóm một mảng bằng `array_agg(... ORDER BY ...)`. Kết quả: `1 | {a,b}`, `2 | {c}`.
3. **`you_do_3.sql`** — liệt kê mọi giá trị của `post_status` bằng `enum_range(NULL::post_status)`. Kết quả: `{draft,review,published}`.

# Lỗi hay gặp

## 1. Giá trị không có trong enum

Sai (`broken_enum.sql`):

```sql
UPDATE posts SET status = 'publish' WHERE id = 3;
```

```text
ERROR:  invalid input value for enum post_status: "publish"
LINE 1: UPDATE posts SET status = 'publish' WHERE id = 3;
                                  ^
```

Vì sao: đúng việc enum phải làm. Cách sửa: sửa chính tả; cần giá trị mới thì `ALTER TYPE ... ADD VALUE`.

## 2. Dùng dấu ngoặc JSON cho mảng

Sai (`broken_array.sql`):

```sql
UPDATE posts SET tags = '["sql"]' WHERE id = 3;
```

```text
ERROR:  malformed array literal: "["sql"]"
LINE 1: UPDATE posts SET tags = '["sql"]' WHERE id = 3;
                                ^
DETAIL:  "[" must introduce explicitly-specified array dimensions.
```

Vì sao: mảng của PostgreSQL viết bằng `{}`. Cách sửa: `'{sql}'` hoặc `ARRAY['sql']`. Trong code thì đưa mảng qua tham số, thư viện tự lo.

## 3. Đếm vị trí từ 0

Đoạn này trả về `NULL` (`wrong_zero.sql`):

```sql
SELECT tags[0] AS zero, tags[1] AS one FROM posts WHERE id = 1;
```

```text
 zero | one
------+-----
 NULL | sql
(1 row)
```

Vì sao: vị trí bắt đầu từ 1, đọc ngoài khoảng thì ra `NULL` chứ không báo.

# Tóm tắt

- Mảng cho danh sách ngắn, chỉ là giá trị; cần khóa ngoại thì bảng nối.
- `ANY`, `@>`, `unnest`, `array_append`, `array_remove`; vị trí từ 1.
- Enum chặn giá trị lạ, so theo thứ tự khai báo, thêm được mà không xóa được.
- Hay thay đổi thì `CHECK` hoặc bảng tra.

Bài tiếp theo: `004-upsert-returning` — thêm hoặc cập nhật trong một câu.
