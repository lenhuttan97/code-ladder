title: Mẫu thiết kế agent: chọn cái đơn giản nhất đủ dùng
+ https://www.anthropic.com/engineering/building-effective-agents  # workflow và agent, năm mẫu, nguyên tắc đơn giản (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt workflow (đường đi do code định) với agent (đường đi do mô hình chọn).
2. Viết chaining, routing, chạy song song và điều phối bằng code thuần.
3. Ước lượng cái giá của mỗi mẫu bằng số lượt gọi.
4. Chọn mẫu đơn giản nhất đủ cho một việc.

# Giải thích

Bài `029-agent-loop` viết vòng lặp để mô hình tự quyết bước tiếp theo, và `034-context-engineering` giữ context của vòng đó gọn. Nhưng nhiều việc không cần mô hình quyết gì cả: các bước đã biết trước, chỉ cần gọi mô hình vài lần theo đúng thứ tự.

## Năm mẫu workflow và agent

| Mẫu | Đường đi | Dùng khi |
|---|---|---|
| **Chaining** | Bước A, kiểm tra, bước B | Việc tách được thành bước cố định |
| **Routing** | Phân loại, rồi chọn một nhánh | Có vài loại đầu vào cần cách làm khác nhau |
| **Song song** | Chia phần, hoặc bỏ phiếu | Các phần độc lập, hoặc cần chắc hơn |
| **Orchestrator-workers** | Một mô hình chia việc, nhiều worker làm | Không biết trước có những việc con nào |
| **Evaluator-optimizer** | Viết, chấm, sửa, lặp | Tiêu chí rõ và góp ý thật sự làm bản tốt hơn |
| **Agent** | Mô hình tự chọn từng bước | Không định trước được đường đi |

**Nhiều agent** là khi các worker trong mẫu điều phối tự là agent, mỗi cái có context và công cụ riêng. Nó đắt nhất và khó gỡ lỗi nhất.

Nguyên tắc: bắt đầu bằng **một lượt gọi**. Chỉ thêm độ phức tạp khi bộ đánh giá cho thấy cần. Mỗi lượt thêm là thêm tiền, độ trễ, và một chỗ có thể sai.

## Số trong bài từ đâu

Mọi câu trả lời đến từ server giả `fake_claude.py`, nên bài cho thấy **luồng điều khiển** và số lượt gọi, không cho biết mẫu nào trả lời hay hơn. Muốn biết thì dùng bộ đánh giá như `020-first-eval`. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): năm cách đi

`llm.py` gói một lượt gọi:

@@code llm.py

`patterns.py`:

@@code patterns.py

`demo.py`:

@@code demo.py

@@out demo.py

Từng quyết định:

- **Cổng** trong `chain` là code thường. Kiểm được bằng code thì đừng hỏi mô hình.
- `route` không tin nhãn lạ. Lối ra là người, không phải đoán tiếp.
- `parallel_checks` coi mọi thứ khác `no` là có vấn đề: nghi thì chặn.
- `orchestrate` cắt kế hoạch ở `max_workers`. Mô hình đề xuất, code giữ trần.
- Orchestrator tốn 5 lượt cho một câu trả lời; một lượt gọi có thể đã đủ cho việc báo giá này. Đó là lý do chọn mẫu theo nhu cầu.

## Cùng làm (We Do): bỏ phiếu

```python
def majority(answers: list[str], expected: str = "yes") -> bool:
    return sum(a.strip().lower() == ____ for a in answers) * ____ > len(____)
```

Gợi ý: "quá nửa", không phải "ít nhất nửa".

Đáp án: `expected`, `2`, `answers`.

## Tự làm (You Do)

1. `route_by_rules(message)`: phân loại bằng từ khóa, không gọi mô hình.
2. `majority(answers, expected)`: quá nửa phiếu.
3. `evaluate_and_improve(client, task, max_rounds)`: viết, chấm, sửa; trả bản cuối và số vòng chấm.
4. `cheapest_pattern(steps_known, needs_specialists, independent_parts)`: chọn mẫu.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Số phiếu chẵn.**

@@code misconception_vote_even.py

@@out misconception_vote_even.py

Hòa mà vẫn tính là "yes". Sửa: số phiếu lẻ, và đòi quá nửa.

**Thêm bước mà không tính tiền.**

@@code misconception_cost.py

@@out misconception_cost.py

Số token mỗi lượt là giả định, nhưng tỉ lệ thì rõ: sáu lượt là sáu lần tiền. Sửa: đo chất lượng tăng bao nhiêu trước khi trả giá đó.

**Tin kế hoạch của mô hình là JSON.**

@@code broken_plan.py

@@out broken_plan.py

Sửa: dùng structured outputs (bài `017-structured-output`) cho bước lập kế hoạch, và xử lý khi vẫn sai.

# Tóm tắt

- Workflow khi biết trước các bước; agent khi không.
- Chaining có cổng, routing có lối ra cho nhãn lạ, song song để độc lập hoặc bỏ phiếu.
- Orchestrator chia việc lúc chạy; code vẫn giữ trần.
- Mỗi lượt thêm phải đáng tiền trên bộ đánh giá.

Bài tiếp theo: `036-agent-evals`, đo cả kết quả lẫn đường đi của agent.
=====QUIZ
# Quiz: Mẫu thiết kế agent

Trả lời mà không mở lại bài.

1. Workflow và agent khác nhau ở chỗ nào?
2. Khi nào routing đáng dùng hơn một prompt dài?
3. Cổng trong chaining để làm gì?
4. Hai biến thể của chạy song song?
5. Orchestrator khác chia phần song song ở đâu?
6. Vì sao số phiếu nên lẻ?
7. Một việc đúng 95% bằng một lượt gọi. Có nên thêm evaluator-optimizer?
8. Nêu một giới hạn mà code, không phải mô hình, phải giữ.

<details><summary>Đáp án gợi ý</summary>

1. Workflow: code định đường đi. Agent: mô hình chọn bước.
2. Khi các loại đầu vào cần chỉ dẫn khác nhau, và tối ưu loại này không làm hỏng loại kia.
3. Chặn kết quả hỏng trước khi tốn bước sau.
4. Chia phần và bỏ phiếu.
5. Các việc con do mô hình quyết lúc chạy, không cố định trong code.
6. Để không hòa.
7. Chỉ khi 5% còn lại đáng tiền và đo được là vòng sửa làm tốt hơn.
8. Số worker, số vòng, số bước, chi phí.

</details>
