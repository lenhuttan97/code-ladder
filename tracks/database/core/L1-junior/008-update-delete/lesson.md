---
title: "UPDATE và DELETE: sửa, xóa đúng dòng"
track: database/core
level: L1
prereqs:
  - tracks/database/core/L1-junior/007-insert
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_update.html  # UPDATE ... SET ... WHERE
  - https://sqlite.org/lang_delete.html  # DELETE ... WHERE
  - https://sqlite.org/lang_transaction.html  # BEGIN, ROLLBACK
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Sửa một hay nhiều cột của đúng những dòng cần sửa.
2. Xóa dòng theo điều kiện.
3. Làm theo ba bước an toàn: xem trước, thay đổi, kiểm tra số dòng.
4. Lấy lại dữ liệu bằng `ROLLBACK` khi phát hiện sửa nhầm.

# Giải thích

Bài 007 thêm dòng mới. Giá thay đổi, đơn bị hủy thì phải sửa hoặc xóa dòng đang có. Đây
là hai lệnh dễ gây tai nạn nhất trong SQL, vì thiếu một mệnh đề là ảnh hưởng cả bảng.

## 1. `UPDATE`

```sql
UPDATE products SET price = 6000, stock = 50 WHERE id = 1;
```

`SET` ghi các cột cần đổi, cách nhau bởi dấu phẩy. `WHERE` chọn dòng, viết giống hệt trong
`SELECT` (bài 004). Vế phải đọc được giá trị cũ: `SET price = price + 1000`.

## 2. `DELETE`

```sql
DELETE FROM products WHERE stock = 0;
```

Xóa cả dòng, không xóa từng ô. Muốn bỏ giá trị của một ô thì dùng
`UPDATE ... SET cột = NULL`.

## 3. Thiếu `WHERE` là áp dụng cho cả bảng

`DELETE FROM products;` hợp lệ và xóa sạch, không hỏi lại. Quy trình nên thành thói quen:

1. Viết `SELECT` với đúng `WHERE` đó, xem các dòng có phải thứ mình muốn không.
2. Đổi `SELECT ...` thành `UPDATE` hoặc `DELETE`, giữ nguyên `WHERE`.
3. Đếm lại số dòng bị ảnh hưởng.

Khi sửa một dòng cụ thể, lọc theo `id`. Tên có thể trùng, `id` thì không.

## 4. Nút hoàn tác: `BEGIN` và `ROLLBACK`

`BEGIN` mở một **transaction**: các thay đổi sau đó là tạm. `COMMIT` ghi hẳn, `ROLLBACK`
bỏ hết. Sau `COMMIT` thì không lấy lại được bằng cách này nữa, chỉ còn bản sao lưu. Bài 019
học kỹ về transaction.

# Ví dụ

Mỗi ví dụ chạy sau `code/setup.sql`, gồm bảng `products (id, name, price, stock)` với bốn
dòng: Bút 5000 tồn 100, Vở 12000 tồn 0, Thước 8000 tồn 20, Vở 15000 tồn 7.

## Ví dụ mẫu (I Do): `demo.sql`

Tăng giá quyển vở loại 15000 thêm 1000, rồi bỏ các món hết hàng.

```sql
SELECT id, name, price FROM products WHERE name = 'Vở';
UPDATE products SET price = price + 1000 WHERE id = 4;
SELECT id, name, price FROM products WHERE id = 4;

SELECT id, name FROM products WHERE stock = 0;
DELETE FROM products WHERE stock = 0;
SELECT COUNT(*) AS remaining FROM products;
```

```text
-- id | name | price
2 | Vở | 12000
4 | Vở | 15000
-- id | name | price
4 | Vở | 16000
-- id | name
2 | Vở
-- remaining
3
```

Lý do của từng quyết định:

- Câu `SELECT` đầu cho thấy có **hai** dòng tên Vở. Nếu `UPDATE ... WHERE name = 'Vở'` thì
  cả hai cùng tăng giá. Vì vậy đổi sang `WHERE id = 4`.
- `price + 1000` tính từ giá trị đang có. Đọc giá ra, tự cộng rồi ghi `16000` thì có thể
  đè lên thay đổi của người khác vừa thực hiện.
- Trước `DELETE` là một `SELECT` có cùng `WHERE`: thấy đúng một dòng mới xóa.

## Cùng làm (We Do): lỡ tay và hoàn tác

Yêu cầu: định giảm giá Bút còn 4500 nhưng quên `WHERE`. Hoàn tác, rồi làm lại cho đúng.

```sql
____;
UPDATE products SET price = 4500;
SELECT COUNT(*) AS changed FROM products WHERE price = 4500;
____;

UPDATE products SET price = 4500 WHERE ____;
SELECT id, price FROM products ORDER BY id;
```

Gợi ý: chỗ trống đầu phải chạy **trước** khi sửa thì mới hoàn tác được.

Đáp án (`we_do.sql`):

```sql
BEGIN;
UPDATE products SET price = 4500;
SELECT COUNT(*) AS changed FROM products WHERE price = 4500;
ROLLBACK;

UPDATE products SET price = 4500 WHERE id = 1;
SELECT id, price FROM products ORDER BY id;
```

```text
-- changed
4
-- id | price
1 | 4500
2 | 12000
3 | 8000
4 | 15000
```

Con số 4 báo ngay là sai: ta chỉ định sửa một dòng. Các dòng 2, 3, 4 về giá cũ nhờ
`ROLLBACK`.

## Tự làm (You Do)

1. **`you_do_1.sql`** — nhập thêm 30 cái Thước (`id` 3), cộng vào số đang có. In `stock`
   của dòng đó. Kết quả: `50`.
2. **`you_do_2.sql`** — giảm 10% giá các món từ 10000 trở lên, tính bằng số nguyên. In
   `id`, `price` của các món đó sau khi sửa, theo `id`. Kết quả: `2 | 10800`,
   `4 | 13500`.
3. **`you_do_3.sql`** — xóa các món tồn dưới 10 nhưng giữ lại món giá trên 14000. In tên
   và giá còn lại theo `id`. Kết quả: `Bút | 5000`, `Thước | 8000`, `Vở | 15000`.

# Lỗi hay gặp

## 1. Quên `WHERE`

Đoạn này không báo lỗi mà làm sai cả bảng (`misconception_no_where.sql`):

```sql
UPDATE products SET stock = 0;
SELECT name, stock FROM products ORDER BY id;
```

```text
-- name | stock
Bút | 0
Vở | 0
Thước | 0
Vở | 0
```

Vì sao: không có `WHERE` nghĩa là "mọi dòng", và đó là lệnh hợp lệ. Cách sửa: viết
`SELECT` trước; với dữ liệu quan trọng thì `BEGIN` trước.

## 2. Dùng `AND` trong `SET`

Đoạn này không báo lỗi mà cho kết quả sai (`misconception_set_and.sql`):

```sql
UPDATE products SET price = 6000 AND stock = 50 WHERE id = 1;
SELECT price, stock FROM products WHERE id = 1;
```

```text
-- price | stock
0 | 100
```

Vì sao: SQLite đọc thành `price = (6000 AND stock = 50)`. Biểu thức logic này sai nên cho
0, còn `stock` không đổi. PostgreSQL sẽ báo lỗi kiểu. Cách sửa: dùng dấu phẩy,
`SET price = 6000, stock = 50`.

## 3. So với `NULL` bằng dấu `=`

Đoạn này không xóa dòng nào (`misconception_delete_null.sql`):

```sql
CREATE TABLE notes (id INTEGER PRIMARY KEY, content TEXT);
INSERT INTO notes (content) VALUES ('a'), (NULL);
DELETE FROM notes WHERE content = NULL;
SELECT COUNT(*) AS remaining FROM notes;
```

```text
-- remaining
2
```

Vì sao: so sánh với `NULL` không bao giờ đúng (bài 004). Cách sửa:
`WHERE content IS NULL`.

# Tóm tắt

- `UPDATE bảng SET cột = giá trị, ... WHERE ...`; `DELETE FROM bảng WHERE ...`.
- Thiếu `WHERE` là áp dụng cho mọi dòng, không có cảnh báo.
- `SELECT` trước với cùng `WHERE`; sửa một dòng thì lọc theo `id`.
- `BEGIN` rồi `ROLLBACK` để hoàn tác khi chưa `COMMIT`.

Bài tiếp theo: `009-inner-join` — ghép dữ liệu từ hai bảng.
