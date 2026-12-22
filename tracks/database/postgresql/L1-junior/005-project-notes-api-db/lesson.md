---
title: "Mini-project: cơ sở dữ liệu ghi chú có nhãn"
track: database/postgresql
level: L1
prereqs:
  - tracks/database/postgresql/L1-junior/002-jsonb
  - tracks/database/postgresql/L1-junior/003-arrays-enums
  - tracks/database/postgresql/L1-junior/004-upsert-returning
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/datatype-json.html
  - https://www.postgresql.org/docs/current/arrays.html
  - https://www.postgresql.org/docs/current/sql-insert.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn cột thường, mảng, `jsonb` hay enum cho từng phần dữ liệu và nêu lý do.
2. Viết truy vấn cho từng lời gọi API: lưu, tìm, đếm nhãn.
3. Cho phép gửi lại một ghi chú mà không tạo bản trùng.
4. Kiểm tra truy vấn chính có dùng index.

# Giải thích

App ghi chú chạy trên điện thoại, dùng được cả khi mất mạng, rồi đồng bộ lên máy chủ. Bài này làm phần cơ sở dữ liệu.

## 1. Yêu cầu

> Ghi chú có tiêu đề, nội dung, vài nhãn, và phần hiển thị (màu, ghim) khác nhau tùy bản ứng dụng. Điện thoại có thể gửi lại cùng một ghi chú nhiều lần khi mạng chập chờn.

## 2. Chọn kiểu

| Phần | Kiểu | Vì sao |
|---|---|---|
| mã ghi chú | `uuid`, do **điện thoại** sinh | tạo được khi mất mạng, gửi lại vẫn cùng mã |
| tiêu đề, nội dung | `text` | ghi chú nào cũng có |
| nhãn | `text[]` | danh sách ngắn, chỉ là chữ |
| hiển thị | `jsonb` | mỗi bản ứng dụng thêm một kiểu |
| trạng thái | enum | hai giá trị, rất ít đổi |
| lần sửa trên điện thoại | `int version` | biết bản nào mới hơn |

## 3. Gửi lại an toàn

Mã do điện thoại sinh cùng `ON CONFLICT (id)` khiến gửi lại không tạo bản thứ hai. Thêm `WHERE notes.version < EXCLUDED.version`: bản cũ tới muộn không đè bản mới. Đây là idempotency ở `queue/core#009`, áp dụng cho API.

# Ví dụ

Mỗi ví dụ chạy sau `setup.sql`:

```sql
CREATE TYPE note_status AS ENUM ('active', 'archived');
CREATE TABLE notes (
    id uuid PRIMARY KEY,
    owner_id int NOT NULL,
    title text NOT NULL CHECK (title <> ''),
    body text NOT NULL DEFAULT '',
    tags text[] NOT NULL DEFAULT '{}',
    display jsonb NOT NULL DEFAULT '{}',
    status note_status NOT NULL DEFAULT 'active',
    version int NOT NULL CHECK (version > 0)
);
CREATE INDEX notes_tags_idx ON notes USING gin (tags);

INSERT INTO notes (id, owner_id, title, tags, display, version) VALUES
    ('00000000-0000-0000-0000-000000000001', 1, 'Mua sữa', '{nhà}', '{"color": "vàng", "pinned": true}', 1),
    ('00000000-0000-0000-0000-000000000002', 1, 'Học index', '{học,sql}', '{"color": "xanh"}', 1),
    ('00000000-0000-0000-0000-000000000003', 2, 'Sơn tường', '{nhà}', '{}', 1);
```

## Ví dụ mẫu (I Do): lưu và gửi lại, `demo.sql`

```sql
PREPARE save_note (uuid, int, text, text[], jsonb, int) AS
INSERT INTO notes (id, owner_id, title, tags, display, version)
VALUES ($1, $2, $3, $4, $5, $6)
ON CONFLICT (id) DO UPDATE
SET title = EXCLUDED.title, tags = EXCLUDED.tags,
    display = notes.display || EXCLUDED.display, version = EXCLUDED.version
WHERE notes.version < EXCLUDED.version AND notes.owner_id = EXCLUDED.owner_id
RETURNING title, version, display;

EXECUTE save_note('00000000-0000-0000-0000-000000000001', 1, 'Mua sữa và bánh', '{nhà}', '{"color": "đỏ"}', 2);
EXECUTE save_note('00000000-0000-0000-0000-000000000001', 1, 'Mua sữa và bánh', '{nhà}', '{"color": "đỏ"}', 2);
EXECUTE save_note('00000000-0000-0000-0000-000000000001', 2, 'Ghi chú của người khác', '{}', '{}', 9);
SELECT count(*) AS notes, max(title) FILTER (WHERE version = 2) AS title FROM notes;
```

```text
      title      | version |             display
-----------------+---------+---------------------------------
 Mua sữa và bánh |       2 | {"color": "đỏ", "pinned": true}
(1 row)

 title | version | display
-------+---------+---------
(0 rows)

 title | version | display
-------+---------+---------
(0 rows)

 notes |      title
-------+-----------------
     3 | Mua sữa và bánh
(1 row)
```

- `PREPARE` đặt sẵn câu lệnh có tham số `$1`, `$2`; thư viện trong code cũng gửi tham số như vậy, nên không bị SQL injection.
- Lần gửi thứ hai không trả về dòng nào: cùng `version`, không có gì để làm. API coi đó là thành công.
- Lần thứ ba bị bỏ qua vì `owner_id` khác. Thiếu điều kiện này, ai đoán được mã là sửa được ghi chú của người khác.
- `notes.display || EXCLUDED.display` giữ `pinned`, chỉ đổi màu.

## Màn hình chính: `screens.sql`

```sql
SELECT title FROM notes
WHERE owner_id = 1 AND status = 'active' AND tags @> '{sql}'
ORDER BY title;

SELECT tag, count(*) AS notes
FROM notes, unnest(tags) AS tag
WHERE owner_id = 1 AND status = 'active'
GROUP BY tag
ORDER BY notes DESC, tag;

SELECT title, COALESCE((display ->> 'pinned')::boolean, false) AS pinned
FROM notes
WHERE owner_id = 1
ORDER BY pinned DESC, title;
```

```text
   title
-----------
 Học index
(1 row)

 tag | notes
-----+-------
 học |     1
 nhà |     1
 sql |     1
(3 rows)

   title   | pinned
-----------+--------
 Mua sữa   | t
 Học index | f
(2 rows)
```

Câu cuối đưa ghi chú được ghim lên đầu. `COALESCE` coi "không có khóa `pinned`" là không ghim; nếu không, `NULL` sẽ đứng trước `true` khi sắp giảm dần.

## Cùng làm (We Do): lưu trữ và đổi tên nhãn, `we_do.sql`

Yêu cầu: lưu trữ ghi chú 2 và trả về tiêu đề; đổi nhãn `nhà` thành `gia đình` trong mọi ghi chú của người 1, trả về số nhãn đã đổi.

```sql
UPDATE notes SET status = '____', version = version + 1
WHERE id = '00000000-0000-0000-0000-000000000002' AND ____ = 1
____ title;

UPDATE notes SET tags = ____(tags, 'nhà', 'gia đình')
WHERE owner_id = 1 AND ____
RETURNING title, tags;
```

Gợi ý: hàm thay phần tử trong mảng tên là `array_replace`.

Đáp án (`we_do.sql`):

```sql
UPDATE notes SET status = 'archived', version = version + 1
WHERE id = '00000000-0000-0000-0000-000000000002' AND owner_id = 1
RETURNING title;

UPDATE notes SET tags = array_replace(tags, 'nhà', 'gia đình')
WHERE owner_id = 1 AND tags @> '{nhà}'
RETURNING title, tags;
```

```text
   title
-----------
 Học index
(1 row)

  title  |     tags
---------+--------------
 Mua sữa | {"gia đình"}
(1 row)
```

`tags @> '{nhà}'` để chỉ ghi lại những dòng thật sự có nhãn đó. Ghi chú 3 của người khác không bị đụng tới.

## Tự làm (You Do)

1. **`you_do_1.sql`** — tìm ghi chú của người 1 có nhãn `nhà` **hoặc** `sql`. Gợi ý: toán tử `&&` hỏi hai mảng có phần tử chung không. Kết quả: `Học index`, `Mua sữa`.
2. **`you_do_2.sql`** — thêm 20000 ghi chú bằng `generate_series`, rồi dùng `EXPLAIN (COSTS off)` chứng tỏ câu lọc theo nhãn hiếm dùng `notes_tags_idx`. Kết quả có dòng `Bitmap Index Scan on notes_tags_idx`.
3. Yêu cầu mới: chia sẻ ghi chú cho người khác, kèm quyền xem hoặc sửa. Mảng `shared_with int[]` có đủ không? Thiết kế lại.

# Lỗi hay gặp

## 1. Máy chủ sinh mã khi nhận

Mỗi lần gửi lại là một mã mới, thành nhiều bản trùng. Cách sửa: nơi tạo ra ghi chú sinh mã.

## 2. Quên điều kiện chủ sở hữu trong upsert

`WHERE` của `DO UPDATE` là chỗ duy nhất ngăn ghi đè dữ liệu của người khác. Cách sửa: mọi câu ghi đều có `owner_id`, và có một ví dụ kiểm tra như lần `EXECUTE` thứ ba.

## 3. Đưa cả ghi chú vào `jsonb`

Nhanh lúc đầu, rồi không đặt được `CHECK` cho tiêu đề, không có kiểu cho `version`. Cách sửa: chỉ phần thật sự linh hoạt vào `jsonb`.

# Tóm tắt

- Cột thường cho phần chung, `text[]` cho danh sách chữ ngắn, `jsonb` cho phần thay đổi.
- Mã sinh ở nơi tạo, `ON CONFLICT` cộng `version`: gửi lại an toàn.
- Mọi truy vấn lọc theo chủ sở hữu.
- `@>` và `&&` trên mảng dùng được index GIN.

Đây là bài cuối L1. L2 bắt đầu với bài 006.
