title: Request và Response
+ https://expressjs.com/en/api.html#req  # req.params, req.query, req.body; res.status, res.json, res.location
+ https://expressjs.com/en/guide/migrating-5.html  # req.body là undefined khi chưa có parser

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc body JSON bằng `express.json()`.
2. Trả JSON với đúng mã trạng thái và header.
3. Kiểm dữ liệu vào tối thiểu trước khi dùng.
4. Tránh gửi phản hồi hai lần.

# Giải thích

Bài 001 đọc đường dẫn. Phần còn lại của request là **body**, và câu trả lời có ba phần: mã, header, body. `nodejs/javascript#018` đã dạy JSON.

## 1. Body cần parser

Express không tự đọc body. `app.use(express.json())` đọc body có `Content-Type: application/json` và đặt vào `req.body`. Chưa có parser, hoặc request không phải JSON, thì `req.body` là `undefined`. JSON hỏng được trả 400 trước khi tới code của bạn.

## 2. Ba nguồn dữ liệu, đều không đáng tin

| Nguồn | Kiểu |
|---|---|
| `req.params` | chuỗi |
| `req.query` | chuỗi, mảng, hoặc `undefined` |
| `req.body` | bất cứ JSON nào khách gửi |

Kiểm trước khi dùng. Bài 007 làm việc này bằng schema.

## 3. Trả lời

```js
res.status(201).location("/tasks/2").json(task);
```

`status` và `location` chỉ chuẩn bị; `json`, `send`, `end` mới gửi. Mỗi request gửi đúng **một** lần.

# Ví dụ

`bash code/run.sh`. `serve.js` là phần gọi server như ở bài 001, thêm hàm `json` đóng gói body:

@@code serve.js

## Ví dụ mẫu (I Do): danh sách việc

@@code app.js

@@out app.txt

- `req.body?.title` xử lý được cả khi `req.body` là `undefined`.
- Thiếu trường, không có body: cùng một mã lỗi `TITLE_REQUIRED` mà client so được.
- Body `{` hỏng: 400 do parser, không tới route. (Express cũng in lỗi ra stderr.)

## Cùng làm (We Do): cập nhật cài đặt

File đầy đủ: `we_do.js`.

```js
app.use(express.____());
app.put("/settings/:name", (req, res) => {
  res.json({ name: req.____.name, value: req.____.value });
});
```

Đáp án: `json`, `params`, `body`.

@@out we_do.txt

## Tự làm (You Do)

1. `/sum?a=&b=` từ chối giá trị không phải số (`you_do_1.js`).
2. `/search?tag=a&tag=b` luôn xử lý như mảng (`you_do_2.js`).
3. Trả CSV dạng text với header `Cache-Control: no-store` (`you_do_3.js`).

@@out you_do_1.txt

@@out you_do_2.txt

@@out you_do_3.txt

# Lỗi hay gặp

**Quên parser** (`misconception_no_parser.js`):

@@out misconception_no_parser.txt

**Coi query là số, hoặc luôn là chuỗi** (`misconception_types.js`):

@@code misconception_types.js

@@out misconception_types.txt

`"1" + "2"` là `"12"`. `?name=a&name=b` cho mảng, không có `toUpperCase`, và request thành 500.

**Gửi hai lần** (`misconception_twice.js`):

@@out misconception_twice.txt

Khách nhận phản hồi đầu; lần sau ném lỗi. Thêm `return` sau khi trả lời sớm.

**Cổng không hợp lệ** (`broken_port.js`):

@@out broken_port.txt

# Tóm tắt

- `express.json()` cho `req.body`; không có thì `undefined`.
- Mọi dữ liệu vào đều phải kiểm.
- `res.status(...).json(...)`, gửi một lần.
- Mã lỗi là chuỗi tiếng Anh ổn định để client so.

Bài tiếp theo: `003-middleware`.
=====QUIZ
# Quiz: request và response

Trả lời mà không mở lại bài.

1. Cần gì để đọc body JSON?
2. Chưa có parser, `req.body` là gì?
3. `?a=1&a=2`: `req.query.a` là gì?
4. `req.query.a + req.query.b` với `1` và `2`?
5. Tạo mới xong nên trả mã nào, header nào?
6. Gọi `res.send` hai lần thì sao?
7. Body JSON hỏng: ai trả lỗi?
8. Vì sao mã lỗi nên là `TITLE_REQUIRED` thay vì một câu văn?

<details><summary>Đáp án gợi ý</summary>

1. `express.json()` và đúng `Content-Type`.
2. `undefined`. Sai thường gặp: `{}`.
3. `["1", "2"]`.
4. `"12"`.
5. 201 và `Location`.
6. Lần hai ném `ERR_HTTP_HEADERS_SENT`.
7. Parser, mã 400.
8. Client so sánh được và câu văn có thể đổi.

</details>
