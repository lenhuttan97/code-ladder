title: Đánh giá tự động: để mô hình chấm, và chấm người chấm
+ https://docs.ollama.com/api/chat  # mô hình cục bộ dùng làm người chấm

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lời dặn chấm có tiêu chí và đọc được phán quyết bằng code.
2. Đo độ khớp giữa bộ chấm và người: tỉ lệ khớp, kappa, hai loại lỗi.
3. Quyết định bộ chấm nào đủ tin để chạy tự động.
4. Chạy lại bộ đánh giá sau mỗi lần đổi lời dặn và xem từng ca.

# Giải thích

Bài 020 chấm bằng code: đúng khi đầu ra là một nhãn. Câu trả lời tự do thì "hai tuần" và "14 ngày" cùng đúng, so chuỗi chịu thua. Bài 027 đã gặp chuyện đó.

**LLM làm người chấm** (LLM grader): đưa câu hỏi, đáp án chuẩn và câu trả lời cho một mô hình, hỏi đạt hay không. Nhanh và rẻ hơn người, nhưng nó cũng là một mô hình, cũng sai. Trước khi tin, phải **đo nó với nhãn của người**.

Tài liệu của Anthropic về bộ đánh giá khuyên viết tiêu chí cụ thể, cho người chấm suy luận rồi mới ra phán quyết, và thử độ tin cậy trước khi dùng rộng. Họ cũng khuyên dùng mô hình chấm khác mô hình tạo ra câu trả lời.

## Ba con số

- **Tỉ lệ khớp**: bao nhiêu ca bộ chấm cho cùng nhãn với người.
- **Cohen's kappa**: phần khớp vượt quá mức may rủi. 1 là khớp hoàn toàn, 0 là không hơn đoán theo tỉ lệ nhãn, âm là tệ hơn đoán.
- **pass_sai** và **fail_sai**: cho qua câu sai, và đánh trượt câu đúng. Hai lỗi này có giá khác nhau.

# Ví dụ

## Ví dụ mẫu (I Do): 24 câu trả lời đã có nhãn

`cases.py` có 24 bộ (câu hỏi, đáp án chuẩn, câu trả lời, nhãn). Câu trả lời do người viết bài soạn: nhiều câu đúng bằng chữ khác, nhiều câu sai trông hợp lý. Nhãn được đặt **trước** khi chạy bộ chấm nào, và chỉ do một người chấm.

Ba lời dặn trong `prompts.py`:

- `vague`: "câu trả lời có tốt không".
- `rubric`: tiêu chí đạt và trượt, so với đáp án chuẩn, chỉ trả một từ.
- `steps`: liệt kê từng ý, rồi thông tin thừa, rồi mới `VERDICT:`.

Ở đây người chấm là `llama3.1:8b`; câu trả lời do người soạn, nên không có chuyện mô hình tự chấm bài mình.

@@code prompts.py

`record.py` đã chạy cả ba trên `llama3.1:8b` qua Ollama và lưu câu trả lời vào `grader_run.json`. Thêm một bộ chấm không dùng mô hình làm mốc:

@@func graders.py verdict,code_grader

`verdict` trả `None` khi không đọc được. Đừng đoán hộ mô hình: một phản hồi lạ là một lỗi cần đếm, không phải "fail".

@@func graders.py agreement,kappa,confusion

@@code report.py

@@out report.py

Kết quả xấu, và đó là điều bài cần cho bạn thấy:

- Không bộ chấm nào đáng tin để chạy một mình. Kappa cao nhất là 0.17, gần mức may rủi.
- Chấm bằng so con số còn **ngược chiều** (kappa âm): câu đúng viết "hai tuần" bị trượt, câu sai "14 ngày làm việc" lọt.
- `rubric` cho qua ít câu sai nhất (1) nhưng đánh trượt 9 trên 12 câu đúng, và có 2 phản hồi không đọc được.
- `steps` tốn nhiều chữ hơn mà khớp bằng `vague`.

Đây là một mô hình 8 tỷ tham số, chạy cục bộ, trên 24 ca tiếng Việt. Mô hình khác sẽ ra số khác, và bạn chỉ biết sau khi đo.

Xem cụ thể ca lệch, đừng chỉ nhìn con số:

@@code disagreements.py

@@out disagreements.py

Người chấm coi "năm cuốn" là 5 cuốn, "hai nghìn đồng" là 2.000 đồng, "một tuần" là 7 ngày. Mô hình chấm này không làm được điều đó, dù lời dặn nói dùng từ khác vẫn được. Ca 5 không đọc được vì mô hình chép lại câu trả lời trước khi viết `fail`.

## Chạy lại khi đổi lời dặn

`regression.py` so từng ca giữa hai lời dặn:

@@func regression.py compare

@@out regression.py

Mỗi lần đổi lời dặn vừa sửa được vài ca vừa làm hỏng vài ca. Từ `vague` sang `rubric`: sửa 4, hỏng 6. Điểm trung bình không cho bạn thấy việc đó; danh sách ca thì có.

## Cùng làm (We Do): chỉ tin khi đủ tốt

```python
def can_automate(grader):
    return kappa(grader) >= 0.6 and confusion(grader)["____"] == ____
```

Gợi ý: nếu bộ chấm dùng để chặn câu sai tới tay khách, loại lỗi nào không chấp nhận được?

Đáp án: `false_pass` và `0`. Với số ở trên, không bộ chấm nào qua được, và kết luận đúng là giữ người chấm. Ngưỡng 0.6 là lựa chọn của bạn, không phải hằng số; chốt nó trước khi xem số.

## Tự làm (You Do)

1. `majority(*verdict_lists)`: lấy phiếu đa số của nhiều bộ chấm.
2. `needs_human(first, second)`: ca nào hai bộ chấm lệch nhau thì chuyển người.
3. `gate(score_before, score_after, broken_cases)`: chỉ nhận thay đổi khi điểm không giảm và không làm hỏng ca nào.

Lời giải (`exercises.py`, kiểm tra bằng `test_graders.py`):

@@code exercises.py

# Lỗi hay gặp

**Coi mọi phản hồi là một trong hai nhãn.**

@@code broken_verdict.py

@@out broken_verdict.py

Mô hình không viết đúng một từ như bạn dặn, nên tra bảng bằng cả phản hồi bị `KeyError`. Tách nhãn bằng `verdict`, đếm số không đọc được.

**Chỉ nhìn tỉ lệ khớp.** Khi đa số ca là pass:

@@code misconception_accuracy.py

@@out misconception_accuracy.py

Khớp 0.90 mà không bắt được ca sai nào. Kappa bằng 0 nói đúng điều đó.

**Chỉnh lời dặn chấm trên chính bộ ca dùng để báo cáo.** Ba lời dặn ở bài được so trên cùng 24 ca; chọn bản tốt nhất rồi coi số của nó là độ tin cậy sẽ lạc quan quá. Giữ riêng một phần nhãn để đo lần cuối.

**Tin người chấm là LLM vì lời giải thích nghe hợp lý.** Lý do viết trôi chảy không chứng minh nhãn đúng. Chỉ nhãn của người làm được việc đó.

# Tóm tắt

- LLM grader phải được đo với nhãn của người trước khi dùng.
- Đọc kappa và hai loại lỗi, không chỉ tỉ lệ khớp.
- Phán quyết không đọc được là một loại lỗi, đếm riêng.
- Mỗi lần đổi lời dặn: chạy lại, xem ca sửa được và ca làm hỏng.

Bài tiếp theo: `033-mini-project-agent`, agent có công cụ, MCP server, giới hạn chi phí và bộ đánh giá.
=====QUIZ
# Quiz: Đánh giá tự động

Trả lời mà không mở lại bài.

1. Khi nào chấm bằng code không đủ?
2. Kappa bằng 0 nghĩa là gì?
3. Người chấm cho 18 pass, 2 fail. Bộ chấm luôn trả pass. Tỉ lệ khớp và kappa là bao nhiêu?
4. Bộ chấm dùng để chặn câu trả lời sai. `pass_sai` hay `fail_sai` nguy hiểm hơn?
5. Mô hình chấm trả "Câu này ổn". Code nên làm gì?
6. Vì sao nên bắt người chấm liệt kê từng ý trước khi ra phán quyết, và làm sao biết nó có giúp không?
7. Lời dặn mới tăng tỉ lệ khớp từ 0.70 lên 0.75 nhưng làm hỏng 3 ca. Bạn xem gì?
8. Vì sao nên giữ một phần ca không dùng khi chỉnh lời dặn?

<details><summary>Đáp án gợi ý</summary>

1. Khi nhiều cách viết đều đúng và không so chuỗi được.
2. Không hơn may rủi theo tỉ lệ nhãn. Sai hay gặp: "không khớp ca nào".
3. 0.90 và 0.
4. `pass_sai`: câu sai lọt tới người dùng.
5. Ghi là không đọc được, đếm riêng, chuyển người; không tự đoán.
6. Buộc nó đối chiếu trước khi kết luận; đo với nhãn người, so với bản không liệt kê.
7. Ba ca bị hỏng là loại gì; nếu là lỗi nghiêm trọng thì không nhận.
8. Để con số cuối không bị tối ưu theo chính những ca đó.

</details>
