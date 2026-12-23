title: Gọi công cụ (tool use)
+ https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools  # schema, mô tả, tool_choice (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls  # tool_result và is_error
+ https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use  # nhiều tool_use trong một lượt
+ https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use  # strict: true

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo công cụ bằng tên, mô tả và JSON Schema.
2. Chạy đúng một vòng: nhận `tool_use`, chạy hàm, gửi `tool_result`.
3. Trả lỗi về cho mô hình bằng `is_error`.
4. Coi tham số mô hình gửi là dữ liệu không tin được, và kiểm quyền trong code.

# Giải thích

Bài 017 bắt mô hình trả JSON theo schema. Cũng ý đó, mô hình có thể trả về "tôi muốn gọi hàm này với tham số này". Nhờ vậy nó trả lời được về dữ liệu nó không biết: đơn hàng của bạn, giá hôm nay.

**Mô hình không chạy hàm nào cả.** Nó chỉ xin. Code của bạn quyết định chạy hay không, rồi báo kết quả.

```text
1. bạn gửi: câu hỏi + danh sách công cụ
2. mô hình trả: stop_reason = "tool_use", khối tool_use {id, name, input}
3. bạn chạy hàm
4. bạn gửi lại cả lịch sử + khối tool_result {tool_use_id, content}
5. mô hình trả lời bằng chữ
```

## Một công cụ gồm gì

| Trường | Ý nghĩa |
|---|---|
| `name` | chữ, số, `_`, `-`, tối đa 128 ký tự |
| `description` | làm gì, khi nào dùng, khi nào không, trả về gì |
| `input_schema` | JSON Schema của tham số |

Tài liệu của Anthropic coi mô tả chi tiết là yếu tố quan trọng nhất cho việc mô hình dùng công cụ đúng, và khuyên mỗi mô tả ít nhất 3 đến 4 câu.

## Hai luật về thứ tự message

- Sau lượt `assistant` chứa `tool_use` là ngay một message `user` chứa `tool_result` cho **từng** `id`.
- Trong message đó, các `tool_result` đứng **trước** mọi khối chữ.

# Ví dụ

## Ví dụ mẫu (I Do): trợ lý cửa hàng

Output của "Claude" đến từ server giả `fake_claude.py`: viết sẵn, không có mô hình. Phần thật là code chạy công cụ và các message nó gửi. Chạy với khóa thật: đặt `ANTHROPIC_API_KEY`, dùng `anthropic.Anthropic()`.

`tools.py` khai báo hai công cụ:

```python
TOOLS = [
    {
        "name": "get_order",
        "description": "Trả về trạng thái (paid, shipping, delivered) và tổng tiền (đồng) của một đơn hàng "
                       "thuộc người đang hỏi. Dùng khi họ hỏi về một mã đơn cụ thể.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Mã đơn, ví dụ A100"}},
            "required": ["order_id"],
        },
    },
    # shipping_fee: tương tự, với area là enum ["inner_city", "province"]
]
```

Chạy công cụ có một cửa duy nhất, và cửa đó không bao giờ để lỗi làm sập chương trình:

@@func tools.py get_order,run_tool

`user` là tham số của **chương trình**, lấy từ phiên đăng nhập. Nó không nằm trong schema, nên mô hình không chọn được. Đơn của người khác và đơn không tồn tại trả cùng một thông báo, để không lộ đơn nào có thật.

@@func assistant.py answer

`first.content` được gửi lại nguyên vẹn làm lượt `assistant`: mô hình cần thấy chính lời xin của nó.

@@code demo.py

@@out demo.py

## Lỗi cũng là kết quả

`errors_demo.py` gọi `run_tool` với năm lời xin, bốn cái hỏng:

@@out errors_demo.py

Gửi các dòng đó với `is_error: true`, mô hình biết mà sửa tham số hoặc nói thật với người dùng. Thông báo nên nói được cần làm gì tiếp ("area phải là một trong..."), và không chứa chi tiết nội bộ.

## Nhiều lời xin trong một lượt

Mô hình có thể xin hai công cụ cùng lúc. Chạy hết, trả hết trong **một** message:

@@code two_calls.py

@@out two_calls.py

## Cùng làm (We Do): từ chối công cụ ghi

Thêm công cụ hủy đơn nhưng bắt người dùng xác nhận:

```python
if call.name == "cancel_order" and not confirmed:
    return {"type": "tool_result", "tool_use_id": ____, "content": "Chờ người dùng xác nhận.", "is_error": ____}
```

Gợi ý: kết quả phải khớp với lời xin nào, và đây có phải thành công không?

Đáp án: `call.id` và `True`. Công cụ chỉ đọc có thể chạy ngay; công cụ thay đổi dữ liệu nên có người duyệt (bài 037).

## Tự làm (You Do)

1. `missing_fields(tool, tool_input)`: các tham số bắt buộc mà mô hình quên.
2. `results_match(assistant_content, user_content)`: kiểm tra hai luật thứ tự ở trên.
3. `cancel_order(user, orders, order_id)`: chỉ hủy đơn của chính người đó, và chỉ khi còn `paid`.

Lời giải (`exercises.py`, kiểm tra bằng `test_tools.py`):

@@code exercises.py

## Hai tùy chọn nên biết

- `strict: true` trên một công cụ làm tham số mô hình gửi khớp schema. Vẫn phải kiểm quyền và giá trị nghiệp vụ.
- `tool_choice` điều khiển việc gọi công cụ. Ép gọi (`any` hoặc `tool`) bị **từ chối với lỗi 400** trên một số mô hình mới, trong đó có `claude-opus-5-6` và `claude-sonnet-5-6`. Đừng chép ví dụ cũ; xem trang định nghĩa công cụ.

# Lỗi hay gặp

**Gọi hàm thẳng bằng tham số của mô hình.** Mô hình gõ sai tên tham số:

@@code broken_unchecked_input.py

@@out broken_unchecked_input.py

Chương trình dừng giữa chừng, người dùng không nhận được gì. `run_tool` đổi lỗi này thành `tool_result` có `is_error`.

**Để mô hình nói người dùng là ai.**

@@code misconception_trusted_user.py

@@out misconception_trusted_user.py

Code chạy "đúng" và đưa đơn của người khác cho người chỉ cần **tự nhận** là họ. Danh tính lấy từ phiên đăng nhập, không lấy từ tham số công cụ.

**Chỉ trả kết quả cho lời xin đầu tiên.**

@@code misconception_first_only.py

@@out misconception_first_only.py

Request kế tiếp thiếu `tool_result` cho `toolu_2`, và API thật từ chối nó. Server giả của bài không kiểm tra luật này, nên hãy tự kiểm bằng `results_match`.

**Tưởng mô hình đã chạy hàm.** Một câu "tôi đã hủy đơn" không có khối `tool_use` nào thì không có gì được hủy. Tin vào log của công cụ, không tin vào lời kể.

# Tóm tắt

- Công cụ = tên, mô tả, JSON Schema. Mô hình xin, code chạy.
- Trả đủ `tool_result` cho mọi `id`, trong một message, đứng trước chữ.
- Lỗi trả về bằng `is_error` với thông báo giúp sửa được.
- Tham số là dữ liệu không tin được; danh tính và quyền nằm trong code.

Bài tiếp theo: `029-agent-loop`, lặp vòng này nhiều lần cho tới khi xong việc.
=====QUIZ
# Quiz: Gọi công cụ

Trả lời mà không mở lại bài.

1. Ai thực sự chạy hàm, mô hình hay chương trình của bạn?
2. Ba trường cần có của một công cụ là gì?
3. `tool_result` nối với lời xin bằng trường nào?
4. Mô hình xin hai công cụ. Gửi kết quả thế nào?
5. Công cụ ném lỗi mạng. Bạn gửi gì cho mô hình?
6. `get_invoice(customer_id, invoice_id)`: tham số nào không nên để mô hình điền? Vì sao?
7. `strict: true` bảo đảm điều gì, không bảo đảm điều gì?
8. Câu trả lời ghi "đã gửi email" mà không có khối `tool_use`. Kết luận gì?

<details><summary>Đáp án gợi ý</summary>

1. Chương trình của bạn. Sai hay gặp: nghĩ mô hình tự chạy.
2. `name`, `description`, `input_schema`.
3. `tool_use_id` bằng `id` của khối `tool_use`.
4. Cả hai trong một message `user`, đứng trước mọi khối chữ.
5. `tool_result` với `is_error: true` và thông báo ngắn, không lộ chi tiết nội bộ; giới hạn số lần thử lại.
6. `customer_id`: lấy từ phiên đăng nhập, nếu không người dùng đọc được hóa đơn người khác.
7. Tham số đúng kiểu theo schema; không bảo đảm quyền, giá trị hợp lý hay đúng ý.
8. Không có gì được gửi.

</details>
