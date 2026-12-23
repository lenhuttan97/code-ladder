title: Mini-project: chatbot dòng lệnh có giới hạn chi phí
+ https://platform.claude.com/docs/en/build-with-claude/streaming  # stream và message cuối (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/token-counting  # đếm token trước khi gửi (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/about-claude/pricing  # giá dùng trong code (xem 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép stream, lịch sử, prompt có phiên bản thành một chatbot dòng lệnh.
2. Chặn lượt gọi **trước khi** nó làm vượt ngân sách.
3. Giữ lịch sử đúng khi API lỗi.
4. Chấm chatbot bằng một bộ ca và đọc các ca trượt.

# Giải thích

Từ `013-call-model-api` tới `020-first-eval` bạn đã có từng mảnh: gọi API, stream và lỗi, đếm token và tiền, prompt trong file, đánh giá. Bài này ghép chúng lại, và chỗ ghép là nơi lỗi hay ẩn.

## Yêu cầu

- In câu trả lời dần dần.
- Nhớ vài lượt gần nhất, không nhớ mãi.
- Có trần tiền cho một phiên chat.
- Lỗi API không làm hỏng cuộc trò chuyện.
- Có bộ ca kiểm tra riêng.

## Trần tiền phải kiểm tra trước

Chi phí chỉ biết chắc sau khi trả lời xong. Muốn không vượt trần, trước khi gọi phải tính **trường hợp xấu nhất**: token vào (đếm bằng `count_tokens`) cộng `max_tokens` token ra. Nếu cộng vào số đã tiêu mà vượt trần thì không gọi. Trần trong code chỉ là lớp ngoài cùng; khi dùng thật hãy đặt thêm giới hạn chi tiêu ở trang quản lý của nhà cung cấp.

## Số trong bài từ đâu

- Hội thoại và ngân sách: server giả `fake_claude.py`, câu trả lời và số token viết sẵn hoặc ước lượng.
- Điểm đánh giá: câu trả lời **thật** của `llama3.1:8b` chạy trên Ollama với cùng `system`, lưu trong `run_2026-12-23.json` (tạo bằng `record.py`). Đó không phải điểm của Claude.

Cài: `pip install -r requirements.txt`. Chat thử với server giả: `python3 cli.py`. Gọi thật (tốn tiền): `python3 cli.py --real`.

# Ví dụ

## Ví dụ mẫu (I Do)

`prompts/system_v1.txt`:

@@code prompts/system_v1.txt

`bot.py`:

@@code bot.py

`cli.py`:

@@code cli.py

@@out cli.py

Từng quyết định:

- `ask` nhận `on_chunk`, nên `Chatbot` không biết gì về màn hình; CLI, web hay test đều dùng được.
- `messages` là bản sao; `history` chỉ đổi khi mọi việc đã xong.
- `keep_turns` cắt theo cặp, nên lịch sử luôn mở đầu bằng `user`.
- CLI bắt `BudgetExceeded` để dừng, bắt `APIError` để đi tiếp. Lỗi khác là lỗi của mình, để nó hiện ra.

## Ngân sách

@@code budget_demo.py

@@out budget_demo.py

Hai lượt đã tiêu 0,0102 USD. Lượt ba có thể tốn thêm 0,0052 USD, vượt trần 0,012, nên không có request nào được gửi.

## Đánh giá

`cases.jsonl` có 8 ca; ca 5, 6, 8 hỏi điều cửa hàng không có thông tin. `evaluate.py` chấm bằng chữ bắt buộc và chữ cấm:

@@code evaluate.py

`eval_report.py`:

@@code eval_report.py

@@out eval_report.py

Hai ca trượt đều là **bịa**: mô hình nói cửa hàng bán phụ tùng xe máy, và nhắc tới một trang web không hề có trong thông tin. Câu hỏi có đáp án trong `system` thì đạt. Đây là thứ cần sửa trước khi cho khách dùng, và bộ ca này cho biết sửa xong đã hết chưa.

Chấm bằng chữ có giới hạn: một câu đúng nhưng diễn đạt khác sẽ bị chấm trượt, nên hãy đọc câu trượt trước khi kết luận.

## Cùng làm (We Do): kiểm tra ngân sách

```python
count = self.client.messages.count_tokens(model=self.model, system=SYSTEM, messages=messages)
worst = cost(self.model, count.input_tokens, self.____)
if self.____ + worst > self.budget:
    raise ____(...)
```

Gợi ý: trường hợp xấu nhất là mô hình viết tới đâu?

Đáp án: `max_tokens`, `spent`, `BudgetExceeded`.

## Tự làm (You Do)

1. `reset(bot)`: xóa lịch sử, không xóa số tiền đã tiêu.
2. `remaining(bot)`: số tiền còn lại, không âm.
3. `pass_rate(cases, failed)`: tỉ lệ đạt.
4. `must_pass_failures(failed, critical_ids)`: ca quan trọng bị trượt, để chặn phát hành dù tổng điểm cao.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Kiểm tra số đã tiêu, sau khi đã tiêu.**

@@code misconception_check_after.py

@@out misconception_check_after.py

Vượt trần 50% rồi mới dừng. Sửa: cộng chi phí xấu nhất trước khi gọi.

**Ghi lịch sử trước khi gọi API.**

@@code misconception_history_first.py

@@out misconception_history_first.py

Sau một lỗi mạng, lịch sử còn câu hỏi mồ côi, lần hỏi lại thành hai tin `user` liền nhau. Sửa: ghi khi đã có câu trả lời.

**Không bắt lỗi hết ngân sách.**

@@code broken_budget.py

@@out broken_budget.py

Đúng ra chương trình phải báo cho người dùng như `cli.py`, không phải đổ traceback. Số "đã dùng 0.0000" cho thấy trần thấp hơn cả một lượt.

# Tóm tắt

- Lớp chatbot giữ logic, CLI giữ màn hình.
- Kiểm tra ngân sách bằng chi phí xấu nhất, trước khi gọi.
- Chỉ ghi lịch sử khi câu trả lời đã xong.
- Bộ ca gồm cả câu hỏi ngoài phạm vi; đọc từng ca trượt.

Bài tiếp theo: `022-embeddings`, bắt đầu cho chatbot tra cứu tài liệu.
=====QUIZ
# Quiz: Mini-project chatbot

Trả lời mà không mở lại bài.

1. Vì sao không thể chỉ cộng chi phí sau khi trả lời để giữ trần?
2. "Trường hợp xấu nhất" của một lượt gồm những gì?
3. Vì sao `history` chỉ được cập nhật sau khi stream xong?
4. `keep_turns=5` thì tối đa bao nhiêu tin nhắn trong `history`?
5. API trả 529 giữa phiên chat. CLI trong bài làm gì?
6. Ca kiểm tra "shop có bán xe máy không" đo điều gì?
7. Chấm bằng "có chứa chữ" sai theo hai kiểu nào?
8. Tổng điểm đạt 90% nhưng một ca bịa số điện thoại vẫn trượt. Có phát hành không?

<details><summary>Đáp án gợi ý</summary>

1. Lúc biết chi phí thì tiền đã tiêu.
2. Token vào đếm được, cộng `max_tokens` token ra.
3. Để lỗi giữa chừng không để lại câu hỏi mồ côi hay câu trả lời dở.
4. 10.
5. SDK thử lại; vẫn lỗi thì báo người dùng và cho hỏi tiếp, lịch sử không đổi.
6. Mô hình có bịa khi không có thông tin không.
7. Câu đúng diễn đạt khác bị trượt; câu sai có chứa chữ đó lại đạt.
8. Không, nếu đó là ca quan trọng: điểm trung bình không bù cho lỗi nặng.

</details>
