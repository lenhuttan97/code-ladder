---
title: "Mini-project: cơ sở dữ liệu cho app việc cần làm"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/012-constraints
  - tracks/database/core/L1-junior/013-subqueries
status: verified
scene3d: null
sources:
  - https://sqlite.org/foreignkeys.html  # khóa ngoại, ON DELETE
  - https://sqlite.org/lang_createtable.html  # CHECK, UNIQUE, DEFAULT
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đi từ yêu cầu của màn hình tới ba bảng có khóa ngoại.
2. Đặt ràng buộc cho từng quy tắc của ứng dụng.
3. Viết truy vấn cho màn hình chính bằng `LEFT JOIN` và `GROUP BY`.
4. Kiểm tra lược đồ bằng dữ liệu đúng lẫn dữ liệu sai.

# Giải thích

Bài này ghép các bài 007–013. Màn hình chính của app việc cần làm:

> Mỗi người dùng có nhiều **danh sách** (Nhà, Công ty). Mỗi danh sách có nhiều **việc**. Màn
> hình chính hiện từng danh sách kèm số việc còn lại, và mục "Sắp tới hạn".

## 1. Danh từ thành bảng

Ba thứ cần lưu và phân biệt từng cái: người dùng, danh sách, việc. Quan hệ đều là một-nhiều,
nên khóa ngoại nằm ở phía "nhiều":

```mermaid
erDiagram
    USERS ||--o{ LISTS : "có"
    LISTS ||--o{ TASKS : "gồm"
```

`tasks` không cần cột `user_id`: đi qua `lists` là biết việc của ai. Lưu thêm thì có ngày hai
nơi mâu thuẫn nhau.

## 2. Quy tắc thành ràng buộc

| Quy tắc | Ràng buộc |
|---|---|
| Email không trùng | `UNIQUE` |
| Một người không có hai danh sách cùng tên | `UNIQUE (user_id, name)` |
| Tên việc không được trống | `NOT NULL` và `CHECK (title <> '')` |
| Xóa danh sách thì xóa luôn việc bên trong | `ON DELETE CASCADE` |

## 3. Lưu "đã xong" thế nào

Dùng cột `done_at` ghi thời điểm hoàn thành, `NULL` nghĩa là chưa xong. So với cột đúng/sai, nó
trả lời thêm được "tuần này xong mấy việc". Ngày lưu dạng `YYYY-MM-DD` để so sánh theo chữ cũng
đúng thứ tự.

# Ví dụ

## Ví dụ mẫu (I Do), bước 1: lược đồ `setup.sql`

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE lists (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    UNIQUE (user_id, name)
);

CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    list_id INTEGER NOT NULL REFERENCES lists (id) ON DELETE CASCADE,
    title TEXT NOT NULL CHECK (title <> ''),
    due_on TEXT,
    done_at TEXT
);

INSERT INTO users (id, email) VALUES (1, 'lan@example.com'), (2, 'minh@example.com');
INSERT INTO lists (id, user_id, name) VALUES (1, 1, 'Nhà'), (2, 1, 'Công ty'), (3, 1, 'Du lịch'), (4, 2, 'Nhà');
INSERT INTO tasks (list_id, title, due_on, done_at) VALUES
    (1, 'Mua sữa', '2026-03-02', NULL),
    (1, 'Trả tiền điện', '2026-03-01', '2026-03-01'),
    (2, 'Gửi báo cáo', '2026-03-04', NULL),
    (2, 'Đặt phòng họp', NULL, NULL),
    (4, 'Sửa bóng đèn', '2026-03-02', NULL);
```

Hai người đều có danh sách "Nhà" được, vì `UNIQUE` tính theo **cặp** `(user_id, name)`.

## Bước 2: màn hình chính, `demo.sql`

```sql
SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON t.list_id = l.id AND t.done_at IS NULL
WHERE l.user_id = 1
GROUP BY l.id
ORDER BY l.name;

SELECT t.title, l.name AS list_name, t.due_on
FROM tasks AS t
JOIN lists AS l ON l.id = t.list_id
WHERE l.user_id = 1 AND t.done_at IS NULL AND t.due_on <= '2026-03-04'
ORDER BY t.due_on;
```

```text
-- name | remaining
Công ty | 2
Du lịch | 0
Nhà | 1
-- title | list_name | due_on
Mua sữa | Nhà | 2026-03-02
Gửi báo cáo | Công ty | 2026-03-04
```

Lý do của từng quyết định:

- `LEFT JOIN`: "Du lịch" trống vẫn phải hiện, với số 0.
- `t.done_at IS NULL` nằm trong `ON`. Để ở `WHERE` thì danh sách nào đã xong hết việc sẽ biến
  mất: việc của nó có cặp nhưng bị lọc.
- `COUNT(t.id)` chứ không phải `COUNT(*)`, nếu không "Du lịch" ra 1.
- Cả hai truy vấn đều có `l.user_id = 1`. Quên dòng này là hiện việc của người khác, một lỗi
  bảo mật thật sự.
- Câu sau dùng `JOIN` thường vì chỉ quan tâm tới việc có thật.

## Cùng làm (We Do): hoàn thành và chuyển việc

Yêu cầu: đánh dấu xong việc 1 vào ngày 2026-03-02; chuyển việc 4 sang danh sách "Nhà" của cùng
người dùng mà không viết thẳng số `1`; rồi in lại số việc còn lại.

```sql
UPDATE tasks SET ____ = '2026-03-02' WHERE id = 1;

UPDATE tasks
SET list_id = (SELECT id FROM lists WHERE ____ AND ____)
WHERE id = 4;

SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON ____
WHERE l.user_id = 1
GROUP BY l.id
ORDER BY l.name;
```

Gợi ý: có hai danh sách tên "Nhà", nên lọc theo tên thôi là chưa đủ.

Đáp án (`we_do.sql`):

```sql
UPDATE tasks SET done_at = '2026-03-02' WHERE id = 1;

UPDATE tasks
SET list_id = (SELECT id FROM lists WHERE user_id = 1 AND name = 'Nhà')
WHERE id = 4;

SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON t.list_id = l.id AND t.done_at IS NULL
WHERE l.user_id = 1
GROUP BY l.id
ORDER BY l.name;
```

```text
-- name | remaining
Công ty | 1
Du lịch | 0
Nhà | 1
```

Truy vấn con chắc chắn trả về tối đa một dòng nhờ `UNIQUE (user_id, name)`.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in phần trăm việc đã xong của người dùng 1, số nguyên. Gợi ý:
   `COUNT(t.done_at) * 100 / COUNT(*)`. Kết quả: `25`.
2. **`you_do_2.sql`** — in các danh sách không còn việc nào chưa xong, của mọi người dùng, dùng
   `NOT EXISTS`. Kết quả: `Du lịch`.
3. **`you_do_3.sql`** — thêm bảng `tags` và bảng nối `task_tags` để một việc có nhiều nhãn. Gắn
   nhãn `gấp` cho việc 1 và 3, in tên các việc đó. Kết quả: `Mua sữa`, `Gửi báo cáo`.
4. **`you_do_4.sql`** — xóa người dùng 1, đếm số việc còn lại trong toàn hệ thống. Đoán trước
   khi chạy. Kết quả: `1`.

# Lỗi hay gặp

## 1. Lọc việc chưa xong trong `WHERE`

Đoạn này làm mất danh sách đã xong hết (`misconception_filter_in_where.sql`):

```sql
UPDATE tasks SET done_at = '2026-03-02' WHERE list_id = 1;
SELECT l.name, COUNT(t.id) AS remaining
FROM lists AS l
LEFT JOIN tasks AS t ON t.list_id = l.id
WHERE l.user_id = 1 AND t.done_at IS NULL
GROUP BY l.id
ORDER BY l.name;
```

```text
-- name | remaining
Công ty | 2
Du lịch | 0
```

Vì sao: mọi việc của "Nhà" đều có `done_at` nên bị `WHERE` loại hết, nhóm không còn dòng nào.
Cách sửa: đưa điều kiện vào `ON`.

## 2. Việc không thuộc danh sách nào

Sai (`broken_unknown_list.sql`):

```sql
INSERT INTO tasks (list_id, title) VALUES (99, 'Việc lạc');
```

```text
ERROR: FOREIGN KEY constraint failed
```

Vì sao: không có danh sách 99. Không có ràng buộc này, việc sẽ được lưu nhưng không màn hình nào
hiện nó. Cách sửa: lấy `id` danh sách thật trước.

## 3. Hai danh sách cùng tên

Sai (`broken_duplicate_list.sql`):

```sql
INSERT INTO lists (user_id, name) VALUES (1, 'Nhà');
```

```text
ERROR: UNIQUE constraint failed: lists.user_id, lists.name
```

Vì sao: người dùng 1 đã có "Nhà". Cách sửa: ứng dụng bắt lỗi này và báo cho người dùng.

# Tóm tắt

- Danh từ cần lưu thành bảng; khóa ngoại ở phía "nhiều"; không lưu điều suy ra được.
- Mỗi quy tắc ứng dụng tìm một ràng buộc tương ứng.
- Màn hình tổng hợp: `LEFT JOIN`, điều kiện trong `ON`, `COUNT(con.id)`.
- Mọi truy vấn của người dùng phải lọc theo người dùng đó.

Bài tiếp theo: `015-compare-engines` — chạy cùng SQL này trên PostgreSQL và MySQL.
