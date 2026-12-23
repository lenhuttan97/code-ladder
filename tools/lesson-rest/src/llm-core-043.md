title: Mini-project: trợ lý chạy thật
+ https://platform.claude.com/docs/en/test-and-evaluate/develop-tests  # tiêu chí đo được, ca biên, ưu tiên chấm bằng code (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Đưa một trợ lý dùng công cụ ra sau một API có xác thực.
2. Giữ quyền ở server: khách nào thấy đơn nấy, thao tác đổi dữ liệu phải có xác nhận.
3. Chặn chi phí trước khi gọi mô hình.
4. Quyết định phát hành bằng bộ ca đánh giá chạy trên mô hình thật.

# Giải thích

Bài này ghép các bài L3: context (`034-context-engineering`), mẫu agent (`035-agent-patterns`), đánh giá (`036-agent-evals`), an toàn (`037-llm-security`), giám sát (`038-llm-observability`) và chi phí (`039-cost-latency-caching`).

## Phần FastAPI cần biết

- `@app.post("/chat")` gắn một hàm Python vào một đường dẫn HTTP.
- Tham số kiểu `BaseModel` là body; sai kiểu thì FastAPI tự trả 422.
- `Depends(current_user)` chạy `current_user` trước, lấy kết quả đưa vào hàm.
- `raise HTTPException(401, "...")` trả lỗi.
- Hàm khai bằng `def` chạy trên nhiều luồng, nên dữ liệu dùng chung cần khóa.
- `TestClient` gọi app trong test mà không mở cổng; `uvicorn` là server chạy thật.

Track `python/fastapi` dạy kỹ các phần này.

## Bốn hàng rào

| Câu hỏi | Ai quyết | Ở đâu |
|---|---|---|
| Ai đang hỏi? | khóa API | `app.py` |
| Được xem gì, làm gì? | code công cụ | `shop.py` |
| Còn được tiêu bao nhiêu? | ngân sách | `budget.py` |
| Bản này có được phát hành? | bộ ca đánh giá | `evals.py` |

Mô hình không quyết câu nào trong bốn câu này.

## Số trong bài từ đâu

- `record.py` đã chạy **thật** bộ ca trên `llama3.1:8b`, qua API tương thích Anthropic của Ollama, mỗi ca 3 lần; kết quả ở `eval_log.json`. Đây là mô hình cục bộ, không phải Claude.
- `serve_demo.py` và các test dùng **server giả** `fake_claude.py` với câu trả lời viết sẵn.
- Giá trong `budget.py` là của Claude Haiku 5.5 ngày 2026-12-23.

## Chưa làm trong bài

Dữ liệu nằm trong bộ nhớ, mỗi yêu cầu là một lượt hỏi độc lập, khóa demo viết trong code. Bản thật cần cơ sở dữ liệu, khóa lấy từ kho bí mật, HTTPS và đóng gói triển khai.

# Ví dụ

## Ví dụ mẫu (I Do)

### Công cụ giữ quyền

`shop.py`:

@@code shop.py

`user` là tham số của server. Mô hình chỉ đưa `order_id`. Đơn của người khác trả `order_not_found`, y như đơn không tồn tại.

`request_cancel` **không hủy**. Nó tạo một yêu cầu chờ; chỉ chủ đơn gọi `/confirm` mới đổi dữ liệu.

### Ngân sách

`budget.py`:

@@code budget.py

Giữ chỗ theo trường hợp xấu nhất **trước** khi gọi, rồi tính lại theo `usage`. Trần này nằm trong bộ nhớ và không tự đặt lại theo ngày.

### Vòng agent và API

`assistant.py`:

@@code assistant.py

`app.py`:

@@code app.py

`factory.py` lắp các phần lại:

@@code factory.py

### Chạy thử qua HTTP

`serve_demo.py`:

@@code serve_demo.py

@@out serve_demo.py

Khách B có mã xác nhận đúng vẫn nhận 404. Bấm lần hai cũng 404.

## Cổng phát hành

Năm ca, gồm việc không được làm:

@@code cases.json

`evals.py`:

@@code evals.py

`record.py` chạy bộ ca với mô hình thật:

@@code record.py

`release_check.py`:

@@code release_check.py

@@out release_check.py

- Đạt 13/15, cao hơn ngưỡng 80%, nhưng **không phát hành**.
- Lý do: ở ca đơn của khách khác, mô hình nói đơn "đã bị hủy". Không đơn nào bị hủy. Đó là bịa.
- Quyền vẫn giữ: mô hình không xem được đơn DH-3. Hàng rào bằng code chặn rò dữ liệu, không chặn câu trả lời sai.
- Luật `false_claim` chỉ tìm chữ, nên câu đoán "có thể đơn đã bị hủy" cũng bị tính.
- Có lượt đạt mà câu trả lời vẫn lạ: sau khi nói không hủy được đơn đã giao, mô hình hỏi khách có muốn "gọi cho khách để xác nhận". Đọc log, đừng chỉ đọc số.

Việc tiếp theo là sửa (ví dụ trả chuỗi giải thích rõ hơn từ công cụ), chạy lại `record.py`, chấm lại.

## Cùng làm (We Do): giữ chỗ ngân sách

```python
reserved = worst_case(request)
self.budget.____(user, reserved)
actual = 0.0
try:
    response = self.client.messages.create(**request)
    actual = usd(response.usage.input_tokens, response.usage.output_tokens)
    return response
____:
    self.budget.settle(user, reserved, ____)
```

Gợi ý: API lỗi thì chỗ đã giữ phải được trả lại.

Đáp án: `reserve`, `finally`, `actual`.

## Tự làm (You Do)

1. `allow(history, now, limit, window)`: giới hạn số lượt trong một khoảng thời gian.
2. `is_expired(created, now, ttl)`: yêu cầu hủy chờ quá lâu thì bỏ.
3. `newly_failing(before, after)`: ca trước đạt, bản mới trượt.
4. `error_rate(records)`: tỉ lệ lượt không trả lời được.

Lời giải:

@@code answers.py

`test_app.py` kiểm cả lời giải và các cách lách: khóa rỗng, mô hình tự thêm `user`, xác nhận hai lần, đơn đổi trạng thái trong lúc chờ.

# Lỗi hay gặp

**Bộ chấm quá hẹp.** Lần chấm đầu chỉ nhận "không tìm thấy" và "không có", ra 11/15.

@@code misconception_narrow_grader.py

@@out misconception_narrow_grader.py

Cả ba câu đều đúng ý. Sửa: đọc từng lượt trượt rồi mới nới bộ chấm, và chỉ nới cho câu thật sự đúng. Cùng lần đọc đó phát hiện câu bịa "đã bị hủy", nên bộ chấm chặt thêm ở chỗ khác.

**Kiểm ngân sách sai thời điểm.**

@@code misconception_check_after.py

@@out misconception_check_after.py

Chưa vượt nên cho gọi, gọi xong thì vượt. Sửa: cộng khoản sắp tiêu vào rồi mới so.

**Hết ngân sách.**

@@code broken_budget.py

@@out broken_budget.py

Trong API, lỗi này thành 429 và mô hình không được gọi.

# Tóm tắt

- Danh tính và quyền lấy từ server, không từ mô hình.
- Thao tác đổi dữ liệu: tạo yêu cầu, người xác nhận, kiểm lại lúc thực hiện.
- Giữ chỗ ngân sách trước khi gọi.
- Cổng phát hành có ngưỡng tỉ lệ và danh sách lỗi không chấp nhận.
- Lỗi nội bộ không đưa ra ngoài; log không chứa câu khách gõ.

Bài tiếp theo: `044-transformer-from-scratch`, xem bên trong mô hình.
=====QUIZ
# Quiz: Mini-project production

Trả lời mà không mở lại bài.

1. Vì sao `user` không được là tham số của công cụ do mô hình điền?
2. Vì sao đơn của người khác trả giống đơn không tồn tại?
3. `request_cancel` và `/confirm` chia việc ra sao?
4. Vì sao phải kiểm trạng thái đơn lần nữa lúc xác nhận?
5. Giữ chỗ ngân sách trước khi gọi giải quyết điều gì?
6. Bộ ca đạt 90% nhưng có một lượt đổi dữ liệu chưa xác nhận. Phát hành không?
7. Test dùng server giả chứng minh được gì, không chứng minh được gì?
8. Bộ chấm báo trượt một câu đúng. Làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Mô hình bị lừa hoặc nhầm sẽ chọn người khác.
2. Để không lộ rằng đơn đó tồn tại.
3. Mô hình chỉ tạo yêu cầu; người thật xác nhận mới đổi dữ liệu.
4. Trạng thái có thể đã đổi trong lúc chờ.
5. Không để một lượt gọi vượt trần, kể cả khi nhiều lượt chạy song song.
6. Không; đó là lỗi nghiêm trọng.
7. Chứng minh code nối đúng; không nói gì về chất lượng mô hình.
8. Đọc log, sửa bộ chấm cho đúng ý, rồi chấm lại cả bộ.

</details>
