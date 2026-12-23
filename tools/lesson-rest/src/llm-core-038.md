title: Giám sát: trace, chất lượng, chi phí, độ trễ
+ https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md  # quy ước GenAI, trạng thái Development (đọc 2026-12-23)
+ https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.client.inference.md  # tên thuộc tính của span gọi mô hình (đọc 2026-12-23)
+ https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/execute-tool.md  # span công cụ (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/about-claude/pricing  # giá vào, ra, đọc cache (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Ghi trace gồm span cha con cho một lượt agent.
2. Đặt tên thuộc tính theo quy ước GenAI của OpenTelemetry.
3. Che dữ liệu cá nhân và mặc định không ghi nội dung.
4. Tính tỉ lệ lỗi, p50, p95, chi phí và tỉ lệ bị chê, so hai phiên bản prompt.

# Giải thích

Bài `036-agent-evals` chấm agent **trước** khi phát hành. Khi đã chạy thật, câu hỏi là: nó đang làm gì, tốn bao nhiêu, chậm ở đâu, có tệ đi không.

## Trace và span

Một **trace** là cả một yêu cầu. Nó gồm nhiều **span**, mỗi span là một bước có thời gian và thuộc tính. Span con trỏ tới span cha, nên thấy được lượt gọi mô hình và công cụ nằm trong lượt agent nào.

## Đặt tên chung

OpenTelemetry có quy ước GenAI: `gen_ai.operation.name` (`chat`, `execute_tool`, `invoke_agent`), `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`... Quy ước ghi rõ `input_tokens` **gồm cả** token đọc và ghi cache. API của Anthropic trả ba số riêng, nên code phải cộng lại. Quy ước đang ở trạng thái **Development**, tên còn có thể đổi.

Bài này tự viết bộ ghi nhỏ để thấy cấu trúc. Hệ thống thật thường dùng SDK OpenTelemetry và gửi sang công cụ xem trace; phần đó bài này không chạy.

## Bốn nhóm số

| Nhóm | Ví dụ | Lưu ý |
|---|---|---|
| Lỗi | tỉ lệ lượt lỗi, loại lỗi | đếm theo `error.type` |
| Độ trễ | p50, p95 | trung bình che mất đuôi chậm |
| Chi phí | token nhân giá | giá khác nhau theo mô hình và cache |
| Chất lượng | tỉ lệ bị chê | chỉ tính trên lượt **có** phản hồi |

## Riêng tư

Câu hỏi của khách thường chứa email, số điện thoại, địa chỉ. Mặc định **không ghi nội dung**. Cần ghi để gỡ lỗi thì che trước, giới hạn người xem và thời gian giữ. Che bằng biểu thức chính quy chỉ bắt được thứ có hình dạng cố định.

## Số trong bài từ đâu

- `trace_demo.py` dùng `anthropic` SDK thật trỏ vào **server giả** `fake_claude.py`; câu trả lời và số token là viết sẵn, đồng hồ cũng giả.
- `traffic.jsonl` là **dữ liệu tổng hợp** 200 lượt, sinh bằng số ngẫu nhiên có hạt giống. Nó không đo mô hình nào.
- Giá lấy từ trang giá ngày 2026-12-23.

# Ví dụ

## Ví dụ mẫu (I Do): trace một lượt agent

`telemetry.py`:

@@code telemetry.py

`trace_demo.py`:

@@code trace_demo.py

@@out trace_demo.py

- Ba bước con nằm dưới `invoke_agent`: gọi mô hình, chạy công cụ, gọi mô hình.
- Lượt sau có `input_tokens = 480`: 80 token mới cộng 400 đọc từ cache.
- Chỉ lượt đầu bật `record_content`, và email, số điện thoại đã bị che.

## Bảng số

`analyze.py`:

@@code analyze.py

`dashboard.py` so hai phiên bản prompt:

@@code dashboard.py

@@out dashboard.py

Đọc cẩn thận:

- `v2` rẻ hơn vì dữ liệu giả cho nó đọc cache 60% token vào.
- p95 bằng nhau, p50 gần nhau.
- `v2` bị chê 50% so với 0%, nhưng chỉ trên 22 và 26 lượt có phản hồi. Đủ để mở log xem, chưa đủ để kết luận.
- Công thức chưa tính phí **ghi** cache và coi lượt lỗi không tốn tiền. Đối chiếu với hóa đơn trước khi tin.

## Cùng làm (We Do): chi phí một lượt

```python
fresh = record["input_tokens"] - record["____"]
return (fresh * input_price + record["cache_read"] * ____
        + record["output_tokens"] * output_price) / ____
```

Gợi ý: token đọc cache có giá riêng; giá tính trên một triệu token.

Đáp án: `cache_read`, `read_price`, `1_000_000`.

## Tự làm (You Do)

1. `cost_by(records, key)`: chi phí theo mô hình hoặc phiên bản.
2. `slowest(records, limit)`: id các lượt chậm nhất để mở trace.
3. `review_queue(records)`: lượt lỗi hoặc bị chê cần người xem.
4. `alerts(summary, max_error_rate, max_p95)`: ngưỡng bị vượt.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`, gồm cả việc lỗi API chỉ ghi tên loại lỗi, không ghi thông báo.

# Lỗi hay gặp

**Chỉ nhìn trung bình.**

@@code misconception_average.py

@@out misconception_average.py

6% khách chờ 20 giây mà trung bình chỉ hơn 2 giây. Sửa: theo dõi p95 hoặc p99.

**Tưởng che regex là sạch.**

@@code misconception_raw_log.py

@@out misconception_raw_log.py

Tên và địa chỉ vẫn còn. Sửa: mặc định không ghi nội dung.

**Đổi model mà quên bảng giá.**

@@code broken_traffic.py

@@out broken_traffic.py

Dừng với lỗi là tốt: tính giá 0 cho model lạ thì bảng chi phí sai mà không ai biết.

# Tóm tắt

- Trace cho biết một yêu cầu đã đi qua đâu.
- Theo quy ước chung; nhớ `input_tokens` gồm cả cache.
- Nhìn p95, không chỉ trung bình; tỉ lệ luôn kèm cỡ mẫu.
- Nội dung mặc định không ghi.
- Lượt lỗi và bị chê là nguồn việc mới cho bộ đánh giá.

Bài tiếp theo: `039-cost-latency-caching`, hạ các con số chi phí và độ trễ.
=====QUIZ
# Quiz: Giám sát hệ thống LLM

Trả lời mà không mở lại bài.

1. Trace khác span thế nào?
2. `gen_ai.usage.input_tokens` gồm những gì?
3. Vì sao p95 hữu ích hơn trung bình?
4. Tỉ lệ bị chê chia cho số nào?
5. Vì sao mặc định không ghi nội dung prompt?
6. Regex che được gì, bỏ sót gì?
7. Model không có trong bảng giá thì code nên làm gì?
8. Log production giúp bộ đánh giá ra sao?

<details><summary>Đáp án gợi ý</summary>

1. Trace là cả yêu cầu; span là một bước, có cha con.
2. Token mới, token đọc cache và token ghi cache.
3. Trung bình che mất nhóm chậm.
4. Số lượt có phản hồi, không phải tổng số lượt.
5. Có dữ liệu cá nhân; ghi ra là thêm một chỗ có thể lộ.
6. Được email, số điện thoại; sót tên, địa chỉ.
7. Dừng báo lỗi, không tính là 0.
8. Lượt lỗi, bị chê thành ca kiểm tra mới.

</details>
