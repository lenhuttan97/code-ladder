---
title: "Window function: tính trên cả nhóm mà vẫn giữ từng hàng"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L1-junior/011-group-by-aggregate
  - tracks/database/core/L2-mid/022-cte
status: verified
scene3d: null
sources:
  - https://sqlite.org/windowfunctions.html  # frames, ROW_NUMBER, RANK, LAG
  - https://www.postgresql.org/docs/current/tutorial-window.html
  - https://dev.mysql.com/doc/refman/8.4/en/window-functions.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt `GROUP BY` với `OVER` qua số hàng trả về.
2. Chọn đúng giữa `ROW_NUMBER`, `RANK` và `DENSE_RANK` khi có giá trị bằng nhau.
3. Tính tổng lũy kế bằng `SUM(...) OVER (ORDER BY ...)`.
4. Lấy hàng đứng đầu của mỗi nhóm bằng window function và CTE.

# Giải thích

Bài 011 dùng `GROUP BY` để tính tổng mỗi nhóm. Cái giá là cả nhóm gộp thành một hàng, và chi tiết
từng lượt bán biến mất. Nhiều câu hỏi thật cần **cả hai**: từng lượt bán, kèm tổng của cửa hàng
đó; hoặc từng người, kèm thứ hạng.

**Window function** tính trên một nhóm hàng rồi ghi kết quả vào **từng hàng**, không gộp hàng nào.
Nhóm hàng mà mỗi hàng "nhìn thấy" gọi là **cửa sổ** (window), mô tả trong `OVER (...)`:

| Viết | Cửa sổ của mỗi hàng |
|---|---|
| `OVER ()` | mọi hàng |
| `OVER (PARTITION BY shop)` | các hàng cùng cửa hàng |
| `OVER (ORDER BY sold_on)` | từ hàng đầu đến hàng hiện tại, theo ngày |
| `OVER (PARTITION BY shop ORDER BY sold_on)` | như trên, tính riêng từng cửa hàng |

`PARTITION BY` chia nhóm. `ORDER BY` bên trong `OVER` đặt thứ tự cho phép tính, không quyết định
thứ tự in ra. Muốn sắp kết quả thì vẫn cần `ORDER BY` ở cuối câu.

# Ví dụ

Sáu lượt bán ở hai cửa hàng (`setup.sql`). Bình và Chi cùng bán 500:

```sql
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    sold_on TEXT NOT NULL,
    shop TEXT NOT NULL,
    seller TEXT NOT NULL,
    amount INTEGER NOT NULL
);
INSERT INTO sales VALUES
    (1, '2026-03-01', 'Huế',    'An',   300),
    (2, '2026-03-02', 'Huế',    'Bình', 500),
    (3, '2026-03-03', 'Huế',    'Chi',  500),
    (4, '2026-03-04', 'Huế',    'An',   200),
    (5, '2026-03-01', 'Đà Lạt', 'Dung', 400),
    (6, '2026-03-05', 'Đà Lạt', 'Em',   100);
```

## Ví dụ mẫu (I Do)

### `GROUP BY` và `OVER` đặt cạnh nhau

`compare.sql`:

```sql
SELECT shop, SUM(amount) AS shop_total
FROM sales
GROUP BY shop;

SELECT id, shop, amount, SUM(amount) OVER (PARTITION BY shop) AS shop_total
FROM sales
ORDER BY id;
```

```
-- shop | shop_total
Huế | 1500
Đà Lạt | 500
-- id | shop | amount | shop_total
1 | Huế | 300 | 1500
2 | Huế | 500 | 1500
3 | Huế | 500 | 1500
4 | Huế | 200 | 1500
5 | Đà Lạt | 400 | 500
6 | Đà Lạt | 100 | 500
```

Cùng một tổng, nhưng câu đầu còn 2 hàng, câu sau giữ đủ 6 hàng.

### Xếp hạng khi có giá trị bằng nhau

`ranking.sql` xếp hạng các lượt bán ở Huế:

```sql
SELECT seller, amount,
       ROW_NUMBER() OVER (ORDER BY amount DESC, id) AS row_num,
       RANK()       OVER (ORDER BY amount DESC) AS rank_num,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS dense_num
FROM sales
WHERE shop = 'Huế'
ORDER BY row_num;
```

```
-- seller | amount | row_num | rank_num | dense_num
Bình | 500 | 1 | 1 | 1
Chi | 500 | 2 | 1 | 1
An | 300 | 3 | 3 | 2
An | 200 | 4 | 4 | 3
```

Bình và Chi bằng nhau, và ba hàm xử lý theo ba cách:

- `ROW_NUMBER`: luôn đánh số 1, 2, 3, 4, không trùng. Khi bằng nhau thì ai đứng trước tùy vào
  `ORDER BY`, nên ta thêm `id` để kết quả cố định.
- `RANK`: đồng hạng 1, rồi nhảy tới 3. Giống bảng xếp hạng thể thao.
- `DENSE_RANK`: đồng hạng 1, rồi tới 2, không bỏ số.

### Tổng lũy kế

`running.sql` cộng dồn doanh thu Huế theo ngày:

```sql
SELECT id, sold_on, amount,
       SUM(amount) OVER (ORDER BY sold_on, id) AS running_total
FROM sales
WHERE shop = 'Huế'
ORDER BY sold_on, id;
```

```
-- id | sold_on | amount | running_total
1 | 2026-03-01 | 300 | 300
2 | 2026-03-02 | 500 | 800
3 | 2026-03-03 | 500 | 1300
4 | 2026-03-04 | 200 | 1500
```

Khi `OVER` có `ORDER BY`, cửa sổ chỉ tính tới hàng hiện tại, nên tổng lớn dần.

### Hàng đứng đầu mỗi nhóm

"Lượt bán lớn nhất của mỗi cửa hàng" là câu hỏi rất hay gặp. Đánh số trong từng nhóm, rồi giữ số 1
(`top_per_shop.sql`):

```sql
WITH ranked AS (
    SELECT shop, seller, amount,
           ROW_NUMBER() OVER (PARTITION BY shop ORDER BY amount DESC, id) AS position
    FROM sales
)
SELECT shop, seller, amount
FROM ranked
WHERE position = 1
ORDER BY amount DESC;
```

```
-- shop | seller | amount
Huế | Bình | 500
Đà Lạt | Dung | 400
```

Phải tách hai bước vì `WHERE` chạy **trước** khi window function được tính. CTE cho ta một bảng đã
có sẵn cột `position` để lọc.

## Cùng làm (We Do): lũy kế riêng từng cửa hàng

`running.sql` chỉ tính cho Huế. Sửa để tính cho mọi cửa hàng, mỗi nơi cộng dồn từ đầu:

```sql
SELECT id, shop, sold_on, amount,
       SUM(amount) OVER (____ ____ ORDER BY ____) AS running_total
FROM sales
ORDER BY shop, sold_on, id;
```

Gợi ý: con số phải quay về từ đầu khi sang cửa hàng khác. Phần nào trong `OVER` tạo ra ranh giới đó?

Đáp án (`we_do.sql`):

```sql
SELECT id, shop, sold_on, amount,
       SUM(amount) OVER (PARTITION BY shop ORDER BY sold_on, id) AS running_total
FROM sales
ORDER BY shop, sold_on, id;
```

```
-- id | shop | sold_on | amount | running_total
1 | Huế | 2026-03-01 | 300 | 300
2 | Huế | 2026-03-02 | 500 | 800
3 | Huế | 2026-03-03 | 500 | 1300
4 | Huế | 2026-03-04 | 200 | 1500
5 | Đà Lạt | 2026-03-01 | 400 | 400
6 | Đà Lạt | 2026-03-05 | 100 | 500
```

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.sql`: mỗi lượt bán chiếm bao nhiêu phần trăm doanh thu của cửa hàng đó? Làm tròn một
   chữ số.
2. `you_do_2.sql`: lấy lượt bán lớn nhất mỗi cửa hàng, nhưng nếu nhiều lượt bằng nhau thì lấy **tất
   cả**. Phải đổi hàm nào trong `top_per_shop.sql`?
3. `you_do_3.sql`: ở Huế, mỗi lượt bán tăng hay giảm bao nhiêu so với lượt liền trước? Gợi ý:
   `LAG(amount) OVER (...)` trả về `amount` của hàng đứng trước.

Kết quả đúng của bài 3:

```
-- id | sold_on | amount | change
1 | 2026-03-01 | 300 | NULL
2 | 2026-03-02 | 500 | 200
3 | 2026-03-03 | 500 | 0
4 | 2026-03-04 | 200 | -300
```

Hàng đầu là `NULL` vì không có hàng nào đứng trước nó.

# Lỗi hay gặp

## 1. Lọc window function trong `WHERE`

```sql
SELECT seller, amount
FROM sales
WHERE ROW_NUMBER() OVER (ORDER BY amount DESC) = 1;
```

`broken_where_window.sql` bị từ chối:

```
ERROR: misuse of window function ROW_NUMBER()
```

Vì sao: `WHERE` chọn hàng trước, window function tính sau trên các hàng còn lại. Lúc `WHERE` chạy
thì chưa có số thứ tự nào.

Sửa: tính trong CTE, lọc ở câu ngoài, như `top_per_shop.sql`.

## 2. Tổng lũy kế nhảy cóc khi trùng ngày

`misconception_ties.sql` tính lũy kế cả hai cửa hàng. Ngày 2026-03-01 có hai lượt bán:

```sql
SELECT id, sold_on, amount,
       SUM(amount) OVER (ORDER BY sold_on) AS by_day,
       SUM(amount) OVER (ORDER BY sold_on, id) AS by_row
FROM sales
WHERE sold_on <= '2026-03-02'
ORDER BY sold_on, id;
```

```
-- id | sold_on | amount | by_day | by_row
1 | 2026-03-01 | 300 | 700 | 300
5 | 2026-03-01 | 400 | 700 | 700
2 | 2026-03-02 | 500 | 1200 | 1200
```

Cột `by_day` cho cả hai hàng đầu là 700, dù hàng đầu mới bán 300.

Vì sao: mặc định, các hàng **bằng nhau** theo `ORDER BY` được tính cùng một lúc.

Sửa: thêm cột duy nhất như `id` vào `ORDER BY` trong `OVER`. Nếu thật sự muốn tổng tới hết ngày thì
`by_day` mới là đúng, nên hãy chọn có chủ ý.

## 3. Dùng `ROW_NUMBER` khi cần đồng hạng

`top_per_shop.sql` chỉ trả về Bình ở Huế, còn Chi cũng bán 500 thì biến mất mà không có cảnh báo.

Vì sao: `ROW_NUMBER` không bao giờ cho hai hàng cùng số.

Sửa: dùng `RANK` khi các hàng bằng nhau đều phải có mặt. Kết quả của `you_do_2.sql`:

```
-- shop | seller | amount
Huế | Bình | 500
Huế | Chi | 500
Đà Lạt | Dung | 400
```

# Tóm tắt

- `GROUP BY` gộp hàng; `OVER` giữ nguyên hàng và ghi kết quả vào từng hàng.
- `PARTITION BY` chia nhóm, `ORDER BY` trong `OVER` đặt thứ tự tính.
- `ROW_NUMBER` không trùng số, `RANK` đồng hạng và nhảy số, `DENSE_RANK` đồng hạng không nhảy số.
- `SUM(...) OVER (ORDER BY ...)` cho tổng lũy kế; thêm cột duy nhất để tránh hàng trùng.
- Lọc theo kết quả window function thì phải qua CTE hoặc truy vấn con.

Bài tiếp theo: `024-sql-from-code`, gọi SQL từ chương trình mà không mở cửa cho kẻ tấn công.
