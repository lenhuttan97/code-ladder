title: Đầu ra có cấu trúc: JSON theo schema
+ https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules  # schema được hỗ trợ và ràng buộc không được API ép (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting  # stop_reason phải kiểm tra trước khi đọc JSON (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo schema bằng Pydantic và nhận kết quả đã phân tích bằng `messages.parse`.
2. Kiểm tra `stop_reason` và kiểm tra giá trị trước khi dùng.
3. Xử lý câu trả lời sai bằng một số lần sửa có giới hạn.
4. Giải thích vì sao đúng schema chưa phải đúng sự thật.

# Giải thích

Ở `016-prompting-in-code`, `classify` phải lọc câu trả lời lạ. Khi cần nhiều trường một lúc, dặn bằng lời không đủ: mô hình có thể thêm lời dẫn, thiếu trường, hoặc đổi tên trường, và code phía sau sẽ hỏng.

**JSON Schema** mô tả hình dạng của một đối tượng JSON: trường nào, kiểu gì, giá trị nào. **Structured outputs** gửi schema đó trong `output_config.format`, và API ép câu trả lời theo nó. Với Python, bạn viết một lớp Pydantic; `client.messages.parse(..., output_format=Lop)` tự đổi thành schema, gửi đi và trả `response.parsed_output`.

## Những gì API không ép

- Ràng buộc số (`minimum`, `maximum`) và độ dài chuỗi không được ép. SDK chuyển chúng vào `description` để mô hình đọc, rồi **tự kiểm tra** ở phía bạn.
- Không có `oneOf`, không có schema đệ quy; object phải có `additionalProperties: false`.
- Câu trả lời bị cắt (`max_tokens`) hoặc bị từ chối (`refusal`) có thể không đúng schema. Chỉ đọc JSON khi `stop_reason` là `end_turn`.

## Đúng hình dạng khác đúng nội dung

Schema bảo đảm `order_id` là chuỗi, không bảo đảm mã đó có thật. Cho phép `null` khi dữ liệu có thể thiếu, để mô hình khỏi phải bịa, và đối chiếu lại bằng code.

Output trong bài đến từ server giả `fake_claude.py`: câu trả lời viết sẵn, không có bước ép schema nào. Nó cho thấy code của bạn gửi gì và phản ứng ra sao. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): tin nhắn thành phiếu hỗ trợ

`schema.py`:

@@code schema.py

`extract.py`:

@@code extract.py

@@out extract.py

- `Literal` thành `enum` trong schema: chỉ ba nhãn.
- `order_id: str | None` cho phép thiếu.
- Ràng buộc `ge`, `le` hiện ra trong `description`, không phải `minimum` hay `maximum`.
- Kiểm tra `stop_reason` đứng trước mọi việc dùng kết quả. Với câu trả lời bị cắt, `parse` còn ném lỗi sớm hơn, như ở mục Lỗi hay gặp.

## Sửa khi sai

`repair.py` dùng `create` để tự kiểm tra, rồi gửi lỗi trở lại cho mô hình. `anthropic.transform_schema` làm cùng phép biến đổi mà `parse` làm.

@@func repair.py extract_with_repair

@@out repair.py

Số lần thử có trần. Hết lượt thì trả `None` để chuyển cho người xử lý, không đoán.

## Cùng làm (We Do): đọc an toàn

```python
def parse_ticket(stop_reason: str, answer: str) -> Ticket | None:
    if stop_reason != "____":
        return None
    try:
        return Ticket.____(answer)
    except ____:
        return None
```

Gợi ý: kiểm tra lý do dừng trước, rồi để Pydantic kiểm tra phần còn lại.

Đáp án: `end_turn`, `model_validate_json`, `ValidationError`.

## Tự làm (You Do)

1. `Contact`: lớp Pydantic có `name` bắt buộc và `phone` có thể `null`.
2. `order_id_is_grounded(ticket, message)`: mã đơn hoặc là `None`, hoặc xuất hiện trong tin nhắn.
3. `object_schema(fields)`: từ `{"name": "string", ...}` tạo JSON Schema đúng luật ở trên.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Chỉ dặn "trả về JSON".**

@@code misconception_prompt_only.py

@@out misconception_prompt_only.py

Sửa: dùng `output_config.format`, đừng cắt chuỗi bằng tay để đoán JSON nằm ở đâu.

**Tin rằng đúng schema là đúng.**

@@code misconception_schema_is_truth.py

@@out misconception_schema_is_truth.py

Sửa: đối chiếu với nguồn, và cho phép `null`.

**Câu trả lời bị cắt.**

@@code broken_cut_off.py

@@out broken_cut_off.py

Lỗi báo JSON hỏng chứ không nêu `max_tokens`. Muốn xử lý rõ ràng thì gọi `create` và xem `stop_reason` trước, hoặc bắt `ValidationError`. Sửa gốc: tăng `max_tokens`, chừa chỗ cho cả phần suy nghĩ.

# Tóm tắt

- Pydantic mô tả dữ liệu; `parse` gửi schema và trả đối tượng.
- Xem `stop_reason` trước khi đọc.
- Ràng buộc giá trị được kiểm ở phía bạn; lỗi thì sửa có giới hạn.
- Đúng schema chưa chắc đúng sự thật.

Bài tiếp theo: `018-choosing-a-model`, chọn mô hình theo chất lượng, giá và độ trễ.
=====QUIZ
# Quiz: Đầu ra có cấu trúc

Trả lời mà không mở lại bài.

1. `output_format=Ticket` trong `parse` làm những việc gì?
2. Vì sao phải xem `stop_reason` trước `parsed_output`?
3. `Field(le=5)` được API ép không? Ai kiểm tra?
4. Vì sao khai `order_id: str | None` thay vì `str`?
5. JSON hợp lệ nhưng mã đơn không có trong tin nhắn. Bạn làm gì?
6. Vòng sửa lỗi cần gì để không chạy mãi?
7. Kể một tính năng JSON Schema không được hỗ trợ.
8. Câu trả lời bị cắt giữa chừng: nguyên nhân hay gặp và cách sửa?

<details><summary>Đáp án gợi ý</summary>

1. Đổi lớp thành schema, gửi trong `output_config.format`, kiểm tra và trả đối tượng.
2. Bị cắt hoặc từ chối thì nội dung có thể không đúng schema.
3. Không. SDK và Pydantic kiểm tra ở phía client.
4. Để mô hình không phải bịa khi tin nhắn không có mã.
5. Coi là không đáng tin: bỏ, hỏi lại khách, hoặc chuyển người.
6. Số lần tối đa và một lối ra khi thất bại.
7. `oneOf`, `not`, schema đệ quy, `minimum`, `maximum`.
8. `max_tokens` thấp; tăng trần.

</details>
