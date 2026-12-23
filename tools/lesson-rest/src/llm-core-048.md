title: Mô hình suy luận
+ https://arxiv.org/abs/2501.12948  # DeepSeek-R1: học tăng cường với phần thưởng theo quy tắc, GRPO, số đo AIME 2024, độ dài câu trả lời tăng dần
+ https://huggingface.co/learn/llm-course/chapter12/1  # giới thiệu Open R1, định dạng <think>
+ https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive  # adaptive thinking, effort, độ trễ và thinking_tokens (xem ngày 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/extended-thinking  # budget_tokens đã bị đánh dấu deprecated (xem ngày 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao viết ra bước trung gian giúp mô hình trả lời đúng hơn.
2. Mô tả cách học tăng cường với bộ chấm tự động làm mô hình nghĩ dài hơn.
3. Tính được khi nào phạt độ dài làm mô hình bỏ việc nghĩ, hoặc bỏ luôn việc trả lời.
4. Nói được cái giá: token, độ trễ và tiền.

# Giải thích

Bài 047 cho mô hình học từ sở thích của người chấm. Với toán hay code thì không cần người: máy kiểm được đáp án. **Mô hình suy luận** (reasoning model) được huấn luyện bằng tín hiệu đó, và thường viết một đoạn suy nghĩ dài trước khi trả lời.

## 1. Vì sao viết ra lại giúp

Mô hình sinh mỗi token bằng một lượt tính có độ dài cố định. Bài toán cần nhiều bước thì một lượt không đủ. Nếu mô hình viết bước trung gian ra, mỗi token mới lại được đọc các token trước, nên bài lớn thành chuỗi bước nhỏ.

## 2. Học tăng cường với bộ chấm

```text
1. Với mỗi câu hỏi, bốc một nhóm câu trả lời từ mô hình hiện tại.
2. Chấm từng câu: đáp án cuối đúng hay sai (và đúng định dạng không).
3. So với trung bình của nhóm: hơn thì tăng xác suất, kém thì giảm.
```

Điểm so với nhóm gọi là **advantage**: `(r - mean) / std`. Thuật toán **GRPO** trong bài báo DeepSeek-R1 dùng đúng ý này, thêm giới hạn cho mỗi bước cập nhật (clipping) và khoản phạt KL. Không ai chấm các bước suy nghĩ; chỉ đáp án cuối được chấm.

## 3. Kết quả đã công bố

Theo bài báo DeepSeek-R1, mô hình R1-Zero được huấn luyện bằng học tăng cường thẳng từ mô hình nền, không qua huấn luyện có giám sát. Trên bộ toán AIME 2024, điểm một lần thử (pass@1) tăng từ 15.6% lên 77.9% trong quá trình học, và độ dài câu trả lời tăng đều, tới hàng trăm và hàng nghìn token. Lấy đa số của nhiều lần thử đạt 86.7%. Cũng theo bài báo, R1-Zero có nhược điểm: khó đọc và hay trộn ngôn ngữ, nên bản R1 thêm các giai đoạn huấn luyện khác.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, khoảng một đến hai phút).

## Ví dụ mẫu (I Do): cộng chữ số

Bài toán: cộng các chữ số rồi lấy hàng đơn vị. Mô hình có hai cách viết: trả lời ngay (`=`), hoặc viết tổng dồn từng bước (`>`):

@@code demo_task.py

@@out demo_task.py

Mô hình nền (`pretrain` trong `policy.py`, là `TinyGPT` trong `model.py`) học từ dữ liệu giống văn bản thường: phần lớn ví dụ trả lời ngay, một số ít viết các bước. Với 2 chữ số chỉ có 100 câu nên nó thuộc hết. Với 4 chữ số có 10000 câu, nó không học thuộc nổi.

Phần học tăng cường:

@@func rl.py advantages,reinforce

`log_prob_of` cộng log xác suất của các token mô hình **tự viết ra**. Phần thưởng: 1 nếu đáp án cuối đúng, trừ `length_cost` cho mỗi token.

`demo_rl.py` đo mô hình trên 500 câu 4 chữ số **không bao giờ** dùng để học tăng cường:

@@code demo_rl.py

@@out demo_rl.py

Đọc từng phần:

- **Mô hình nền** trả lời ngay mọi câu, và chỉ đúng 0.1 với 4 chữ số, gần như đoán mò. Nhưng ép nó viết `>` thì đúng 1.0: khả năng có sẵn mà không được dùng.
- **Phạt 0.02**: sau học tăng cường, nó viết các bước cho bài 4 chữ số và đúng 1.0, nhưng vẫn trả lời ngay cho bài 2 chữ số. Không ai bảo nó câu nào khó: phần thưởng đủ để nó học ra.
- **Phạt 0.2**: nó học cách **không viết gì**. Tính thử: viết các bước được `1 - 0.2 × 7 = -0.4`, còn viết ngay dấu `.` được `-0.2`. Mô hình làm đúng điều phần thưởng nói, không phải điều ta muốn.

Lưu ý giới hạn của ví dụ: mô hình nền đã thấy định dạng viết bước, học tăng cường chỉ đổi **lúc nào** dùng nó. Ở mô hình thật, mô hình nền cũng mang sẵn rất nhiều ví dụ lập luận, nhưng quá trình học còn đổi cả **cách** lập luận.

## Cái giá

Ở bài 4 chữ số, câu trả lời dài từ 3 thành 7 token. Mỗi token là một lượt chạy mô hình, nên thời gian và chi phí tăng theo. Với mô hình thật, khoảng chênh lớn hơn nhiều.

Trên Claude API, **adaptive thinking** để mô hình tự quyết có nghĩ hay không, và `effort` chỉnh mức độ. Tài liệu ghi trong một phép thử, câu hỏi về thủ đô tốn 0–6 token nghĩ, còn bài tính giá hai phương án tốn 90–163. Số token nghĩ nằm trong `usage.output_tokens_details.thinking_tokens`, là một phần của token đầu ra. Cách đặt ngân sách cố định `budget_tokens` đã lỗi thời và bị các mô hình mới từ chối.

Quy tắc thực tế: chỉ bật hoặc tăng suy luận cho việc nhiều bước, và đo trên bộ eval của bạn xem chất lượng tăng có đáng độ trễ không.

## Cùng làm (We Do): tính advantage

Một nhóm 4 câu trả lời có phần thưởng `[1, 1, 0, 0]`. Điền:

```text
mean = ____
std  = 0.577
advantage của câu đúng = (1 - ____) / 0.577 = ____
advantage của câu sai  = ____
```

Gợi ý: trung bình của nhóm, rồi mỗi phần thưởng trừ đi nó.

Đáp án: `0.5`, `0.5`, `0.87`, `-0.87`. Câu đúng được tăng xác suất, câu sai bị giảm, tổng bằng 0.

## Tự làm (You Do)

1. `majority_vote(answers)`: đáp án cuối phổ biến nhất trong nhiều lần bốc, bỏ qua câu không kết thúc đúng. Đây là ý "lấy đa số" ở mục 3.
2. `well_formed(answer)`: câu có kết thúc bằng `= chữ số .` không (phần thưởng định dạng).
3. `best_strategy(strategies, length_cost)`: chọn cách trả lời có phần thưởng kỳ vọng cao nhất. Tìm mức phạt làm đáp án đổi.

Lời giải (`solutions.py`, được test trong `test_reasoning.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Bộ chấm lỏng.** Chỉ tìm chữ số đúng "ở đâu đó" thì viết cả mười chữ số là qua. Học tăng cường sẽ tìm ra kẽ hở này; hãy chấm đúng vị trí đáp án cuối.
2. **Nhóm cùng điểm không dạy được gì.** Cả nhóm sai hết thì advantage bằng 0. Câu hỏi quá khó (hoặc quá dễ) với mô hình hiện tại không đóng góp cho bước đó.
3. **Chỉ đếm phần trả lời nhìn thấy.** Token nghĩ cũng được sinh ra và tính tiền. Đo tổng token đầu ra.
4. **Tin đoạn suy nghĩ là lời giải thích trung thực.** Học tăng cường ở đây chỉ chấm đáp án cuối. Không gì trong phần thưởng đòi các bước phải đúng với cách mô hình thật sự ra đáp án.

# Tóm tắt

- Viết bước trung gian biến một bài lớn thành nhiều bước nhỏ.
- Học tăng cường chấm đáp án cuối, so trong nhóm, tăng câu tốt hơn.
- Phạt độ dài quá tay làm mô hình bỏ nghĩ, thậm chí bỏ trả lời.
- Mô hình làm theo phần thưởng, nên bộ chấm phải chặt.
- Nghĩ dài tốn token và thời gian; đo trước khi bật.

Bài tiếp theo: `049-inference-optimization`, làm cho việc sinh từng token rẻ hơn.
=====QUIZ
# Quiz: mô hình suy luận

Trả lời mà không mở lại bài.

1. Vì sao viết bước trung gian giúp mô hình giải bài nhiều bước?
2. Trong học tăng cường kiểu này, cái gì được chấm?
3. Nhóm điểm `[0, 0, 0, 0]`. Mô hình học được gì từ nhóm này?
4. Phạt mỗi token 0.2, nghĩ tốn 7 token và luôn đúng, viết `.` tốn 1 token và luôn sai. Cái nào có phần thưởng cao hơn?
5. Bộ chấm toán chỉ kiểm "đáp án đúng có xuất hiện trong câu trả lời". Rủi ro gì?
6. Ở ví dụ, mô hình nền đúng 0.1 nhưng ép viết các bước thì đúng 1.0. Điều đó nói gì?
7. Đoạn suy nghĩ ảnh hưởng gì tới hóa đơn và thời gian chờ?
8. Khi nào không nên tăng mức suy luận?

<details><summary>Đáp án gợi ý</summary>

1. Mỗi token mới được đọc kết quả trung gian đã viết, nên mỗi lượt chỉ phải làm một bước nhỏ.
2. Đáp án cuối (và định dạng), không phải từng bước.
3. Không gì: mọi advantage bằng 0.
4. Viết `.`: `-0.2` so với `1 - 1.4 = -0.4`. Sai thường gặp: nghĩ câu đúng luôn thắng.
5. Mô hình học liệt kê nhiều số để qua bộ chấm.
6. Khả năng đã có trong mô hình nền, chỉ là nó không chọn cách đó.
7. Token nghĩ là token đầu ra: tốn tiền và tốn thời gian sinh.
8. Việc tra cứu, phân loại đơn giản, hoặc cần phản hồi nhanh.

</details>
