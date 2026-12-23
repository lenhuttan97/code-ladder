title: Vòng lặp agent
+ https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons  # các giá trị stop_reason (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Viết vòng lặp agent: gọi mô hình, chạy công cụ, lặp lại.
2. Dừng nó bằng giới hạn bước và phát hiện lặp.
3. Xử lý `stop_reason` khác `end_turn`.
4. Phân biệt workflow với agent và chọn cái đơn giản hơn khi đủ.

# Giải thích

Bài 028 chạy đúng một vòng. Câu "tổng tiền các đơn đang giao" cần nhiều vòng: liệt kê mã đơn, xem từng đơn, rồi cộng. Bạn không biết trước cần mấy vòng.

**Agent** là chương trình để mô hình tự chọn bước kế tiếp: gọi công cụ, xem kết quả, quyết định tiếp. **Workflow** là chương trình mà **code** định sẵn các bước, mô hình chỉ làm từng việc trong đó. Bài viết của Anthropic về xây agent phân biệt đúng như vậy, và khuyên chọn giải pháp đơn giản nhất đủ dùng.

| | Workflow | Agent |
|---|---|---|
| Ai chọn bước | code | mô hình |
| Số lượt gọi | biết trước | không biết trước |
| Hợp với | việc chia được thành bước cố định | việc mở, không đoán được đường đi |
| Giá phải trả | kém linh hoạt | chậm hơn, tốn hơn, lỗi cộng dồn |

## Vòng lặp

```text
lặp tối đa max_steps lần:
    gọi mô hình với lịch sử
    nếu stop_reason khác "tool_use": dừng
    chạy mọi công cụ được xin, thêm kết quả vào lịch sử
```

Một agent không có giới hạn thì không có gì bảo đảm nó dừng.

# Ví dụ

## Ví dụ mẫu (I Do): agent tra đơn hàng

`shop.py` có hai công cụ chỉ đọc, `list_orders` và `get_order`. Câu trả lời của mô hình đến từ server giả `fake_claude.py` theo kịch bản trong `script.py`; phần thật là vòng lặp và công cụ.

@@func agent.py call_tool,run_agent

Bốn quyết định đáng chú ý:

- `max_steps` đếm **lượt gọi mô hình**, thứ tốn tiền.
- Cùng công cụ, cùng tham số, lần thứ ba: dừng. Mô hình đang mắc kẹt.
- `status` nói vì sao dừng. Chỉ `done` là xong việc.
- `trace` ghi mọi lần gọi, để đọc lại khi kết quả lạ (bài 036 chấm cả đường đi).

@@code demo.py

@@out demo.py

Token đầu vào tăng mỗi lượt: lịch sử được gửi lại toàn bộ, gồm cả mọi kết quả công cụ. Agent mười bước đắt hơn mười câu hỏi rời nhiều.

## Khi nó không tự dừng

@@code limits.py

@@out limits.py

Hai kiểu đi lạc, hai cái chặn khác nhau. Lặp y hệt bị bắt sớm; lan man mỗi lần một khác thì chỉ giới hạn bước bắt được.

## Workflow cho việc đã biết đường

Nếu chỉ cần phân loại rồi trả lời, đừng dùng agent:

@@func workflow.py route

`workflow.py` chạy hai câu:

@@out workflow.py

Đúng hai lượt mỗi câu, và code kiểm nhãn trước khi đi tiếp (một "cổng").

## Cùng làm (We Do): thêm ngân sách token

Trong `run_agent`, ngay sau khi ghi `usage`:

```python
if sum(usage) > token_budget:
    return Run("____", text, trace, ____)
```

Gợi ý: trạng thái mới, và những gì người gọi cần để biết đã tốn bao nhiêu.

Đáp án: `over_budget` (hoặc tên tương tự, khác `done`) và `usage`. Lượt vừa rồi đã tốn tiền; ngân sách chỉ chặn lượt **sau**.

## Tự làm (You Do)

1. `calls_per_tool(trace)`: đếm số lần gọi từng công cụ.
2. `failed_calls(trace)`: những lần gọi trả về lỗi.
3. `over_budget(usage, limit)`: lượt gọi thứ mấy làm tổng token vượt ngân sách.

Lời giải (`exercises.py`, kiểm tra bằng `test_agent.py`):

@@code exercises.py

# Lỗi hay gặp

**Coi "không xin công cụ" là xong.**

@@code misconception_truncated.py

@@out misconception_truncated.py

Câu trả lời bị cắt ở `max_tokens` được in như kết quả: "tổng là 6". Kiểm `stop_reason == "end_turn"`; còn `max_tokens`, `refusal` và các giá trị khác phải xử lý riêng.

**Để công cụ ném lỗi ra khỏi vòng lặp.**

@@code broken_tool_crash.py

@@out broken_tool_crash.py

`call_tool` chỉ bắt các lỗi do tham số và dữ liệu. Lỗi hạ tầng như mất kết nối làm cả lần chạy sập, mất hết `trace`. Quyết định có chủ đích: bắt thêm và trả `is_error`, hoặc dừng với một `status` riêng; đừng để mặc.

**Dùng agent cho việc hai bước cố định.** Trả tiền cho sự linh hoạt không dùng tới, và khó test hơn workflow.

**Để agent tự làm việc không hoàn tác được.** Hai công cụ ở đây chỉ đọc. Công cụ xóa, gửi, trả tiền cần người duyệt trước khi chạy.

# Tóm tắt

- Agent: mô hình chọn bước; workflow: code chọn bước. Chọn cái đơn giản đủ dùng.
- Luôn có giới hạn bước; thêm phát hiện lặp và ngân sách token.
- Chỉ `end_turn` là xong; ghi `status` và `trace`.
- Lịch sử gửi lại mỗi lượt nên chi phí tăng theo số bước.

Bài tiếp theo: `030-mcp`, chuẩn chung để nối công cụ vào ứng dụng AI.
=====QUIZ
# Quiz: Vòng lặp agent

Trả lời mà không mở lại bài.

1. Workflow khác agent ở điểm nào?
2. Viết giả mã vòng lặp agent, gồm điều kiện dừng.
3. Vì sao `max_steps` là bắt buộc dù đã có phát hiện lặp?
4. Mô hình trả `stop_reason = "max_tokens"`. Agent nên làm gì?
5. Vì sao token đầu vào tăng sau mỗi bước?
6. Công cụ báo "Không có đơn Z9". Gửi cho mô hình thế nào?
7. Việc: dịch một đoạn rồi kiểm tra chính tả. Agent hay workflow? Vì sao?
8. Agent trả `status = "max_steps"`. Bạn hiển thị gì cho người dùng?

<details><summary>Đáp án gợi ý</summary>

1. Ai chọn bước kế tiếp: code hay mô hình.
2. Lặp tối đa N lần: gọi; nếu không xin công cụ thì dừng; chạy công cụ, thêm kết quả.
3. Mô hình có thể lan man với tham số khác nhau mỗi lần.
4. Coi là chưa xong: báo lỗi, tăng `max_tokens` hoặc thử lại; không hiển thị như đáp án.
5. Toàn bộ lịch sử và kết quả công cụ được gửi lại.
6. `tool_result` với `is_error: true`.
7. Workflow: hai bước cố định, biết trước.
8. Nói là chưa hoàn thành và đã làm được gì; không bịa kết quả.

</details>
