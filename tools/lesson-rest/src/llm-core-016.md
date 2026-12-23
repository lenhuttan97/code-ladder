title: Prompt trong code: mẫu, thẻ và phiên bản
+ https://docs.python.org/3/library/string.html#template-strings  # string.Template, substitute và safe_substitute

# Mục tiêu

Sau bài này, người học làm được:

1. Đặt vai và quy tắc vào `system`, đưa dữ liệu của người dùng vào `messages`.
2. Viết mẫu prompt có biến, có ví dụ mẫu (few-shot) và thẻ.
3. Lưu prompt thành file có phiên bản và kiểm thử nó.
4. Chặn dữ liệu của người dùng làm hỏng cấu trúc prompt.

# Giải thích

Bài `007-writing-prompts` dạy viết prompt trong khung chat. Trong ứng dụng, prompt là một phần của code: nó được ghép từ biến, chạy hàng nghìn lần, và đổi một câu là đổi hành vi. Vì vậy nó cần được lưu, đánh phiên bản và kiểm thử như code. Bài `013-call-model-api` đã cho bạn chỗ để đặt nó: tham số `system` và danh sách `messages`.

## Cái gì đặt ở đâu

- `system`: vai trò, quy tắc, ví dụ. Giống nhau cho mọi request.
- `messages`: dữ liệu của lượt này, ví dụ tin nhắn của khách.

## Ba kỹ thuật

- **Nói rõ và nêu lý do.** "Không giải thích thêm, vì nhân viên dùng nhãn để chuyển tin" tốt hơn "trả lời ngắn".
- **Ví dụ mẫu (few-shot).** Vài cặp vào-ra đúng như thật, khác nhau về nội dung, gồm cả ca khó. Tài liệu chính thức gợi ý 3 tới 5 ví dụ, bọc trong thẻ.
- **Thẻ** như `<message>`, `<examples>`: tách phần này với phần kia, để mô hình không lẫn dữ liệu với chỉ dẫn.

Không có kỹ thuật nào là phép chắc chắn. Muốn biết prompt mới có tốt hơn không thì phải đo, ở bài `020-first-eval`.

## Mẫu có biến

`string.Template` của Python thay `$ten` bằng giá trị. `substitute` báo lỗi nếu thiếu biến. So với `str.format`, nó không vấp vào dấu ngoặc nhọn của JSON trong prompt.

Dữ liệu người dùng phải được **escape** (đổi `<` thành `&lt;`) trước khi bọc thẻ, nếu không khách có thể tự viết thẻ đóng. Việc này giữ cấu trúc prompt; nó **không** đủ để chống prompt injection (bài `037-llm-security`).

Output trong bài đến từ server giả `fake_claude.py`: câu trả lời viết sẵn, không cho biết mô hình thật phân loại đúng tới đâu. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): phân loại tin nhắn khách

`prompts/classify_v2.txt`:

@@code prompts/classify_v2.txt

`prompts.py`:

@@code prompts.py

`classify.py`:

@@code classify.py

@@out classify.py

Từng quyết định:

- Prompt nằm trong file `.txt`, không trộn trong code, nên đọc diff thấy ngay đổi gì.
- File `v1` giữ lại nguyên; muốn đổi thì tạo `v3`. `fingerprint` ghi vào log để biết câu trả lời nào sinh ra từ prompt nào.
- Code kiểm tra nhãn trả về. Câu trả lời sai định dạng rơi về `other` thay vì đi tiếp vào hệ thống.

`classify_v1.txt` chỉ có một dòng: không nêu nhãn, không có ví dụ, nên mô hình phải tự đoán định dạng.

## Cùng làm (We Do): kiểm thử prompt

```python
def test_system_prompt_has_every_label_and_no_placeholder():
    prompt = ____()
    assert all(label in ____ for label in LABELS)
    assert "____" not in prompt
```

Gợi ý: biến chưa được thay còn lại dấu gì?

Đáp án: `system_prompt`, `prompt`, `$`.

## Tự làm (You Do)

1. `wrap_documents(documents)`: bọc nhiều tài liệu trong `<documents>`, mỗi cái một thẻ `<document index="...">`, có escape.
2. `render_examples(examples)`: dựng khối `<examples>` từ danh sách `(tin nhắn, nhãn)`.
3. `latest_version(filenames, name)`: số phiên bản lớn nhất; không có thì `ValueError`. Chú ý `v10` lớn hơn `v2`.

Lời giải:

@@code answers.py

`test_answers.py` kiểm tra chúng, và ghim fingerprint của `classify_v2.txt`: sửa file tại chỗ là test đỏ.

# Lỗi hay gặp

**Ghép thẳng chữ của khách.**

@@code misconception_no_escape.py

@@out misconception_no_escape.py

Khách đã đóng thẻ sớm và chèn một câu nằm ngoài tin nhắn. Sửa: escape như `user_message`.

**Dùng `safe_substitute` cho chắc.**

@@code misconception_safe_substitute.py

@@out misconception_safe_substitute.py

Không có lỗi nào, và mô hình nhận chữ `$labels`. Sửa: dùng `substitute` để thiếu biến thì dừng ngay.

**Thiếu biến khi dùng `substitute`.**

@@code broken_missing_variable.py

@@out broken_missing_variable.py

Lỗi này đáng quý: nó đến trước khi tốn tiền gọi API.

**`str.format` với JSON.**

@@code broken_format.py

@@out broken_format.py

`format` hiểu `{"label"` là một biến. Sửa: dùng `Template`, hoặc viết `{{` và `}}`.

# Tóm tắt

- `system` giữ phần cố định, `messages` giữ dữ liệu của lượt.
- Mẫu có biến, thẻ rõ ràng, vài ví dụ đa dạng.
- Prompt là file có phiên bản, có test, không sửa bản đã dùng.
- Escape dữ liệu người dùng, và kiểm tra câu trả lời bằng code.

Bài tiếp theo: `017-structured-output`, buộc câu trả lời đúng một cấu trúc.
=====QUIZ
# Quiz: Prompt trong code

Trả lời mà không mở lại bài.

1. Nội quy chung đặt ở `system` hay trong tin nhắn đầu tiên? Vì sao?
2. Ví dụ few-shot tốt cần những tính chất gì?
3. `substitute` và `safe_substitute` khác nhau thế nào khi thiếu biến?
4. Vì sao không sửa thẳng `classify_v2.txt` khi nó đang chạy?
5. Khách gửi `</message>`. Code trong bài làm gì?
6. Escape có đủ để chống prompt injection không?
7. Vì sao vẫn kiểm tra nhãn trả về dù prompt đã nói rõ?
8. Tìm lỗi: `"JSON {\"a\": 1} cho {shop}".format(shop="x")`.

<details><summary>Đáp án gợi ý</summary>

1. `system`: áp cho mọi lượt, tách khỏi dữ liệu người dùng.
2. Giống việc thật, đa dạng, có ca khó, trình bày nhất quán.
3. `substitute` báo lỗi; `safe_substitute` để nguyên `$ten` trong prompt.
4. Không còn biết câu trả lời cũ sinh từ prompt nào, và không so được hai bản.
5. Đổi `<` thành `&lt;`, thẻ của mình không bị đóng.
6. Không. Nó chỉ giữ cấu trúc; mô hình vẫn đọc được câu lừa (bài `037-llm-security`).
7. Mô hình không bảo đảm làm đúng chỉ dẫn.
8. `format` coi `{"a": 1}` là trường cần thay; cần `{{ }}` hoặc `Template`.

</details>
