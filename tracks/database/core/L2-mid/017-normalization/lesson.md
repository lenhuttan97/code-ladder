---
title: "Chuẩn hóa: mỗi sự thật chỉ lưu một chỗ"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/016-schema-design
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/database-normalization-1nf-2nf-3nf-table-examples/
  - https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description  # 1NF, 2NF, 3NF
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chỉ ra lỗi cập nhật, lỗi thêm và lỗi xóa trong một bảng lưu trùng thông tin.
2. Kiểm tra một bảng theo 1NF, 2NF, 3NF và nói rõ cột nào vi phạm.
3. Tách bảng vi phạm thành các bảng đạt 3NF.
4. Giải thích khi nào chấp nhận phi chuẩn hóa và cái giá phải trả.

# Giải thích

Bài 016 đi từ yêu cầu đến bảng. Bài này đi chiều ngược lại: có sẵn một bảng, thường là
bảng bê nguyên từ Excel, và cần biết nó có vấn đề gì.

## Vấn đề: một sự thật nằm ở nhiều hàng

Bảng `sales` ghi mọi thứ của một lần bán vào một hàng (`flat.sql`):

```sql
CREATE TABLE sales (
    order_id INTEGER,
    customer_name TEXT,
    customer_phone TEXT,
    product_name TEXT,
    category TEXT,
    shelf TEXT,
    quantity INTEGER
);
INSERT INTO sales VALUES
    (1, 'Lan',  '0901', 'Bút bi', 'Văn phòng phẩm', 'Kệ A', 3),
    (1, 'Lan',  '0901', 'Vở',     'Văn phòng phẩm', 'Kệ A', 5),
    (2, 'Minh', '0902', 'Bút bi', 'Văn phòng phẩm', 'Kệ A', 1),
    (3, 'Lan',  '0901', 'Bóng',   'Thể thao',       'Kệ B', 1);

UPDATE sales SET customer_phone = '0999' WHERE order_id = 1;

SELECT DISTINCT customer_name, customer_phone FROM sales WHERE customer_name = 'Lan';
```

Hai lệnh cuối đổi số điện thoại của Lan theo đơn 1, rồi hỏi lại số của Lan:

```
-- customer_name | customer_phone
Lan | 0999
Lan | 0901
```

Lan có hai số điện thoại, vì đơn 3 vẫn giữ số cũ. Bảng không biết số nào đúng. Ba loại
lỗi (anomaly) thường gặp ở bảng kiểu này:

- **Lỗi cập nhật**: sửa một hàng, quên hàng khác, như trên.
- **Lỗi thêm**: muốn thêm nhóm hàng "Đồ chơi" ở kệ C mà chưa bán món nào thì không có
  hàng nào để ghi.
- **Lỗi xóa**: xóa đơn duy nhất của nhóm "Thể thao" là mất luôn thông tin kệ B.

**Chuẩn hóa** (normalization) là tách bảng để mỗi sự thật chỉ nằm ở một chỗ.

## Công cụ duy nhất cần nhớ: "biết A thì suy ra B"

Nếu biết `customer_name` là suy ra đúng một `customer_phone`, ta nói `customer_phone`
**phụ thuộc** vào `customer_name`, viết `customer_name → customer_phone`. (Ví dụ này giả sử
tên khách không trùng; lược đồ đã sửa bên dưới dùng `id`.) Ba dạng chuẩn đều là câu hỏi về
các mũi tên này.

## 1NF: mỗi ô một giá trị

Không có danh sách trong ô (`'0901, 0911'`), không có nhóm cột lặp (`phone1`, `phone2`), và
mỗi hàng nhận diện được bằng một khóa. Bảng `sales` đạt 1NF với khóa ghép
`(order_id, product_name)`.

## 2NF: phụ thuộc vào cả khóa, không phải một phần

Chỉ cần xét khi khóa gồm nhiều cột. Trong `sales`:

- `order_id → customer_name, customer_phone`: chỉ cần một nửa khóa. Vi phạm.
- `product_name → category, shelf`: chỉ cần nửa còn lại. Vi phạm.
- `(order_id, product_name) → quantity`: cần cả hai. Đạt.

Cách sửa: mỗi nửa khóa cùng các cột phụ thuộc vào nó thành một bảng riêng.

## 3NF: không đi vòng qua cột khác

Sau bước trên, ta có `products (name, category, shelf)`. Nhưng `name → category → shelf`:
kệ phụ thuộc vào nhóm hàng, không trực tiếp vào sản phẩm. Đó là **phụ thuộc bắc cầu**, và nó
vi phạm 3NF. Cách sửa: tách `categories (name, shelf)`.

Bảng `orders` cũng vậy: `order_id → customer_name → customer_phone`, nên tách `customers`.

# Ví dụ

## Ví dụ mẫu (I Do): tách `sales` thành 5 bảng

Lược đồ mới và cùng phép đổi số điện thoại (`normalized.sql`):

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL
);
CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    shelf TEXT NOT NULL
);
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL REFERENCES categories (id)
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id)
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product_id)
);

INSERT INTO customers VALUES (1, 'Lan', '0901'), (2, 'Minh', '0902');
INSERT INTO categories VALUES (1, 'Văn phòng phẩm', 'Kệ A'), (2, 'Thể thao', 'Kệ B');
INSERT INTO products VALUES (1, 'Bút bi', 1), (2, 'Vở', 1), (3, 'Bóng', 2);
INSERT INTO orders VALUES (1, 1), (2, 2), (3, 1);
INSERT INTO order_items VALUES (1, 1, 3), (1, 2, 5), (2, 1, 1), (3, 3, 1);

UPDATE customers SET phone = '0999' WHERE id = 1;

SELECT orders.id AS order_id, customers.name, customers.phone,
       products.name AS product, categories.shelf, order_items.quantity
FROM order_items
JOIN orders ON orders.id = order_items.order_id
JOIN customers ON customers.id = orders.customer_id
JOIN products ON products.id = order_items.product_id
JOIN categories ON categories.id = products.category_id
ORDER BY orders.id, products.id;
```

Đi từ mũi tên đến bảng:

| Phụ thuộc | Bảng |
|---|---|
| khách → tên, điện thoại | `customers` |
| nhóm hàng → kệ | `categories` |
| sản phẩm → tên, nhóm | `products` |
| đơn → khách | `orders` |
| (đơn, sản phẩm) → số lượng | `order_items` |

```
-- order_id | name | phone | product | shelf | quantity
1 | Lan | 0999 | Bút bi | Kệ A | 3
1 | Lan | 0999 | Vở | Kệ A | 5
2 | Minh | 0902 | Bút bi | Kệ A | 1
3 | Lan | 0999 | Bóng | Kệ B | 1
```

Lệnh `UPDATE` chỉ sửa **một hàng** trong `customers`, và cả ba dòng của Lan đều có số mới.
`JOIN` dựng lại đúng bảng phẳng ban đầu, nên việc tách không làm mất thông tin.

## Cùng làm (We Do): nhân viên và phòng ban

Bảng ban đầu là `employees (id, name, department, floor)`, trong đó cả phòng ban ngồi chung
một tầng.

1. Viết các mũi tên phụ thuộc: `id → ____`, `department → ____`.
2. Khóa chỉ có một cột nên bảng tự đạt ____NF. Nó vi phạm ____NF vì ____.
3. Điền lược đồ mới:

```sql
CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    ____
);
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    ____
);
```

Gợi ý: hỏi "khi phòng Kỹ thuật chuyển tầng, tôi muốn sửa mấy hàng?".

Đáp án: `id → name, department`; `department → floor`. Bảng đạt 2NF nhưng vi phạm 3NF vì
`floor` phụ thuộc vào `id` qua `department`. Lược đồ mới và phép thử chuyển tầng (`we_do.sql`):

```sql
CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    floor INTEGER NOT NULL
);
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER NOT NULL REFERENCES departments (id)
);
INSERT INTO departments VALUES (1, 'Kế toán', 2), (2, 'Kỹ thuật', 3);
INSERT INTO employees VALUES (1, 'An', 1), (2, 'Bình', 2), (3, 'Chi', 2);

UPDATE departments SET floor = 5 WHERE name = 'Kỹ thuật';

SELECT employees.name, departments.name AS department, departments.floor
FROM employees
JOIN departments ON departments.id = employees.department_id
ORDER BY employees.id;
```

```
-- name | department | floor
An | Kế toán | 2
Bình | Kỹ thuật | 5
Chi | Kỹ thuật | 5
```

## Tự làm (You Do)

Với mỗi bài: viết mũi tên phụ thuộc, nói dạng chuẩn bị vi phạm, rồi tách bảng. Lời giải nằm
trong `code/`.

1. `you_do_1.sql`: `contacts (id, name, phones)` với `phones` là `'0901, 0911'`. Sau khi
   tách, tìm người có số `0911`.
2. `you_do_2.sql`: `scores (student_id, course_id, student_name, course_title, score)`, khóa
   là `(student_id, course_id)`.
3. Không cần code: bảng `invoices (id, customer_id, customer_city, city_zip)` có những phụ
   thuộc bắc cầu nào?

Kết quả đúng của bài 2:

```
-- name | title | score
Lan | SQL | 9.0
Lan | Git | 8.0
Minh | SQL | 7.5
```

Đáp án bài 3: `id → customer_id → customer_city` và `customer_city → city_zip` (nếu mỗi
thành phố chỉ có một mã). Thành phố thuộc bảng khách hàng, mã bưu chính thuộc bảng thành phố.

## Khi nào chấp nhận phi chuẩn hóa

**Phi chuẩn hóa** (denormalization) là cố ý lưu trùng để đọc nhanh hơn, ví dụ lưu sẵn
`posts.comment_count` thay vì đếm mỗi lần mở trang. Cái giá là mọi chỗ ghi bình luận đều
phải cập nhật con số đó, và sai một chỗ là số liệu lệch.

Thứ tự nên làm: chuẩn hóa trước, đo, thêm index (bài 018), và chỉ phi chuẩn hóa khi vẫn chậm.

# Lỗi hay gặp

## 1. Tưởng `order_items.unit_price` là dữ liệu trùng

`price_history.sql` tăng giá vở từ 10000 lên 12000 **sau khi** đã bán, rồi tính lại đơn cũ
theo hai cách:

```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL,
    unit_price INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id)
);
INSERT INTO products VALUES (1, 'Vở', 10000);
INSERT INTO order_items VALUES (1, 1, 5, 10000);

UPDATE products SET price = 12000 WHERE id = 1;

SELECT order_items.quantity * products.price AS total_from_products,
       order_items.quantity * order_items.unit_price AS total_from_order
FROM order_items
JOIN products ON products.id = order_items.product_id;
```

```
-- total_from_products | total_from_order
60000 | 50000
```

Lấy giá từ `products` làm hóa đơn cũ tăng từ 50000 lên 60000.

Vì sao: "giá hiện tại của vở" và "giá lúc bán" là hai sự thật khác nhau, chỉ tình cờ bằng
nhau vào lúc bán.

Sửa: giữ `unit_price` trong `order_items`. Đây không phải phi chuẩn hóa.

## 2. Xóa một đơn, mất luôn thông tin nhóm hàng

`misconception_delete.sql` xóa đơn 3 trong bảng phẳng:

```sql
CREATE TABLE sales (order_id INTEGER, product_name TEXT, category TEXT, shelf TEXT);
INSERT INTO sales VALUES (2, 'Bút bi', 'Văn phòng phẩm', 'Kệ A'), (3, 'Bóng', 'Thể thao', 'Kệ B');

DELETE FROM sales WHERE order_id = 3;

SELECT COUNT(*) AS sports_rows FROM sales WHERE category = 'Thể thao';
```

```
-- sports_rows
0
```

Không còn hàng nào cho biết nhóm "Thể thao" nằm ở kệ B.

Vì sao: thông tin nhóm hàng chỉ tồn tại nhờ có đơn hàng.

Sửa: đưa nó vào bảng `categories`, độc lập với đơn hàng.

## 3. Đánh số cột để né 1NF

`phone1`, `phone2`, `phone3` không có danh sách trong ô nhưng vẫn là nhóm lặp. Tìm một số
điện thoại phải viết ba điều kiện `OR`, và người có số thứ tư thì không có chỗ ghi. Cách sửa
giống bài 1 phần Tự làm: bảng `contact_phones`, mỗi số một hàng.

# Tóm tắt

- Lưu trùng gây lỗi cập nhật, lỗi thêm và lỗi xóa.
- 1NF: mỗi ô một giá trị, không có nhóm cột lặp.
- 2NF: cột ngoài khóa phụ thuộc vào cả khóa ghép.
- 3NF: cột ngoài khóa không phụ thuộc vào khóa qua một cột khác.
- Giá trị tại một thời điểm, như giá lúc bán, là sự thật riêng và cần lưu riêng.
- Phi chuẩn hóa là đánh đổi có chủ đích, làm sau khi đã đo.

Bài tiếp theo: `018-indexes-basics`, cách tìm nhanh trong bảng lớn mà không cần lưu trùng.
