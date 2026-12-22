---
title: "INNER JOIN: ghép hai bảng theo khóa"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/008-update-delete
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_select.html  # mệnh đề FROM, JOIN ... ON
  - https://www.postgresql.org/docs/current/tutorial-join.html  # cách đọc phép ghép
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao dữ liệu được tách ra nhiều bảng và nối bằng khóa.
2. Viết `JOIN ... ON` để lấy cột từ hai bảng.
3. Kết hợp `JOIN` với `WHERE`, `ORDER BY` và bí danh bảng.
4. Đoán được số dòng kết quả và nhận ra khi điều kiện nối sai.

# Giải thích

Tới giờ mỗi truy vấn chỉ đọc một bảng. Giả sử lưu đơn hàng kèm luôn tên và số điện thoại
khách: khách có 20 đơn thì số điện thoại chép 20 lần, đổi số phải sửa 20 chỗ. Vì vậy khách
nằm ở bảng `customers`, đơn nằm ở `orders`, và mỗi đơn chỉ ghi mã khách.

## 1. Khóa nối hai bảng

`orders.customer_id` chứa giá trị của `customers.id`. Cột trỏ sang khóa chính của bảng
khác như vậy gọi là **khóa ngoại** (foreign key). Bài 012 dạy cách bắt cơ sở dữ liệu kiểm
tra nó.

## 2. `JOIN ... ON`

```sql
SELECT customers.name, orders.total
FROM orders
JOIN customers ON customers.id = orders.customer_id;
```

Hình dung: lấy từng dòng của `orders`, tìm trong `customers` các dòng làm điều kiện `ON`
đúng, và dán hai dòng lại thành một. `JOIN` viết tắt của `INNER JOIN`.

## 3. Chỉ giữ dòng có cặp

Khách chưa có đơn nào không xuất hiện. Đơn không có khách khớp cũng vậy. Đó là ý nghĩa của
chữ INNER. Khách có ba đơn thì xuất hiện **ba lần**, mỗi đơn một dòng.

## 4. Tên cột và bí danh

Hai bảng đều có cột `id`, nên phải ghi `orders.id` hay `customers.id`. Để đỡ dài, đặt bí
danh: `FROM orders AS o JOIN customers AS c ON c.id = o.customer_id`. Ghi tên bảng trước
mọi cột kể cả khi không trùng, người đọc biết ngay cột từ đâu ra.

# Ví dụ

Mỗi ví dụ chạy sau `code/setup.sql`. Bảng `customers`:

| id | name | city |
|---|---|---|
| 1 | Lan | Huế |
| 2 | Minh | Vinh |
| 3 | Hoa | Huế |

Bảng `orders`:

| id | customer_id | total | ordered_on |
|---|---|---|---|
| 101 | 1 | 50000 | 2026-03-01 |
| 102 | 2 | 20000 | 2026-03-02 |
| 103 | 1 | 70000 | 2026-03-05 |

## Ví dụ mẫu (I Do): `demo.sql`

Câu hỏi: mỗi đơn là của ai, đơn lớn xếp trước? Và các đơn của khách ở Huế?

```sql
SELECT o.id AS order_id, c.name, o.total
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.total DESC;

SELECT c.name, o.ordered_on
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
WHERE c.city = 'Huế'
ORDER BY o.ordered_on;
```

```text
-- order_id | name | total
103 | Lan | 70000
101 | Lan | 50000
102 | Minh | 20000
-- name | ordered_on
Lan | 2026-03-01
Lan | 2026-03-05
```

Lý do của từng quyết định:

- Câu hỏi là "mỗi **đơn**" nên bắt đầu từ `orders`, rồi nối thêm thông tin khách.
- `ON` ghi hai cột khớp nhau: khóa chính một bên, khóa ngoại một bên.
- Kết quả có 3 dòng, bằng số đơn: mỗi đơn có đúng một khách. Nhiều hơn 3 là dấu hiệu điều
  kiện nối sai.
- Hoa ở Huế nhưng không có trong kết quả thứ hai, vì chưa có đơn.
- `ON` nói hai bảng nối với nhau thế nào; `WHERE` lọc kết quả sau khi nối.

## Cùng làm (We Do): thêm bảng thứ ba

Yêu cầu: bảng `order_items (order_id, product, quantity)` ghi món trong từng đơn. In tên
khách, món, số lượng cho mọi món mua từ 2 cái trở lên.

```sql
SELECT c.name, i.product, i.quantity
FROM order_items AS i
JOIN orders AS o ON ____
JOIN ____ AS c ON c.id = ____
WHERE ____
ORDER BY c.name, i.product;
```

Gợi ý: `order_items` không có mã khách. Phải đi qua bảng nào để tới `customers`?

Đáp án (`we_do.sql`):

```sql
SELECT c.name, i.product, i.quantity
FROM order_items AS i
JOIN orders AS o ON o.id = i.order_id
JOIN customers AS c ON c.id = o.customer_id
WHERE i.quantity >= 2
ORDER BY c.name, i.product;
```

```text
-- name | product | quantity
Lan | Bút | 4
Minh | Vở | 2
```

Mỗi `JOIN` có `ON` riêng của nó. `orders` không có cột nào trong `SELECT` nhưng vẫn cần làm
cầu nối.

## Tự làm (You Do)

1. **`you_do_1.sql`** — in `id` đơn và thành phố của khách, theo `id` đơn. Kết quả:
   `101 | Huế`, `102 | Vinh`, `103 | Huế`.
2. **`you_do_2.sql`** — in tên khách và tổng tiền của các đơn trên 40000, đơn mới nhất
   trước. Kết quả: `Lan | 70000`, `Lan | 50000`.
3. **`you_do_3.sql`** — in các món khách `Lan` đã mua, mỗi món một dòng, theo tên món. Dữ
   liệu: đơn 101 có 4 Bút, đơn 103 có 1 Cặp. Kết quả: `Bút`, `Cặp`.

# Lỗi hay gặp

## 1. Cột trùng tên mà không ghi bảng

Sai (`broken_ambiguous.sql`):

```sql
SELECT id, name FROM orders JOIN customers ON customers.id = orders.customer_id;
```

```text
ERROR: ambiguous column name: id
```

Vì sao: cả hai bảng có `id`, cơ sở dữ liệu không đoán thay bạn. Cách sửa:
`SELECT orders.id, customers.name`.

## 2. Quên `ON`

Đoạn này không báo lỗi trong SQLite mà cho quá nhiều dòng (`misconception_no_on.sql`):

```sql
SELECT COUNT(*) AS total FROM orders JOIN customers;
```

```text
-- total
9
```

Vì sao: không có điều kiện thì mỗi đơn ghép với **mọi** khách: 3 × 3 = 9. PostgreSQL bắt
buộc có `ON` nên báo lỗi cú pháp. Cách sửa: thêm `ON`. Thấy số dòng bằng tích của hai bảng
thì nghĩ ngay tới lỗi này.

## 3. Nối nhầm cột

Đoạn này không báo lỗi mà ghép sai người (`misconception_wrong_key.sql`):

```sql
SELECT orders.id, customers.name
FROM orders
JOIN customers ON customers.id = orders.id - 100
ORDER BY orders.id;
```

```text
-- id | name
101 | Lan
102 | Minh
103 | Hoa
```

Vì sao: `customers.id` được so với mã đơn thay vì mã khách. Kết quả trông hợp lý nhưng đơn
103 là của Lan. Cách sửa: nối khóa chính với đúng khóa ngoại trỏ tới nó
(`orders.customer_id`), và thử lại bằng một dòng đã biết đáp án.

# Tóm tắt

- Tách bảng để mỗi thông tin chỉ lưu một chỗ; khóa ngoại nối chúng lại.
- `FROM a JOIN b ON b.id = a.b_id`; nối thêm bảng thì thêm `JOIN ... ON ...`.
- Chỉ giữ dòng có cặp; một khách nhiều đơn thì lặp lại nhiều dòng.
- Ghi rõ bảng cho từng cột, và kiểm tra số dòng có hợp lý không.

Bài tiếp theo: `010-outer-joins` — giữ cả những dòng không có cặp.
