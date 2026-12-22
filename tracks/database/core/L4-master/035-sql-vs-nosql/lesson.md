---
title: ""SQL và NoSQL: một cửa hàng, ba cách cất dữ liệu""
track: database/core
level: L4
prereqs:
  - tracks/database/core/L3-senior/032-partitioning-sharding
status: verified
scene3d: null
sources:
  - https://www.mongodb.com/resources/basics/databases/nosql-explained
  - https://www.mongodb.com/docs/manual/data-modeling/  # embedding and references
  - https://redis.io/docs/latest/develop/data-types/
  - https://sqlite.org/json1.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô hình hóa cùng một bài toán theo kiểu quan hệ, document và key-value.
2. Chỉ ra câu hỏi nào rẻ, câu hỏi nào đắt trong mỗi mô hình.
3. Giải thích việc lưu trùng dữ liệu đổi lấy điều gì.
4. Phản bác hai câu quen tai: "NoSQL không cần schema" và "SQL không mở rộng được".

# Giải thích

Từ đầu track tới giờ, dữ liệu luôn nằm trong bảng. Đó là một lựa chọn, không phải cách duy nhất. Bài này đặt ba mô hình cạnh nhau trên cùng dữ liệu, để bài 036 có cơ sở mà chọn.

## Ba mô hình

- **Quan hệ**: mỗi sự thật lưu một chỗ, ghép lại bằng `JOIN` khi đọc. PostgreSQL, MySQL, SQLite.
- **Document**: gom những gì hay đọc cùng nhau vào một tài liệu giống JSON. MongoDB.
- **Key-value**: đưa khóa vào, lấy giá trị ra. Kho không hiểu bên trong giá trị có gì, hoặc chỉ hiểu vài kiểu đơn giản. Redis, DynamoDB ở dạng cơ bản nhất.

"NoSQL" là tên gọi chung cho nhiều hệ khác nhau, gồm cả cơ sở dữ liệu cột rộng và đồ thị. Vì vậy câu "SQL hay NoSQL" chưa đủ rõ để trả lời. Phải hỏi: mô hình nào?

## Quyết định trước hay quyết định sau

Mô hình quan hệ cất dữ liệu trước, câu hỏi nghĩ ra sau cũng trả lời được. Document và key-value yêu cầu biết trước câu hỏi, rồi xếp dữ liệu theo câu hỏi đó. Đổi lại, câu hỏi đã tính trước thì trả lời rất gọn.

# Ví dụ

Cửa hàng có hai đơn. Ba câu hỏi:

- **Q1**: hiện toàn bộ đơn 101.
- **Q2**: mỗi mặt hàng bán được bao nhiêu?
- **Q3**: đổi tên "Tea" thành "Green tea".

Phần document và key-value được mô phỏng bằng `dict` của Python, để bạn thấy hình dạng dữ liệu mà không cần cài máy chủ.

## Ví dụ mẫu (I Do): ba lời giải

**Quan hệ** (`relational.py`):

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.executescript("""
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT NOT NULL);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id)
);
INSERT INTO products VALUES (1, 'Tea'), (2, 'Coffee');
INSERT INTO orders VALUES (101, 'Lan'), (102, 'Minh');
INSERT INTO order_items VALUES (101, 1, 2), (101, 2, 1), (102, 1, 5);
""")

print("Q1", conn.execute("""
    SELECT o.customer, p.name, i.quantity
    FROM orders AS o
    JOIN order_items AS i ON i.order_id = o.id
    JOIN products AS p ON p.id = i.product_id
    WHERE o.id = 101 ORDER BY p.id
""").fetchall())

print("Q2", conn.execute("""
    SELECT p.name, SUM(i.quantity)
    FROM order_items AS i JOIN products AS p ON p.id = i.product_id
    GROUP BY p.id ORDER BY p.id
""").fetchall())

conn.execute("UPDATE products SET name = 'Green tea' WHERE id = 1")
print("Q3 rows changed:", conn.execute("SELECT changes()").fetchone()[0])
```

```
Q1 [('Lan', 'Tea', 2), ('Lan', 'Coffee', 1)]
Q2 [('Tea', 7), ('Coffee', 1)]
Q3 rows changed: 1
```

Q1 cần nối ba bảng. Q2 là một câu `GROUP BY`. Q3 sửa đúng một hàng, vì tên chỉ nằm ở một chỗ.

**Document** (`document.py`):

```python
from collections import Counter

orders = {
    101: {"customer": "Lan", "items": [
        {"product_id": 1, "name": "Tea", "quantity": 2},
        {"product_id": 2, "name": "Coffee", "quantity": 1},
    ]},
    102: {"customer": "Minh", "items": [{"product_id": 1, "name": "Tea", "quantity": 5}]},
}

print("Q1", orders[101])

sold = Counter()
for order in orders.values():
    for item in order["items"]:
        sold[item["name"]] += item["quantity"]
print("Q2", dict(sold), f"({len(orders)} documents read)")

changed = 0
for order in orders.values():
    for item in order["items"]:
        if item["product_id"] == 1:
            item["name"] = "Green tea"
            changed += 1
print("Q3 places changed:", changed)
```

```
Q1 {'customer': 'Lan', 'items': [{'product_id': 1, 'name': 'Tea', 'quantity': 2}, {'product_id': 2, 'name': 'Coffee', 'quantity': 1}]}
Q2 {'Tea': 7, 'Coffee': 1} (2 documents read)
Q3 places changed: 2
```

Q1 lấy một tài liệu là đủ, không cần nối. Cái giá nằm ở hai câu sau: Q2 phải mở mọi đơn, Q3 phải sửa mọi nơi có chép tên.

MongoDB có aggregation pipeline để làm Q2 ngay trên máy chủ, và có index trên trường bên trong tài liệu. Nhưng số tài liệu phải xem vẫn là vậy.

**Key-value** (`key_value.py`):

```python
import json

store = {}
store["order:101"] = json.dumps({"customer": "Lan", "items": {"Tea": 2, "Coffee": 1}})
store["order:102"] = json.dumps({"customer": "Minh", "items": {"Tea": 5}})
store["sold:Tea"] = 7
store["sold:Coffee"] = 1

print("Q1", json.loads(store["order:101"]))
print("Q2", {key.removeprefix("sold:"): store[key] for key in ("sold:Tea", "sold:Coffee")})
print("Q3 key that holds the product name: none, it is inside", store["order:101"])
```

```
Q1 {'customer': 'Lan', 'items': {'Tea': 2, 'Coffee': 1}}
Q2 {'Tea': 7, 'Coffee': 1}
Q3 key that holds the product name: none, it is inside {"customer": "Lan", "items": {"Tea": 2, "Coffee": 1}}
```

Q2 nhanh vì ta đã **đếm sẵn** vào khóa `sold:...` mỗi khi có đơn. Ứng dụng phải tự giữ con số đó khớp với các đơn. Q3 thì không có lối vào: kho chỉ biết khóa.

| Câu hỏi | Quan hệ | Document | Key-value |
|---|---|---|---|
| Q1: một đơn trọn vẹn | nối 3 bảng | đọc 1 tài liệu | đọc 1 khóa |
| Q2: tổng theo mặt hàng | `GROUP BY` | duyệt mọi đơn | có sẵn, nếu đã tính trước |
| Q3: đổi tên mặt hàng | sửa 1 chỗ | sửa mọi bản chép | phải tự tìm |

## Lưu trùng có phải lúc nào cũng sai?

Hãy nghĩ lại Q3. Trên hóa đơn cũ, tên và giá **nên** giữ như lúc mua. Chép tên vào đơn khi đó là đúng nghiệp vụ, ngay cả trong cơ sở dữ liệu quan hệ. Câu cần hỏi là: khi bản gốc đổi, bản chép có phải đổi theo không? Nếu có, bạn nhận thêm việc đồng bộ.

## Cùng làm (We Do): thuộc tính mỗi hàng mỗi khác

Trà có khối lượng và xuất xứ, áo có cỡ và màu. Tạo cột cho mọi thuộc tính thì bảng đầy `NULL`. Cơ sở dữ liệu quan hệ ngày nay có kiểu JSON. Điền chỗ trống để tìm hàng màu xanh **bằng index**:

```python
conn.execute("CREATE INDEX idx_products_color ON products (____)")
query = "SELECT name FROM products WHERE ____ = 'blue'"
```

Gợi ý: SQLite lấy một trường trong JSON bằng `details ->> 'color'`. Index theo biểu thức chỉ dùng được khi truy vấn viết đúng biểu thức đó.

Đáp án (`we_do.py`):

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, details TEXT NOT NULL)")
conn.executemany("INSERT INTO products VALUES (?, ?, ?)", [
    (1, "Tea", '{"weight_g": 100, "origin": "Thai Nguyen"}'),
    (2, "T-shirt", '{"size": "M", "color": "blue"}'),
])
conn.execute("CREATE INDEX idx_products_color ON products (details ->> 'color')")

query = "SELECT name FROM products WHERE details ->> 'color' = 'blue'"
print(conn.execute(query).fetchall())
print(conn.execute("EXPLAIN QUERY PLAN " + query).fetchall()[0][3])
```

```
[('T-shirt',)]
SEARCH products USING INDEX idx_products_color (<expr>=?)
```

Phần chung ở cột thường, phần riêng ở JSON. Cách lai này đủ cho rất nhiều ứng dụng mà không phải thêm một hệ cơ sở dữ liệu thứ hai.

## Tự làm (You Do)

1. Thiết kế document cho một bài blog có bình luận. Bài có thể nhận 50 000 bình luận: nhúng tất cả vào tài liệu bài viết có ổn không?
2. Chọn khóa cho phiên đăng nhập trong kho key-value. Làm sao đăng xuất mọi thiết bị của một người?
3. Viết `phones_of(user)` đọc được cả tài liệu kiểu cũ (`phone`) lẫn kiểu mới (`phones`).

Gợi ý lời giải:

1. Không. Tài liệu MongoDB giới hạn 16 MB, và mỗi lần mở bài phải tải hết. Để bình luận ở collection riêng có `post_id`, nhúng vài bình luận mới nhất nếu cần.
2. `session:<id>` giữ dữ liệu phiên. Thêm `user:<id>:sessions` chứa danh sách phiên, vì kho không tự tìm theo người dùng được.
3. Trong `you_do.py`:

```python
def phones_of(user):
    """Exercise 3: read both the old and the new shape of the document."""
    if "phones" in user:
        return user["phones"]
    return [user["phone"]] if "phone" in user else []


if __name__ == "__main__":
    for user in [{"phone": "0901"}, {"phones": ["0902", "0903"]}, {}]:
        print(phones_of(user))
```

```
['0901']
['0902', '0903']
[]
```

# Lỗi hay gặp

## 1. "NoSQL không cần schema"

`broken_no_schema.py` đọc hai tài liệu, một cái đã đổi hình dạng:

```python
users = [
    {"name": "Lan", "phone": "0901"},
    {"name": "Minh", "phones": ["0902", "0903"]},
]

for user in users:
    print(user["name"], user["phone"])
```

```
Lan 0901
Traceback (most recent call last):
  File "broken_no_schema.py", line 7, in <module>
    print(user["name"], user["phone"])
                        ~~~~^^^^^^^^^
KeyError: 'phone'
```

Vì sao: schema vẫn tồn tại, nhưng nằm trong code đọc dữ liệu. Cơ sở dữ liệu không từ chối hình dạng lạ, nên lỗi lộ ra muộn hơn, ở người đọc.

Sửa: kiểm tra dữ liệu lúc ghi (MongoDB có schema validation), và viết code đọc được cả hai hình dạng trong lúc chuyển đổi.

## 2. "SQL không mở rộng được, nên phải dùng NoSQL"

Bài 031 đã dùng bản sao đọc và phân mảnh. Một máy PostgreSQL phục vụ được tải lớn hơn nhiều so với phần lớn ứng dụng cần. Lý do đúng để chọn NoSQL là mô hình dữ liệu hợp hơn, hoặc phép đo cho thấy đã chạm giới hạn.

## 3. "NoSQL không có giao dịch"

MongoDB có giao dịch nhiều tài liệu từ bản 4.0, và Redis chạy được nhiều lệnh nguyên khối. Khác biệt nằm ở phạm vi, cái giá và mặc định. Đọc tài liệu của đúng phiên bản bạn dùng thay vì nhớ theo nhãn.

## 4. Chuyển bảng thành document theo kiểu 1–1

Giữ nguyên `orders`, `order_items`, `products` thành ba collection rồi nối trong code. Bạn mất `JOIN` và khóa ngoại mà không được đọc một lần là xong. Sửa: gom theo cách đọc, hoặc ở lại với mô hình quan hệ.

# Tóm tắt

- Quan hệ: lưu một chỗ, hỏi linh hoạt, phải nối khi đọc.
- Document: đọc trọn một thứ rất gọn, câu hỏi cắt ngang nhiều tài liệu thì đắt.
- Key-value: nhanh và đơn giản, chỉ vào được bằng khóa.
- Lưu trùng là một cuộc đổi: đọc nhanh hơn, thêm việc đồng bộ.
- Schema luôn có; vấn đề là ai kiểm tra nó, và lúc nào.

Bài tiếp theo: `036-choosing-a-db`, biến so sánh này thành một quyết định.
