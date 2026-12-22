---
title: "CTE: chia truy vấn dài thành từng bước, và đi hết một cái cây"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L1-junior/013-subqueries
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_with.html
  - https://www.postgresql.org/docs/current/queries-with.html  # recursive queries, cycle detection
  - https://dev.mysql.com/doc/refman/8.4/en/with.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại truy vấn con lồng nhau thành các bước có tên bằng `WITH`.
2. Giải thích hai phần của một CTE đệ quy và điều kiện dừng của nó.
3. Dùng `WITH RECURSIVE` để lấy cả cây con hoặc đường đi lên gốc.
4. Phát hiện và chặn vòng lặp vô hạn khi dữ liệu có chu trình.

# Giải thích

Bài 013 đã dùng truy vấn con trong `WHERE` và `FROM`. Lồng một tầng thì ổn. Lồng hai, ba tầng thì
phải đọc từ trong ra ngoài, và một đoạn hay bị chép lại nhiều lần.

## `WITH`: đặt tên cho từng bước

**CTE** (common table expression) là truy vấn con có tên, viết ở đầu câu lệnh:

```sql
WITH bước_1 AS (SELECT ...),
     bước_2 AS (SELECT ... FROM bước_1)
SELECT ... FROM bước_2;
```

Bạn đọc từ trên xuống như đọc một công thức nấu ăn, và bước sau dùng được kết quả bước trước.

CTE khác view (bài 021) ở phạm vi: view tồn tại mãi trong cơ sở dữ liệu, còn CTE chỉ sống trong
**một câu lệnh**.

## `WITH RECURSIVE`: lặp cho tới khi hết

Danh mục hàng có thể lồng sâu tùy ý: Điện tử > Máy tính > Laptop. Mỗi lần `JOIN` bảng với chính nó
chỉ đi thêm được một tầng, mà ta không biết trước có bao nhiêu tầng.

CTE đệ quy gồm hai phần nối bằng `UNION ALL`:

1. **Phần khởi đầu**: các hàng xuất phát.
2. **Phần lặp**: từ các hàng **vừa tìm được**, tìm hàng tiếp theo.

Phần lặp chạy đi chạy lại cho tới khi không sinh thêm hàng nào. Không có gì khác bảo nó dừng, nên
điều kiện dừng nằm ở chính `WHERE` hoặc `JOIN` của phần lặp.

# Ví dụ

Dữ liệu dùng chung (`setup.sql`). Cột `parent_id` trỏ về chính bảng `categories`, và `NULL` nghĩa
là danh mục gốc:

```sql
CREATE TABLE sales (id INTEGER PRIMARY KEY, seller TEXT NOT NULL, amount INTEGER NOT NULL);
INSERT INTO sales (seller, amount) VALUES
    ('An', 300), ('An', 500), ('Bình', 200), ('Bình', 100), ('Chi', 900);

CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    parent_id INTEGER REFERENCES categories (id)
);
INSERT INTO categories VALUES
    (1, 'Điện tử', NULL), (2, 'Máy tính', 1), (3, 'Laptop', 2),
    (4, 'Điện thoại', 1), (5, 'Sách', NULL);
```

## Ví dụ mẫu (I Do): người bán trên mức trung bình

Viết bằng truy vấn con (`nested.sql`), phép tính tổng phải chép hai lần:

```sql
SELECT seller, total
FROM (SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller)
WHERE total > (
    SELECT AVG(total)
    FROM (SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller)
)
ORDER BY total DESC;
```

Viết bằng CTE (`demo.sql`):

```sql
WITH seller_totals AS (
    SELECT seller, SUM(amount) AS total
    FROM sales
    GROUP BY seller
),
average AS (
    SELECT AVG(total) AS value FROM seller_totals
)
SELECT seller_totals.seller, seller_totals.total
FROM seller_totals
CROSS JOIN average
WHERE seller_totals.total > average.value
ORDER BY seller_totals.total DESC;
```

Cả hai cho cùng kết quả:

```
-- seller | total
Chi | 900
An | 800
```

Cách nghĩ khi viết bản CTE:

- Câu hỏi có hai bước: tính tổng mỗi người, rồi tính trung bình của các tổng. Mỗi bước thành một
  CTE.
- Tên CTE nói rõ nó chứa gì (`seller_totals`), không đặt `t1`, `tmp`.
- `average` chỉ có một hàng, nên `CROSS JOIN` chỉ gắn con số đó vào mỗi người, không nhân số hàng.

## Đệ quy nhỏ nhất: đếm từ 1 đến 5

```sql
WITH RECURSIVE counter(n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM counter WHERE n < 5
)
SELECT n FROM counter;
```

```
-- n
1
2
3
4
5
```

(`count.sql`) Khởi đầu là hàng `1`. Mỗi vòng lấy hàng vừa có, cộng 1. Khi `n` là 5, điều kiện
`n < 5` sai, vòng đó không sinh hàng nào và việc lặp dừng.

## Đi hết một cây

Lấy "Điện tử" và mọi danh mục bên dưới (`tree.sql`):

```sql
WITH RECURSIVE subtree(id, name, depth, path) AS (
    SELECT id, name, 0, name
    FROM categories
    WHERE id = 1
    UNION ALL
    SELECT categories.id, categories.name, subtree.depth + 1,
           subtree.path || ' > ' || categories.name
    FROM categories
    JOIN subtree ON categories.parent_id = subtree.id
)
SELECT depth, path FROM subtree ORDER BY path;
```

```
-- depth | path
0 | Điện tử
1 | Điện tử > Máy tính
2 | Điện tử > Máy tính > Laptop
1 | Điện tử > Điện thoại
```

| Vòng | Hàng vừa tìm được |
|---|---|
| khởi đầu | Điện tử |
| 1 | Máy tính, Điện thoại (cha là Điện tử) |
| 2 | Laptop (cha là Máy tính) |
| 3 | không có, dừng |

Hai cột `depth` và `path` được tính dần: mỗi vòng cộng thêm 1 và nối thêm tên.

## Cùng làm (We Do): đi ngược lên gốc

Trang sản phẩm cần hiện đường dẫn từ Laptop lên Điện tử. Lần này ta đi từ con lên cha:

```sql
WITH RECURSIVE ancestors(id, name, parent_id, distance) AS (
    SELECT id, name, parent_id, 0
    FROM categories
    WHERE ____
    UNION ALL
    SELECT categories.id, categories.name, categories.parent_id, ____
    FROM categories
    JOIN ancestors ON ____ = ____
)
SELECT distance, name FROM ancestors ORDER BY distance;
```

Gợi ý: ở `tree.sql`, hàng mới có **cha** là hàng vừa tìm được. Ở đây hàng mới **là cha** của hàng
vừa tìm được. Điều kiện `JOIN` đổi thế nào?

Đáp án (`we_do.sql`):

```sql
WITH RECURSIVE ancestors(id, name, parent_id, distance) AS (
    SELECT id, name, parent_id, 0
    FROM categories
    WHERE id = 3
    UNION ALL
    SELECT categories.id, categories.name, categories.parent_id, ancestors.distance + 1
    FROM categories
    JOIN ancestors ON categories.id = ancestors.parent_id
)
SELECT distance, name FROM ancestors ORDER BY distance;
```

```
-- distance | name
0 | Laptop
1 | Máy tính
2 | Điện tử
```

Ở gốc, `parent_id` là `NULL`. So sánh bằng với `NULL` không bao giờ đúng, nên việc lặp tự dừng.

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.sql`: dùng một CTE lọc các lượt bán từ 300 trở lên, rồi đếm số lượt đó của mỗi người.
2. `you_do_2.sql`: sinh mọi ngày từ 2026-02-26 đến 2026-03-02. Gợi ý: `date(day, '+1 day')`.
3. `you_do_3.sql`: với mỗi danh mục gốc, đếm số danh mục trong cây của nó, tính cả gốc.

Kết quả đúng của bài 3:

```
-- root_name | category_count
Điện tử | 4
Sách | 1
```

# Lỗi hay gặp

## 1. Dữ liệu có vòng, truy vấn chạy mãi

Ai đó đặt nhầm cha của "Điện tử" là "Laptop", tạo thành vòng. `misconception_cycle.sql`:

```sql
UPDATE categories SET parent_id = 3 WHERE id = 1;

WITH RECURSIVE subtree(id, name) AS (
    SELECT id, name FROM categories WHERE id = 1
    UNION ALL
    SELECT categories.id, categories.name
    FROM categories
    JOIN subtree ON categories.parent_id = subtree.id
)
SELECT name FROM subtree LIMIT 9;
```

```
-- name
Điện tử
Máy tính
Điện thoại
Laptop
Điện tử
Máy tính
Điện thoại
Laptop
Điện tử
```

Danh mục lặp lại mãi. Không có `LIMIT 9` thì truy vấn không bao giờ kết thúc.

Vì sao: vòng nào cũng tìm được "con" mới, nên điều kiện dừng không bao giờ tới.

Sửa: đổi `UNION ALL` thành `UNION` (`misconception_cycle_fixed.sql`). `UNION` bỏ các hàng đã gặp,
nên vòng thứ hai không còn gì mới:

```
-- name
Điện tử
Máy tính
Điện thoại
Laptop
```

Cách này chỉ hiệu quả khi hàng lặp giống hệt nhau. Có cột `depth` tăng dần thì hàng nào cũng khác,
và bạn phải thêm giới hạn như `WHERE depth < 20`.

## 2. Dùng lại CTE ở câu lệnh sau

```sql
WITH seller_totals AS (
    SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller
)
SELECT COUNT(*) AS sellers FROM seller_totals;

SELECT MAX(total) FROM seller_totals;
```

`broken_scope.sql` chạy được câu đầu và lỗi ở câu sau:

```
-- sellers
3
ERROR: no such table: seller_totals
```

Vì sao: CTE biến mất ngay sau dấu `;` của câu lệnh chứa nó.

Sửa: viết lại `WITH` ở câu thứ hai, hoặc tạo view nếu cần dùng nhiều nơi.

## 3. Viết `WITH` nhiều lần

```sql
WITH a AS (SELECT 1 AS n)
WITH b AS (SELECT 2 AS n)
SELECT a.n, b.n FROM a CROSS JOIN b;
```

```
ERROR: near "WITH": syntax error
```

Vì sao (`broken_missing_comma.sql`): một câu lệnh chỉ có một chữ `WITH`.

Sửa: các CTE cách nhau bằng dấu phẩy: `WITH a AS (...), b AS (...) SELECT ...`.

# Tóm tắt

- CTE là truy vấn con có tên, sống trong đúng một câu lệnh.
- Các bước đọc từ trên xuống, và bước sau dùng được bước trước.
- CTE đệ quy có phần khởi đầu và phần lặp; nó dừng khi một vòng không sinh hàng mới.
- Dùng đệ quy cho cây có độ sâu không biết trước, và để sinh dãy số hay dãy ngày.
- Dữ liệu có vòng thì cần `UNION` hoặc giới hạn độ sâu.

Bài tiếp theo: `023-window-functions`, xếp hạng và cộng dồn mà vẫn giữ từng hàng.
