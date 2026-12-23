title: "SQL và NoSQL: một cửa hàng, ba cách cất dữ liệu"
+ https://www.mongodb.com/docs/manual/data-modeling/  # embedding and references
+ https://redis.io/docs/latest/develop/data-types/
+ https://sqlite.org/json1.html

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

@@code relational.py

@@out relational.py

Q1 cần nối ba bảng. Q2 là một câu `GROUP BY`. Q3 sửa đúng một hàng, vì tên chỉ nằm ở một chỗ.

**Document** (`document.py`):

@@code document.py

@@out document.py

Q1 lấy một tài liệu là đủ, không cần nối. Cái giá nằm ở hai câu sau: Q2 phải mở mọi đơn, Q3 phải sửa mọi nơi có chép tên.

MongoDB có aggregation pipeline để làm Q2 ngay trên máy chủ, và có index trên trường bên trong tài liệu. Nhưng số tài liệu phải xem vẫn là vậy.

**Key-value** (`key_value.py`):

@@code key_value.py

@@out key_value.py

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

@@code we_do.py

@@out we_do.py

Phần chung ở cột thường, phần riêng ở JSON. Cách lai này đủ cho rất nhiều ứng dụng mà không phải thêm một hệ cơ sở dữ liệu thứ hai.

## Tự làm (You Do)

1. Thiết kế document cho một bài blog có bình luận. Bài có thể nhận 50 000 bình luận: nhúng tất cả vào tài liệu bài viết có ổn không?
2. Chọn khóa cho phiên đăng nhập trong kho key-value. Làm sao đăng xuất mọi thiết bị của một người?
3. Viết `phones_of(user)` đọc được cả tài liệu kiểu cũ (`phone`) lẫn kiểu mới (`phones`).

Gợi ý lời giải:

1. Không. Tài liệu MongoDB giới hạn 16 MB, và mỗi lần mở bài phải tải hết. Để bình luận ở collection riêng có `post_id`, nhúng vài bình luận mới nhất nếu cần.
2. `session:<id>` giữ dữ liệu phiên. Thêm `user:<id>:sessions` chứa danh sách phiên, vì kho không tự tìm theo người dùng được.
3. Trong `you_do.py`:

@@code you_do.py

@@out you_do.py

# Lỗi hay gặp

## 1. "NoSQL không cần schema"

`broken_no_schema.py` đọc hai tài liệu, một cái đã đổi hình dạng:

@@code broken_no_schema.py

@@out broken_no_schema.py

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
=====QUIZ
# Quiz: SQL và NoSQL

Trả lời mà không mở lại bài.

1. Mô tả ba mô hình quan hệ, document, key-value, mỗi mô hình một câu.
2. Vì sao "nên dùng SQL hay NoSQL?" là câu hỏi chưa đủ rõ?
3. Mỗi đơn là một document chứa tên sản phẩm. Câu hỏi "hiện một đơn" và "tổng bán theo sản phẩm", câu nào rẻ, câu nào đắt? Vì sao?
4. Kho key-value có khóa `order:<id>`. Làm thế nào để trả lời nhanh "các đơn của khách Lan"?
5. Khi nào chép tên và giá sản phẩm vào đơn hàng là đúng nghiệp vụ?
6. Đồng nghiệp nói: "MongoDB không có schema nên đổi cấu trúc thoải mái." Điều gì sẽ hỏng, và hỏng ở đâu?
7. Bảng sản phẩm có nhiều loại hàng với thuộc tính khác nhau. Nêu một cách làm mà không rời cơ sở dữ liệu quan hệ.
8. Vì sao không nên nhúng 50 000 bình luận vào document bài viết?
9. Nêu một lý do sai và một lý do đúng để chuyển từ PostgreSQL sang một hệ NoSQL.

<details><summary>Đáp án gợi ý</summary>

1. Quan hệ: bảng, mỗi sự thật một chỗ, nối khi đọc. Document: gom thứ hay đọc cùng nhau vào một tài liệu. Key-value: tra giá trị bằng khóa.
2. NoSQL gồm nhiều mô hình khác hẳn nhau. Phải so một mô hình cụ thể với một bài toán cụ thể.
3. Hiện một đơn rẻ: đọc một document. Tổng bán đắt: phải xem mọi đơn, trừ khi đã tính trước.
4. Tự giữ thêm khóa như `customer:<id>:orders` chứa danh sách mã đơn, và cập nhật nó mỗi khi có đơn. Sai thường gặp: quét mọi khóa.
5. Khi đơn phải giữ đúng tên và giá lúc mua, dù sản phẩm sau này đổi.
6. Code đọc vẫn mong một hình dạng nhất định. Document kiểu cũ làm code mới lỗi lúc chạy, vì cơ sở dữ liệu không chặn từ lúc ghi.
7. Cột thường cho phần chung, cột JSON cho phần riêng, và index theo biểu thức cho trường hay tìm.
8. Document có giới hạn kích thước (MongoDB 16 MB), và mỗi lần đọc bài phải tải toàn bộ bình luận.
9. Sai: "SQL không mở rộng được" khi chưa đo. Đúng: cách đọc ghi chính khớp với document hoặc key-value, hoặc số đo cho thấy đã chạm giới hạn.

</details>
