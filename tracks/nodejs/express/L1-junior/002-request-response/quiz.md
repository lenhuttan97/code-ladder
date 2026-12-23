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
