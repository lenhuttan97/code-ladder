---
title: "GROUP BY và hàm tổng hợp"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/010-outer-joins
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_aggfunc.html  # COUNT, SUM, AVG, MIN, MAX và NULL
  - https://sqlite.org/lang_select.html  # GROUP BY, HAVING, cột trần
  - https://www.postgresql.org/docs/current/tutorial-agg.html  # WHERE lọc trước, HAVING lọc sau
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tính số lượng, tổng, trung bình, lớn nhất, nhỏ nhất của nhiều dòng.
2. Tính theo từng nhóm bằng `GROUP BY`.
3. Lọc nhóm bằng `HAVING` và phân biệt với `WHERE`.
4. Giải thích các hàm tổng hợp xử lý `NULL` thế nào.

# Giải thích

Tới giờ kết quả luôn là từng dòng của bảng. Quản lý thì hỏi: doanh thu mỗi thành phố bao
nhiêu, khách nào mua nhiều nhất? Câu trả lời phải gộp nhiều dòng thành một con số.

## 1. Hàm tổng hợp

| Hàm | Trả về |
|---|---|
| `COUNT(*)` | số dòng |
| `COUNT(cột)` | số giá trị khác `NULL` |
| `COUNT(DISTINCT cột)` | số giá trị khác nhau |
| `SUM`, `AVG` | tổng, trung bình |
| `MIN`, `MAX` | nhỏ nhất, lớn nhất |

Không có `GROUP BY` thì cả bảng là một nhóm, kết quả luôn đúng một dòng.

## 2. `GROUP BY`

`GROUP BY city` xếp các dòng cùng `city` vào một nhóm rồi tính hàm trên từng nhóm. Mỗi nhóm
ra **một** dòng. Vì vậy trong `SELECT` chỉ nên có cột đứng trong `GROUP BY` và các hàm tổng
hợp. Cột khác thì trong một nhóm có nhiều giá trị, không biết lấy cái nào.

## 3. `WHERE` lọc dòng, `HAVING` lọc nhóm

Thứ tự xử lý: `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY`. Khi `WHERE`
chạy thì chưa có nhóm nào, nên `WHERE COUNT(*) > 1` không hợp lệ. Điều kiện trên kết quả gộp
đặt ở `HAVING`.

## 4. `NULL` bị bỏ qua

`SUM`, `AVG`, `COUNT(cột)` bỏ qua `NULL`. Điểm 8, `NULL`, 6 thì `AVG` là 7 (chia cho 2),
không phải 4,67. `SUM` của không dòng nào là `NULL`, còn `COUNT` là 0.

# Ví dụ

Mỗi ví dụ chạy sau `code/setup.sql`:

| id | customer | city | total | rating |
|---|---|---|---|---|
| 1 | Lan | Huế | 50000 | 5 |
| 2 | Minh | Vinh | 20000 | NULL |
| 3 | Lan | Huế | 70000 | 4 |
| 4 | Hoa | Huế | 30000 | NULL |
| 5 | Minh | Vinh | 10000 | 3 |

## Ví dụ mẫu (I Do): `demo.sql`

```sql
SELECT COUNT(*) AS orders, SUM(total) AS revenue, AVG(rating) AS avg_rating
FROM orders;

SELECT city, COUNT(*) AS orders, SUM(total) AS revenue
FROM orders
GROUP BY city
ORDER BY revenue DESC;

SELECT customer, SUM(total) AS spent
FROM orders
WHERE total >= 20000
GROUP BY customer
HAVING SUM(total) > 25000
ORDER BY spent DESC;
```

```text
-- orders | revenue | avg_rating
5 | 180000 | 4.0
-- city | orders | revenue
Huế | 3 | 150000
Vinh | 2 | 30000
-- customer | spent
Lan | 120000
Hoa | 30000
```

Lý do của từng quyết định:

- `AVG(rating)` là (5 + 4 + 3) / 3 = 4.0: hai đơn chưa đánh giá không bị tính là 0 điểm.
- "Mỗi thành phố" trong câu hỏi trở thành `GROUP BY city`. Từ "mỗi" hay "theo từng" gần như
  luôn dẫn tới `GROUP BY`.
- Câu cuối: `WHERE` bỏ đơn 10000 của Minh **trước** khi cộng, nên Minh chỉ còn 20000 và bị
  `HAVING` loại.
- `ORDER BY spent` dùng được bí danh vì bước này chạy sau `SELECT`.

## Cùng làm (We Do): kết hợp với `LEFT JOIN`

Yêu cầu: bảng `customers` có thêm Tú chưa mua gì. In mọi khách, số đơn và tổng tiền; người
chưa mua có số đơn 0 và tổng 0.

```sql
SELECT c.name, COUNT(____) AS orders, COALESCE(____, 0) AS spent
FROM customers AS c
____ JOIN orders AS o ON o.customer = c.name
GROUP BY ____
ORDER BY spent DESC, c.name;
```

Gợi ý: nhớ lỗi số 2 của bài 010 khi chọn thứ để đếm.

Đáp án (`we_do.sql`):

```sql
SELECT c.name, COUNT(o.id) AS orders, COALESCE(SUM(o.total), 0) AS spent
FROM customers AS c
LEFT JOIN orders AS o ON o.customer = c.name
GROUP BY c.name
ORDER BY spent DESC, c.name;
```

```text
-- name | orders | spent
Lan | 2 | 120000
Hoa | 1 | 30000
Minh | 2 | 30000
Tú | 0 | 0
```

Thiếu `COALESCE`, Tú có `spent` là `NULL` vì không có gì để cộng.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in đơn lớn nhất và nhỏ nhất của mỗi thành phố, theo tên thành phố.
   Kết quả: `Huế | 70000 | 30000`, `Vinh | 20000 | 10000`.
2. **`you_do_2.sql`** — đếm số khách khác nhau ở mỗi thành phố. Kết quả: `Huế | 2`,
   `Vinh | 1`.
3. **`you_do_3.sql`** — in các khách có từ 2 đơn trở lên. Kết quả: `Lan`, `Minh`.
4. **`you_do_4.sql`** — in số đơn đã đánh giá và chưa đánh giá trong một dòng. Kết quả:
   `3 | 2`. Gợi ý: hai cách dùng `COUNT` khác nhau.

# Lỗi hay gặp

## 1. Dùng hàm tổng hợp trong `WHERE`

Sai (`broken_where_aggregate.sql`):

```sql
SELECT customer FROM orders WHERE COUNT(*) > 1 GROUP BY customer;
```

```text
ERROR: misuse of aggregate: COUNT()
```

Vì sao: `WHERE` xét từng dòng, lúc đó chưa có nhóm. Cách sửa:
`GROUP BY customer HAVING COUNT(*) > 1`.

## 2. Chọn cột không nằm trong `GROUP BY`

Đoạn này chạy trong SQLite nhưng kết quả gây hiểu nhầm (`misconception_bare_column.sql`):

```sql
SELECT city, customer, SUM(total) AS revenue
FROM orders
GROUP BY city
ORDER BY city;
```

```text
-- city | customer | revenue
Huế | Lan | 150000
Vinh | Minh | 30000
```

Vì sao: nhìn như Lan mua 150000, thật ra đó là tổng của Lan và Hoa. SQLite lấy `customer` từ
một dòng tùy ý trong nhóm; PostgreSQL và MySQL (cài đặt mặc định) báo lỗi. Cách sửa: bỏ
`customer`, hoặc thêm nó vào `GROUP BY`.

## 3. Nghĩ `AVG` tính `NULL` là 0

Đoạn này cho thấy khác biệt (`misconception_avg_null.sql`):

```sql
SELECT AVG(rating) AS skip_null, AVG(COALESCE(rating, 0)) AS null_as_zero FROM orders;
```

```text
-- skip_null | null_as_zero
4.0 | 2.4
```

Vì sao: `AVG` bỏ qua `NULL`. Cả hai con số đều có thể đúng, tùy câu hỏi: "chưa đánh giá" không
phải 0 điểm, nhưng "không nộp bài" thì có thể là 0. Cách sửa: quyết định ý nghĩa của `NULL`
trước, cần tính là 0 thì dùng `COALESCE`.

# Tóm tắt

- `COUNT`, `SUM`, `AVG`, `MIN`, `MAX` gộp nhiều dòng thành một giá trị và bỏ qua `NULL`
  (trừ `COUNT(*)`).
- `GROUP BY` cho mỗi nhóm một dòng; `SELECT` chỉ chứa cột nhóm và hàm tổng hợp.
- `WHERE` lọc dòng trước khi gộp, `HAVING` lọc nhóm sau khi gộp.
- Sau `LEFT JOIN`, đếm bằng `COUNT(b.id)` và bọc `SUM` trong `COALESCE(..., 0)`.

Bài tiếp theo: `012-constraints` — để cơ sở dữ liệu tự chặn dữ liệu sai.
