---
title: "LEFT, RIGHT, FULL JOIN: giữ dòng không có cặp"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/009-inner-join
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/tutorial-join.html  # outer join
  - https://sqlite.org/lang_select.html  # LEFT, RIGHT, FULL JOIN
  - https://sqlite.org/releaselog/3_39_0.html  # SQLite có RIGHT và FULL JOIN từ 3.39.0
  - https://dev.mysql.com/doc/refman/9.7/en/join.html  # MySQL không có FULL JOIN
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng `LEFT JOIN` để giữ mọi dòng của bảng bên trái.
2. Giải thích `NULL` trong kết quả từ đâu ra.
3. Tìm các dòng **không** có cặp bằng `LEFT JOIN ... IS NULL`.
4. Đặt điều kiện đúng chỗ giữa `ON` và `WHERE`.

# Giải thích

Bài 009: khách chưa có đơn biến mất khỏi kết quả. Nhưng câu hỏi "khách nào chưa mua gì?"
lại cần đúng những người đó. **Outer join** giữ lại dòng không tìm được cặp.

## 1. `LEFT JOIN`

`FROM customers LEFT JOIN orders ON ...` giữ **mọi** dòng của `customers` (bảng viết bên
trái). Khách có đơn thì ghép như thường. Khách không có đơn vẫn xuất hiện một lần, các cột
của `orders` được điền `NULL`.

## 2. `NULL` này không có trong bảng

`orders.total` khai báo `NOT NULL`, nhưng kết quả vẫn có `NULL`. Nó nghĩa là "không có dòng
nào để lấy". Nhờ đó tìm được người chưa mua: `WHERE orders.id IS NULL`. Nên kiểm tra trên
khóa chính của bảng bên phải, vì cột này không bao giờ tự nó là `NULL`.

## 3. `RIGHT JOIN` và `FULL JOIN`

- `RIGHT JOIN` giữ mọi dòng của bảng bên phải. Đổi chỗ hai bảng là thành `LEFT JOIN`, nên
  hầu hết mọi người chỉ dùng `LEFT` cho dễ đọc.
- `FULL JOIN` giữ dòng không có cặp của **cả hai** bên. Dùng để đối chiếu hai danh sách.

SQLite có hai loại này từ bản 3.39. MySQL không có `FULL JOIN`.

## 4. `ON` hay `WHERE`?

Với `LEFT JOIN`, chỗ đặt điều kiện làm đổi kết quả:

- Trong `ON`: chọn dòng nào được ghép. Không có cặp thì dòng trái vẫn còn.
- Trong `WHERE`: lọc sau khi ghép. `WHERE orders.total > 0` loại luôn các dòng có `NULL`,
  tức là biến `LEFT JOIN` trở lại thành `INNER JOIN`.

# Ví dụ

Mỗi ví dụ chạy sau `code/setup.sql`: `customers` có Lan (1), Minh (2), Hoa (3); `orders` có
đơn 101 (Lan, 50000), 102 (Minh, 20000), 103 (Lan, 70000), và 104 (40000) với mã khách 9
không tồn tại.

## Ví dụ mẫu (I Do): `demo.sql`

```sql
SELECT c.name, o.id AS order_id, o.total
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
ORDER BY c.id, o.id;

SELECT c.name AS never_ordered
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE o.id IS NULL;
```

```text
-- name | order_id | total
Lan | 101 | 50000
Lan | 103 | 70000
Minh | 102 | 20000
Hoa | NULL | NULL
-- never_ordered
Hoa
```

Lý do của từng quyết định:

- Câu hỏi nói về mọi **khách** nên `customers` đứng bên trái.
- Đơn 104 không hiện: nó ở bên phải và không có khách khớp.
- Câu thứ hai là câu đầu thêm một dòng lọc. Đọc là: ghép hết, rồi giữ người không ghép được
  với ai.

## Cùng làm (We Do): đối chiếu hai bên

Yêu cầu: tìm mọi chỗ lệch giữa hai bảng: khách không có đơn **và** đơn không có khách.

```sql
SELECT c.name, o.id AS order_id
FROM customers AS c
____ JOIN orders AS o ON o.customer_id = c.id
WHERE ____ OR ____
ORDER BY o.id;
```

Gợi ý: lệch bên nào thì khóa chính bên kia là `NULL`.

Đáp án (`we_do.sql`):

```sql
SELECT c.name, o.id AS order_id
FROM customers AS c
FULL JOIN orders AS o ON o.customer_id = c.id
WHERE c.id IS NULL OR o.id IS NULL
ORDER BY o.id;
```

```text
-- name | order_id
Hoa | NULL
NULL | 104
```

Dòng thứ hai là dữ liệu hỏng: đơn trỏ tới khách không tồn tại. Bài 012 dạy cách chặn từ đầu.
Trong SQLite, `NULL` xếp trước số khi sắp tăng dần; PostgreSQL xếp sau.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in mã mọi đơn kèm tên khách, đơn không có khách thì hiện `NULL`,
   theo mã đơn. Kết quả: `101 | Lan`, `102 | Minh`, `103 | Lan`, `104 | NULL`.
2. **`you_do_2.sql`** — như bài 1 nhưng thay `NULL` bằng `Khách lạ`. Gợi ý:
   `COALESCE(a, b)` trả về `a` nếu khác `NULL`, ngược lại trả về `b`.
3. **`you_do_3.sql`** — in mọi khách kèm mã đơn từ 60000 trở lên; ai không có đơn như vậy
   vẫn hiện. Kết quả: `Lan | 103`, `Minh | NULL`, `Hoa | NULL`.

# Lỗi hay gặp

## 1. Lọc bảng bên phải trong `WHERE`

Đoạn này không báo lỗi mà làm mất khách (`misconception_where_filter.sql`):

```sql
SELECT c.name, o.id AS order_id
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE o.total >= 60000;
```

```text
-- name | order_id
Lan | 103
```

Vì sao: với Hoa, `o.total` là `NULL`, so sánh không đúng nên bị loại. Minh cũng mất vì đơn
của Minh nhỏ hơn. Cách sửa: chuyển vào điều kiện nối,
`ON o.customer_id = c.id AND o.total >= 60000`.

## 2. Đếm bằng `COUNT(*)` sau `LEFT JOIN`

Đoạn này cho Hoa 1 đơn dù chưa mua gì (`misconception_count_star.sql`):

```sql
SELECT c.name, COUNT(*) AS wrong, COUNT(o.id) AS correct
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE c.name = 'Hoa'
GROUP BY c.id;
```

```text
-- name | wrong | correct
Hoa | 1 | 0
```

Vì sao: `COUNT(*)` đếm dòng, và Hoa có một dòng toàn `NULL`. `COUNT(o.id)` chỉ đếm giá trị
khác `NULL`. `GROUP BY` là nội dung bài sau.

## 3. Đặt nhầm bảng bên trái

Đoạn này mất Hoa dù đã dùng `LEFT JOIN` (`misconception_wrong_side.sql`):

```sql
SELECT c.name, o.id AS order_id
FROM orders AS o
LEFT JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.id;
```

```text
-- name | order_id
Lan | 101
Minh | 102
Lan | 103
NULL | 104
```

Vì sao: `LEFT` giữ bảng viết trước, ở đây là `orders`. Cách sửa: bảng nào phải xuất hiện
đầy đủ thì viết ở `FROM`.

# Tóm tắt

- `LEFT JOIN` giữ mọi dòng của bảng ở `FROM`; phần không có cặp là `NULL`.
- Tìm dòng không có cặp: `LEFT JOIN` rồi `WHERE bảng_phải.id IS NULL`.
- `FULL JOIN` giữ cả hai bên; MySQL không có.
- Điều kiện của bảng bên phải đặt trong `ON`, đặt trong `WHERE` thì mất dòng.

Bài tiếp theo: `011-group-by-aggregate` — đếm và cộng theo nhóm.
