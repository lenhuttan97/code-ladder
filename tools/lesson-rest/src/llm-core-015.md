title: Token, chi phí và context window
+ https://platform.claude.com/docs/en/about-claude/pricing  # giá từng mô hình, ghi trong bài với ngày xem 2026-12-23
+ https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks  # vì sao cắt lịch sử cần bỏ các khối thinking

# Mục tiêu

Sau bài này, người học làm được:

1. Đếm token trước khi gửi và đọc `usage` sau khi gửi.
2. So số token của cùng một ý bằng tiếng Việt và tiếng Anh.
3. Ước lượng chi phí một lượt gọi và một tháng.
4. Cắt lịch sử hội thoại cho vừa một ngân sách token mà vẫn giữ câu mới nhất.

# Giải thích

Bài `003-llm-limits` cho biết **cửa sổ ngữ cảnh** (context window) có hạn, và `013-call-model-api` cho biết mỗi lượt bạn gửi lại cả lịch sử. Bài này đo hai thứ đó bằng số.

## Token không phải từ

Mỗi mô hình có **tokenizer** riêng cắt văn bản thành token. Cùng một câu, hai mô hình có thể ra hai con số. Với Claude, cách đúng là hỏi endpoint đếm token: `client.messages.count_tokens(model=..., messages=...)`. Nó miễn phí (có giới hạn tốc độ riêng) và trả **ước lượng**; số tính tiền là `usage` trong response. Đừng dùng tokenizer của hãng khác để đoán số token của Claude. Tài liệu cũng lưu ý các mô hình từ Claude 4.7 đếm ra nhiều hơn các mô hình cũ khoảng 30% cho cùng văn bản.

## Tính tiền

Giá tính theo **một triệu token**, đầu vào và đầu ra khác giá; đầu ra đắt hơn. Một lượt:

```text
chi phí = (token vào × giá vào + token ra × giá ra) / 1.000.000
```

Token suy nghĩ (thinking) cũng tính như token ra.

## Cửa sổ ngữ cảnh

Toàn bộ request (system, lịch sử, định nghĩa công cụ) cộng phần mô hình sắp viết phải nằm trong cửa sổ. Nhiều mô hình Claude hiện tại có cửa sổ 1 triệu token, nhưng nhiều hơn không tự động tốt hơn: càng dài càng tốn tiền và chất lượng có thể giảm. Vì vậy ứng dụng thường đặt **ngân sách** riêng và cắt lịch sử.

## Số trong bài này từ đâu

- So tiếng Việt và tiếng Anh: đo **thật** bằng tokenizer của `llama3.1:8b` và `qwen2.5-coder:1.5b-base` chạy trên Ollama, lưu trong `token_counts.json`. Đây không phải tokenizer của Claude.
- `count_tokens` và `usage` trong `usage_demo.py`: từ server giả `fake_claude.py` (ước lượng 4 ký tự một token, `usage` viết sẵn).
- Giá: trang giá chính thức, xem ngày 2026-12-23. Giá đổi, hãy xem lại trước khi dùng.

Cài: `pip install -r requirements.txt`. Đo lại: `python3 measure_tokens.py` khi Ollama đang chạy và đã có hai mô hình.

# Ví dụ

## Ví dụ mẫu (I Do): tiếng Việt tốn hơn bao nhiêu

`measure_tokens.py` gửi 6 cặp câu cùng nghĩa vào Ollama và đọc `prompt_eval_count`, trừ đi token mở đầu:

@@func measure_tokens.py count,main

`compare.py` đọc kết quả đã lưu:

@@code compare.py

@@out compare.py

Trên 6 cặp câu này, tiếng Việt tốn khoảng 1,5 lần token tiếng Anh cho cùng một ý. Phần lớn chênh lệch đến từ việc tiếng Việt cần nhiều "từ" hơn (mỗi âm tiết cách nhau một dấu cách) và có dấu. Đây là mẫu nhỏ và hai tokenizer cụ thể; muốn biết con số cho Claude và văn bản của bạn thì dùng `count_tokens`.

## Chi phí một tháng

@@code cost.py

@@out cost.py

Cùng khối lượng, ba mô hình chênh nhau 40 lần. Mô hình rẻ chỉ đáng dùng nếu nó làm được việc (bài `018-choosing-a-model`).

## Đếm trước, đọc sau

@@code usage_demo.py

@@out usage_demo.py

Số `count_tokens` và `usage` khác xa vì cả hai do server giả viết. Với API thật chúng gần nhau, và `usage` là con số bị tính tiền.

## Cắt lịch sử

@@code trim.py

@@out trim.py

`trim` bỏ từng **cặp** user, assistant cũ nhất, để danh sách vẫn mở đầu bằng `user`. Câu hỏi mới nhất luôn ở lại, kể cả khi một mình nó đã vượt ngân sách.

Hai lưu ý khi dùng thật. `count` ở đây là ước lượng; thay bằng `count_tokens`. Và nếu lịch sử chứa khối `thinking`, sửa phần đầu có thể làm API từ chối các khối đó; khi cắt, hãy bỏ các khối thinking và giữ phần chữ.

## Cùng làm (We Do): câu trả lời cũng chiếm chỗ

```python
def fits(input_tokens: int, max_tokens: int, context_window: int) -> bool:
    return ____ + ____ <= context_window
```

Gợi ý: cửa sổ phải chứa cả câu hỏi lẫn câu sắp viết.

Đáp án: `input_tokens`, `max_tokens`. Đây là cách tính chặt; API của các mô hình mới vẫn nhận request vượt tổng này và dừng với `stop_reason` là `model_context_window_exceeded` nếu thật sự hết chỗ.

## Tự làm (You Do)

1. `daily_cost(model, input_tokens, output_tokens, calls)`: chi phí một ngày.
2. `cheapest(models, input_tokens, output_tokens)`: tên mô hình rẻ nhất cho khối lượng đó.
3. `fits(...)` như phần trên.
4. `trim_keep_first(messages, budget, count)`: giống `trim` nhưng luôn giữ cặp đầu tiên.

Lời giải:

@@code answers.py

Chúng được kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Coi một từ là một token.**

@@code misconception_words.py

@@out misconception_words.py

Ngân sách tính kiểu này sẽ thiếu. Sửa: đếm bằng công cụ của đúng mô hình.

**Chỉ tính tiền đầu vào.**

@@code misconception_input_only.py

@@out misconception_input_only.py

Đầu ra ít token hơn nhưng giá mỗi token gấp 5.

**Giữ "n tin gần nhất".**

@@code misconception_slice.py

@@out misconception_slice.py

Điều quan trọng nhất (dị ứng đậu phộng) đã bị cắt, và mô hình không còn cách nào biết. Sửa: thông tin phải luôn có thì đặt vào `system`, hoặc giữ riêng như `trim_keep_first`.

**Tra giá mô hình không có trong bảng.**

@@code broken_unknown_model.py

@@out broken_unknown_model.py

Báo lỗi ở đây là đúng: thà dừng còn hơn tính bằng giá đoán.

# Tóm tắt

- Token do tokenizer quyết định; đếm bằng `count_tokens` của đúng mô hình.
- Đo trên mẫu này, tiếng Việt tốn khoảng 1,5 lần token tiếng Anh.
- Chi phí = token vào × giá vào + token ra × giá ra.
- Cắt lịch sử theo cặp, giữ câu mới nhất, và cất riêng điều không được quên.

Bài tiếp theo: `016-prompting-in-code`, viết prompt thành code có phiên bản.
=====QUIZ
# Quiz: Token và chi phí

Trả lời mà không mở lại bài.

1. Vì sao không dùng tokenizer của mô hình khác để đếm token cho Claude?
2. `count_tokens` và `response.usage` khác nhau thế nào về độ tin cậy?
3. 3.000 token vào, 1.000 token ra, giá 2 và 10 USD mỗi triệu. Một lượt bao nhiêu tiền?
4. Vì sao lượt trò chuyện thứ 20 đắt hơn lượt đầu dù câu hỏi ngắn?
5. Cắt lịch sử bằng `history[-3:]` có thể mất gì?
6. Vì sao `trim` bỏ từng cặp thay vì từng tin?
7. Ngoài câu hỏi, còn gì phải nằm trong cửa sổ ngữ cảnh?
8. Trên mẫu trong bài, tiếng Việt tốn hơn tiếng Anh khoảng mấy lần? Con số này đúng cho Claude không?

<details><summary>Đáp án gợi ý</summary>

1. Mỗi mô hình cắt khác nhau, con số sẽ sai.
2. `count_tokens` là ước lượng trước khi gửi; `usage` là số thực dùng để tính tiền.
3. (3000 × 2 + 1000 × 10) / 1.000.000 = 0,016 USD. Hay quên phần đầu ra.
4. Cả lịch sử được gửi lại mỗi lượt.
5. Thông tin ở đầu hội thoại, ví dụ dị ứng hay yêu cầu định dạng.
6. Để danh sách vẫn mở đầu bằng `user` và giữ đúng cặp hỏi đáp.
7. `system`, lịch sử, định nghĩa công cụ, và phần mô hình sắp viết.
8. Khoảng 1,5 lần với hai tokenizer đã đo; chưa đo cho Claude.

</details>
