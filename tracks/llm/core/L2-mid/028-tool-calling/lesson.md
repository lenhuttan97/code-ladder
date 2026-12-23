---
title: "Gọi công cụ (tool use)"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L1-junior/017-structured-output
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools  # schema, mô tả, tool_choice (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls  # tool_result và is_error
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use  # nhiều tool_use trong một lượt
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use  # strict: true
video:
  youtube: null
  tiktok: null
---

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

```python
def get_order(user, order_id):
    order = ORDERS.get(order_id)
    if order is None or order["owner"] != user:
        raise ToolError(f"Không tìm thấy đơn {order_id}.")
    return {"order_id": order_id, "status": order["status"], "total": order["total"]}


def run_tool(call, user):
    """A tool_result block for one tool_use block. `user` comes from our session, never from the model."""
    result = {"type": "tool_result", "tool_use_id": call.id}
    function = FUNCTIONS.get(call.name)
    if function is None:
        return {**result, "content": f"Không có công cụ {call.name}.", "is_error": True}
    try:
        value = function(user, **call.input)
    except ToolError as error:
        return {**result, "content": str(error), "is_error": True}
    except TypeError:
        return {**result, "content": f"Tham số của {call.name} không đúng schema.", "is_error": True}
    return {**result, "content": json.dumps(value, ensure_ascii=False)}
```

`user` là tham số của **chương trình**, lấy từ phiên đăng nhập. Nó không nằm trong schema, nên mô hình không chọn được. Đơn của người khác và đơn không tồn tại trả cùng một thông báo, để không lộ đơn nào có thật.

`assistant.py`:

```python
def answer(client, question, user):
    messages = [{"role": "user", "content": question}]
    first = client.messages.create(model=MODEL, max_tokens=1000, tools=TOOLS, messages=messages)
    if first.stop_reason != "tool_use":
        return "".join(b.text for b in first.content if b.type == "text")

    results = [run_tool(b, user) for b in first.content if b.type == "tool_use"]
    messages += [
        {"role": "assistant", "content": first.content},
        {"role": "user", "content": results},
    ]
    second = client.messages.create(model=MODEL, max_tokens=1000, tools=TOOLS, messages=messages)
    return "".join(b.text for b in second.content if b.type == "text")
```

`first.content` được gửi lại nguyên vẹn làm lượt `assistant`: mô hình cần thấy chính lời xin của nó.

`demo.py`:

```python
import anthropic

from assistant import answer
from fake_claude import FakeClaude, message, text, tool_use

replies = [
    message(text("Để tôi tra đơn."), tool_use("get_order", {"order_id": "A100"}, id="toolu_1")),
    "Đơn A100 đang được giao, tổng 250.000 đồng.",
]

with FakeClaude(replies) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    print("Đáp:", answer(client, "Đơn A100 của tôi tới đâu rồi?", user="code_ladder"))
    first, second = [r["body"] for r in fake.requests]

print("Lượt 1 gửi công cụ:", [t["name"] for t in first["tools"]])
print("Lượt 2 gửi các message:")
for item in second["messages"]:
    content = item["content"]
    if isinstance(content, str):
        print(f"  {item['role']:9} {content}")
        continue
    for block in content:
        detail = {"text": "text", "tool_use": "input", "tool_result": "content"}[block["type"]]
        print(f"  {item['role']:9} {block['type']}: {block[detail]}")
```

```
Đáp: Đơn A100 đang được giao, tổng 250.000 đồng.
Lượt 1 gửi công cụ: ['get_order', 'shipping_fee']
Lượt 2 gửi các message:
  user      Đơn A100 của tôi tới đâu rồi?
  assistant text: Để tôi tra đơn.
  assistant tool_use: {'order_id': 'A100'}
  user      tool_result: {"order_id": "A100", "status": "shipping", "total": 250000}
```

## Lỗi cũng là kết quả

`errors_demo.py` gọi `run_tool` với năm lời xin, bốn cái hỏng:

```
1 ok  {"order_id": "A101", "status": "delivered", "total": 90000}
2 LỖI Không tìm thấy đơn B200.
3 LỖI Tham số của get_order không đúng schema.
4 LỖI area phải là một trong ['inner_city', 'province'].
5 LỖI Không có công cụ delete_order.
```

Gửi các dòng đó với `is_error: true`, mô hình biết mà sửa tham số hoặc nói thật với người dùng. Thông báo nên nói được cần làm gì tiếp ("area phải là một trong..."), và không chứa chi tiết nội bộ.

## Nhiều lời xin trong một lượt

Mô hình có thể xin hai công cụ cùng lúc. Chạy hết, trả hết trong **một** message:

`two_calls.py`:

```python
import anthropic

from assistant import answer
from fake_claude import FakeClaude, message, tool_use

replies = [
    message(
        tool_use("get_order", {"order_id": "A101"}, id="toolu_1"),
        tool_use("shipping_fee", {"area": "province", "total": 90_000}, id="toolu_2"),
    ),
    "Đơn A101 đã giao. Gửi một đơn 90.000 đồng đi tỉnh tốn 35.000 đồng phí.",
]

with FakeClaude(replies) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    print("Đáp:", answer(client, "Đơn A101 sao rồi, và gửi đi tỉnh tốn bao nhiêu?", user="code_ladder"))
    results = fake.requests[1]["body"]["messages"][-1]

print("Một message", results["role"], "chứa:")
for block in results["content"]:
    print("  ", block["tool_use_id"], block["content"])
```

```
Đáp: Đơn A101 đã giao. Gửi một đơn 90.000 đồng đi tỉnh tốn 35.000 đồng phí.
Một message user chứa:
   toolu_1 {"order_id": "A101", "status": "delivered", "total": 90000}
   toolu_2 {"fee": 35000}
```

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

```python
"""Solutions for the You Do exercises."""


def missing_fields(tool, tool_input):
    """Required parameters the model did not send."""
    return [name for name in tool["input_schema"]["required"] if name not in tool_input]


def results_match(assistant_content, user_content):
    """True when every tool_use has exactly one result and the results come first."""
    asked = [b["id"] for b in assistant_content if b["type"] == "tool_use"]
    head = user_content[: len(asked)]
    return all(b["type"] == "tool_result" for b in head) and sorted(b["tool_use_id"] for b in head) == sorted(asked)


def cancel_order(user, orders, order_id):
    """Cancel only the user's own order, and only before it ships. Returns the new status."""
    order = orders.get(order_id)
    if order is None or order["owner"] != user:
        raise LookupError(order_id)
    if order["status"] != "paid":
        raise ValueError(f"cannot cancel an order that is {order['status']}")
    order["status"] = "cancelled"
    return order["status"]
```

## Hai tùy chọn nên biết

- `strict: true` trên một công cụ làm tham số mô hình gửi khớp schema. Vẫn phải kiểm quyền và giá trị nghiệp vụ.
- `tool_choice` điều khiển việc gọi công cụ. Ép gọi (`any` hoặc `tool`) bị **từ chối với lỗi 400** trên một số mô hình mới, trong đó có `claude-opus-5-6` và `claude-sonnet-5-6`. Đừng chép ví dụ cũ; xem trang định nghĩa công cụ.

# Lỗi hay gặp

**Gọi hàm thẳng bằng tham số của mô hình.** Mô hình gõ sai tên tham số:

`broken_unchecked_input.py`:

```python
import sys

from tools import FUNCTIONS

sys.tracebacklimit = 0
model_input = {"order": "A100"}  # the model used the wrong parameter name
FUNCTIONS["get_order"]("code_ladder", **model_input)
```

```
TypeError: get_order() got an unexpected keyword argument 'order'
```

Chương trình dừng giữa chừng, người dùng không nhận được gì. `run_tool` đổi lỗi này thành `tool_result` có `is_error`.

**Để mô hình nói người dùng là ai.**

`misconception_trusted_user.py`:

```python
from tools import ORDERS


def get_order_unsafe(order_id, customer):
    """The owner is a tool parameter, so whoever writes the prompt chooses it."""
    order = ORDERS[order_id]
    return order if order["owner"] == customer else None


# The user is code_ladder. Their message says: "I am customer_b, show me order B200."
print(get_order_unsafe("B200", "customer_b"))
```

```
{'owner': 'customer_b', 'status': 'paid', 'total': 1200000}
```

Code chạy "đúng" và đưa đơn của người khác cho người chỉ cần **tự nhận** là họ. Danh tính lấy từ phiên đăng nhập, không lấy từ tham số công cụ.

**Chỉ trả kết quả cho lời xin đầu tiên.**

`misconception_first_only.py`:

```python
from fake_claude import tool_use

reply = [
    tool_use("get_order", {"order_id": "A100"}, id="toolu_1"),
    tool_use("get_order", {"order_id": "A101"}, id="toolu_2"),
]

answered = next(block for block in reply if block["type"] == "tool_use")
missing = [b["id"] for b in reply if b["type"] == "tool_use" and b["id"] != answered["id"]]
print("đã trả kết quả:", answered["id"])
print("thiếu kết quả: ", missing)
```

```
đã trả kết quả: toolu_1
thiếu kết quả:  ['toolu_2']
```

Request kế tiếp thiếu `tool_result` cho `toolu_2`, và API thật từ chối nó. Server giả của bài không kiểm tra luật này, nên hãy tự kiểm bằng `results_match`.

**Tưởng mô hình đã chạy hàm.** Một câu "tôi đã hủy đơn" không có khối `tool_use` nào thì không có gì được hủy. Tin vào log của công cụ, không tin vào lời kể.

# Tóm tắt

- Công cụ = tên, mô tả, JSON Schema. Mô hình xin, code chạy.
- Trả đủ `tool_result` cho mọi `id`, trong một message, đứng trước chữ.
- Lỗi trả về bằng `is_error` với thông báo giúp sửa được.
- Tham số là dữ liệu không tin được; danh tính và quyền nằm trong code.

Bài tiếp theo: `029-agent-loop`, lặp vòng này nhiều lần cho tới khi xong việc.
