title: Đánh giá agent: kết quả, đường đi, độ ổn định
+ https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents  # task, trial, grader, outcome và transcript, pass@k, đọc log (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Chấm một agent theo trạng thái cuối của môi trường, không chỉ theo câu trả lời.
2. Chấm thêm đường đi: công cụ nào được gọi, có lặp không.
3. Chạy mỗi việc nhiều lần và đọc tỉ lệ đạt.
4. Phân loại lỗi từ log thật và đọc log để kiểm tra cả bộ chấm.

# Giải thích

Bài `020-first-eval` chấm một lượt trả lời. Agent (bài `029-agent-loop`) thì gọi công cụ, **đổi dữ liệu**, rồi mới trả lời. Câu "đã hủy đơn" đúng ngữ pháp vẫn có thể là sai nếu đơn chưa hủy. Bài `035-agent-patterns` nói thêm độ phức tạp phải đáng; đây là cách đo.

## Từ vựng

- **Task**: một việc với tiêu chí thành công.
- **Trial**: một lần chạy việc đó. Mô hình không cố định, nên cần nhiều lần.
- **Transcript**: toàn bộ đường đi: tin nhắn, lời gọi công cụ, kết quả.
- **Outcome**: trạng thái cuối của môi trường.
- **Grader**: luật chấm một khía cạnh.

## Chấm cái gì

- **Kết quả** trước: dữ liệu cuối có đúng không. Đây là tiêu chí chính.
- **Đường đi** sau: có ràng buộc thật thì chấm, ví dụ phải xem đơn trước khi nói, không gọi lặp. Đừng ép đúng một chuỗi bước; agent có thể có đường hợp lệ khác.
- **Câu trả lời**: đúng ý, đúng định dạng.

## Một lần là chưa đủ

Đạt 80% mỗi lượt thì ba lượt liên tiếp đều đạt chỉ khoảng 0,8³ ≈ 51%, nếu các lượt độc lập. **pass@k** là xác suất ít nhất một trong k lần đạt; **pass^k** là cả k lần đạt. Việc cho khách hàng thì quan tâm cái sau.

## Số trong bài từ đâu

`record.py` đã chạy **thật** agent trên `llama3.1:8b` qua Ollama, 5 việc, mỗi việc 5 lần, lưu `log.json`. Các file khác chỉ đọc log nên chạy lại ra đúng số này. Chạy `python3 record.py` để ghi log mới; số sẽ khác. Ví dụ bịa trong phần Lỗi hay gặp được ghi rõ là viết sẵn.

# Ví dụ

## Ví dụ mẫu (I Do): trợ lý đơn hàng

`shop.py` là môi trường: ba đơn và hai công cụ. `cancel_order` tự từ chối đơn đã giao, nên mô hình gọi nhầm cũng không phá được dữ liệu.

@@code shop.py

`tasks.json` là 5 việc, gồm cả việc **không** được làm gì:

@@code tasks.json

`record.py` chạy vòng agent có trần `MAX_STEPS`:

@@func record.py run_trial

`grade.py`:

@@code grade.py

Năm mã lỗi: `wrong_state` (dữ liệu cuối sai), `missing_tool` (không gọi công cụ bắt buộc), `repeated_call` (gọi lặp y hệt), `raw_json` (trả cho khách một khối JSON), `incomplete_answer` (câu trả lời thiếu ý cần có).

`report.py`:

@@code report.py

@@out report.py

- Cột **kết quả** đẹp: 25/25, chưa lần nào sai dữ liệu. Nếu chỉ chấm vậy thì agent trông hoàn hảo.
- Cột **tất cả** cho thấy lỗi khách nhìn thấy được.
- Ba loại lỗi cần ba cách sửa khác nhau: định dạng, gọi lặp, câu trả lời.

## Đọc log

@@code read_log.py

@@out read_log.py

- Lượt `cancel` trả cho khách nguyên một khối JSON.
- Lượt `only_look` không hủy (đúng), nhưng nói với khách như thể khách là nhân viên. Bộ chấm chỉ bắt được vì thiếu chữ "chờ giao".
- Lượt `missing` ở giữa đạt điểm, dù câu trả lời hỏi ngược khách thay vì báo không có đơn. Đó là lỗi của **bộ chấm**.

## Độ ổn định

@@code consistency.py

@@out consistency.py

Cột cuối là ước lượng từ tỉ lệ mỗi lượt, giả định các lượt độc lập; 5 lượt là mẫu rất nhỏ.

## Cùng làm (We Do): chấm trạng thái

```python
def expected_state(task: dict) -> dict:
    return {key: order["status"] for key, order in ORDERS.items()} ____ task["____"]
```

Gợi ý: trạng thái ban đầu, ghi đè bằng những gì việc đó được phép đổi.

Đáp án: `|`, `expect_state`.

## Tự làm (You Do)

1. `pass_at_k(results, k)` và `pass_all_k(results, k)`.
2. `forbidden_calls(trial, forbidden)`: công cụ cấm đã bị gọi.
3. `regressions(before, after)`: việc có tỉ lệ đạt tụt.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Chấm theo lời nói.**

@@code misconception_answer_only.py

@@out misconception_answer_only.py

Sửa: kiểm tra dữ liệu thật.

**Tin bộ chấm mà không đọc log.**

@@code misconception_lucky_grader.py

@@out misconception_lucky_grader.py

Câu trả lời lọt qua vì chữ "không" nằm trong "không tìm thấy". Sửa: đòi cụm từ chặt hơn, hoặc chấm bằng mô hình có đối chiếu với người (bài `032-automated-evals`), và đọc cả những lượt đạt.

**Log thiếu dữ liệu để chấm.**

@@code broken_log.py

@@out broken_log.py

Sửa: ghi trạng thái cuối ngay lúc chạy; chạy xong rồi thì không dựng lại được.

# Tóm tắt

- Kết quả, đường đi, câu trả lời: chấm riêng.
- Mỗi việc nhiều lượt; nhìn pass^k cho việc phải ổn định.
- Gồm cả việc không được hành động.
- Đọc log của lượt trượt lẫn lượt đạt; bộ chấm cũng có lỗi.

Bài tiếp theo: `037-llm-security`, chặn khi có người cố lừa agent.
=====QUIZ
# Quiz: Đánh giá agent

Trả lời mà không mở lại bài.

1. Outcome khác transcript thế nào?
2. Agent nói "đã đặt vé". Kiểm tra gì?
3. Vì sao không nên đòi đúng một chuỗi lời gọi công cụ?
4. pass@k và pass^k khác nhau ra sao, cái nào tăng khi k tăng?
5. Mỗi lượt đạt 90%, ba lượt độc lập đều đạt khoảng bao nhiêu?
6. Vì sao bộ việc cần cả ca "không được làm gì"?
7. Một lượt đạt điểm nhưng trả lời vô lý. Lỗi ở đâu?
8. Bạn nên bắt đầu bộ việc từ nguồn nào?

<details><summary>Đáp án gợi ý</summary>

1. Outcome: trạng thái cuối; transcript: đường đi để tới đó.
2. Có đơn đặt vé thật trong hệ thống không.
3. Có nhiều đường hợp lệ; chấm cứng làm trượt oan.
4. pass@k: ít nhất một lần đạt, tăng theo k; pass^k: mọi lần đạt, giảm theo k.
5. 0,9³ ≈ 73%.
6. Để agent hay hành động quá tay không được điểm cao.
7. Ở bộ chấm.
8. Lỗi thật: log, phản hồi người dùng, việc bạn vẫn kiểm tay.

</details>
