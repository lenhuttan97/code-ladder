title: "Dạy lại: giải thích một agent cho người mới"
+ https://www.anthropic.com/engineering/building-effective-agents  # agent dùng công cụ trong vòng lặp, lấy kết quả từ môi trường, cần điều kiện dừng

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn **một** ý để dạy và viết mục tiêu quan sát được.
2. Dựng một ví dụ nhỏ mà người mới đoán được từng bước.
3. Dùng câu hỏi dự đoán để phát hiện hiểu sai.
4. Sửa bài giảng dựa trên câu trả lời của người học thật.

# Giải thích

Bạn đã đi từ gọi API (013) tới attention (044) và chọn kiến trúc (050). Dạy lại là phép thử cuối: chỗ nào bạn không giải thích được bằng ví dụ nhỏ, chỗ đó bạn chưa chắc.

## 1. Chọn hẹp

"Dạy về agent" quá rộng. "Ai chạy công cụ trong vòng lặp agent" dạy được trong 15 phút. Mục tiêu nên là việc người học **làm** được: vẽ, đoán, sửa, không phải "hiểu".

## 2. Ví dụ đoán được

Mô hình thật trả lời khác nhau mỗi lần và cần khóa API. Với bài đầu tiên, hãy thay nó bằng vài luật cố định, và **nói rõ đó là giả**. Người học tập trung vào vòng lặp, là thứ bạn đang dạy.

## 3. Hỏi trước khi cho xem

Dừng trước mỗi bước và hỏi "bạn nghĩ chuyện gì xảy ra tiếp?". Câu đoán sai cho bạn biết người học đang tin gì.

## 4. Đo, rồi sửa

Sau bài, cho một câu áp dụng mới. Câu nhiều người sai là chỗ bài giảng cần sửa, không phải lỗi của người học.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (chỉ cần Python).

## Ví dụ mẫu (I Do): bài giảng 15 phút về agent

Đối tượng: biết Python cơ bản. Ý duy nhất: **mô hình chỉ đề nghị, chương trình mới làm**.

Mở đầu bằng tình huống: khách hỏi shop còn vở không. Mô hình không biết kho. Nó chỉ có thể **xin** chương trình tra giúp.

@@code agent.py

`scripted_model` đứng thế mô hình thật. Trước khi chạy, hỏi người học: vở có 0 cái, bước tiếp theo sẽ là gì?

@@code demo_agent.py

@@out demo_agent.py

Chỉ vào từng dòng và hỏi "ai làm việc này?". Mô hình chọn công cụ và viết câu trả lời; hàm `check_stock` chạy trong chương trình của bạn.

Ý thứ hai, chỉ nói khi ý đầu đã chắc: vòng lặp cần giới hạn.

@@code demo_limit.py

@@out demo_limit.py

Kế hoạch của buổi học viết ra trước, rồi soát:

@@code plan.py

@@code demo_plan.py

@@out demo_plan.py

Bản nháp bị bắt vì mục tiêu "hiểu agent" không quan sát được, thiếu phần người học làm, và nhồi sáu thuật ngữ.

## Cùng làm (We Do): viết lại mục tiêu

Sửa ba mục tiêu này thành việc quan sát được:

```text
"Hiểu RAG"           → "____ hai bước của RAG và chỉ ra bước nào sai khi câu trả lời thiếu căn cứ"
"Nắm được token"     → "____ số token của một câu, rồi kiểm bằng API đếm token"
"Biết về attention"  → "____ trọng số của ba token với số cho sẵn"
```

Gợi ý: bắt đầu bằng một động từ người khác nhìn thấy được.

Đáp án có thể là: `vẽ`, `ước lượng`, `tính`.

## Tự làm (You Do)

1. `run_safely(decision, allowed)`: chỉ chạy công cụ trong danh sách cho phép. Dùng nó để dạy vì sao không chạy bất cứ gì mô hình xin.
2. `tools_used(history)`: danh sách mặt hàng đã tra, để so với dự đoán của người học.
3. `score_answers(expected, given)`: tỷ lệ đúng và câu cần dạy lại.
4. Capstone: chọn transformer, RAG hoặc agent. Viết `PLAN` và ví dụ chạy được, dạy cho **một người thật**, ghi lại câu họ đoán sai, sửa bài một lần.

Lời giải bài 1 đến 3 (`solutions.py`, được test trong `test_teaching.py`):

@@code solutions.py

Bài 4 tự chấm theo bảng này:

| Câu hỏi | Đạt khi |
|---|---|
| Có một ý chính? | nói được trong một câu |
| Người học làm gì đó? | đoán, chạy, hoặc sửa code |
| Phần giả lập có nói rõ? | người học biết đâu không phải mô hình thật |
| Có bằng chứng học được? | làm đúng một câu áp dụng mới |

Gợi ý cho hai chủ đề còn lại: RAG thì dùng ba đoạn chính sách và tìm từ khóa (bài 050); transformer thì dùng ba token tính tay (bài 044).

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **"Mô hình tự chạy hàm".** Bỏ hàm khỏi chương trình thì vòng lặp hỏng: mô hình chỉ đưa ra tên và tham số.
2. **Tin công cụ soát bài.** Kế hoạch dạy điều sai vẫn qua mọi kiểm tra về hình thức. Đưa nội dung cho người khác đọc và chạy lại mọi ví dụ.
3. **Dạy quá nhiều.** Sáu thuật ngữ trong 15 phút thì người học không giữ được cái nào.
4. **Để người giả thành người thật.** Không nói mô hình là giả, người học tưởng mô hình thật luôn đi đúng ba bước.
5. **Hỏi "hiểu chưa?".** Ai cũng gật. Hỏi một câu phải đoán hoặc làm.

# Tóm tắt

- Một buổi, một ý, mục tiêu quan sát được.
- Ví dụ nhỏ, đoán được, nói rõ phần giả.
- Hỏi dự đoán trước khi cho xem.
- Câu người học sai chỉ ra chỗ cần sửa bài.

Đây là bài cuối của track. Bước tiếp theo là dạy thật.
=====QUIZ
# Quiz: dạy lại

Trả lời mà không mở lại bài.

1. Viết một mục tiêu quan sát được cho bài về vòng lặp agent.
2. Trong vòng lặp, ai chạy công cụ?
3. Vì sao bài đầu nên dùng mô hình giả? Điều kiện đi kèm là gì?
4. Câu hỏi dự đoán giúp gì cho người dạy?
5. Vòng lặp không có giới hạn bước thì rủi ro gì?
6. 7 trên 10 người trả lời sai cùng một câu. Bạn làm gì?
7. Vì sao công cụ soát kế hoạch không đủ?
8. Giải thích "KV cache" cho người mới trong hai câu.

<details><summary>Đáp án gợi ý</summary>

1. Ví dụ: "vẽ vòng lặp và chỉ ra bước nào do chương trình làm".
2. Chương trình; mô hình chỉ đề nghị. Sai thường gặp: mô hình.
3. Đoán được và không cần khóa; phải nói rõ đó là giả.
4. Lộ ra niềm tin sai trước khi nó bám rễ.
5. Lặp mãi, tốn tiền.
6. Sửa phần giải thích hoặc ví dụ của ý đó rồi hỏi lại.
7. Nó chỉ kiểm hình thức, không kiểm nội dung đúng hay sai.
8. Ví dụ: "Khi viết từng chữ, mô hình cần nhìn lại mọi chữ trước. Nó ghi sẵn phần đã tính của các chữ cũ để khỏi tính lại."

</details>
