title: "Trade-off kiến trúc: prompt, RAG, agent, fine-tune hay tự host"
+ https://www.anthropic.com/engineering/building-effective-agents  # bắt đầu từ giải pháp đơn giản nhất; workflow và agent; agent đổi độ trễ và chi phí lấy chất lượng
+ https://platform.claude.com/docs/en/about-claude/pricing  # giá token của Claude Haiku 5.5 (xem ngày 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/prompt-caching  # độ dài tối thiểu được cache theo mô hình (xem ngày 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn thiết kế đơn giản nhất đạt yêu cầu, và nói vì sao.
2. So chi phí của nhét cả tài liệu, prompt caching và RAG bằng phép tính.
3. Đo bước tìm tài liệu trước khi đổ lỗi cho mô hình.
4. Tính điểm hòa vốn giữa dùng API và tự host.

# Giải thích

Các bài trước cho bạn nhiều công cụ: prompt, RAG (025), agent (029), fine-tune (041), tự host (042). Bài này là về việc **không** dùng quá tay.

## 1. Leo thang từng bậc

```text
code thường → một lần gọi mô hình → thêm tài liệu (RAG) → workflow nhiều bước → agent → fine-tune, tự host
```

Bài viết *Building effective agents* của Anthropic khuyên tìm giải pháp đơn giản nhất và chỉ thêm phức tạp khi cần; hệ agent thường đổi độ trễ và chi phí lấy chất lượng. Mỗi bậc thêm một thứ phải vận hành và một chỗ có thể hỏng.

## 2. Quyết định bằng eval, không bằng cảm giác

Với mỗi bậc, hỏi: bộ eval (bài 020, 032) đã đạt ngưỡng chưa? Đạt thì dừng. Chưa đạt thì xem **lỗi loại nào** rồi mới leo.

## 3. Ba con số cần có

- **Chất lượng** trên bộ ca của chính bạn.
- **Chi phí** mỗi tháng: số request × (token vào × giá + token ra × giá).
- **Độ trễ** và công vận hành.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (chỉ cần Python). Ba bài toán. Bài này **không gọi mô hình**: nó đo phần tìm kiếm và phần code thường bằng cách chạy thật, còn chi phí tính từ giá công bố. Chất lượng câu trả lời của mô hình bạn phải tự đo bằng eval.

## Ví dụ mẫu (I Do): hỏi đáp chính sách cửa hàng

`policy.py` có 12 mục chính sách tự viết và 10 câu hỏi theo cách khách hay nói, mỗi câu ghi mục đúng. Trước hết, tìm từ khóa (BM25) đưa được mục đúng vào top mấy?

@@func retrieval.py rank,recall_at

@@func costs.py monthly

@@code demo_policy.py

@@out demo_policy.py

Đọc kết quả:

- **Tài liệu ngắn** (khoảng 181 token): nhét cả tài liệu tốn $7.31 một tháng cho 100 nghìn câu, hơn RAG hơn một đô. Cache không giúp vì dưới ngưỡng 512 token. RAG còn bỏ sót 1 trong 10 câu ở top 3. Chọn **nhét cả**: rẻ công, không sót.
- **Tài liệu dài gấp 100**: nhét cả là $186.50, có cache là $23.60, RAG là $5.95. Lúc này mới đáng cân nhắc: cache đơn giản và không sót; RAG rẻ hơn nữa nhưng phải dựng và đo bước tìm.

Con số dùng ước lượng 4 ký tự một token, coi cache luôn còn nóng và bỏ qua phí ghi cache. Với tài liệu dài gấp 100, `recall` cũng phải đo lại: nhiều mục hơn thì tìm khó hơn.

## Bài toán 2: lấy mã đơn từ tin nhắn

@@code orders.py

@@code demo_orders.py

@@out demo_orders.py

Regex đúng 7 trên 8 ca, miễn phí, tức thì, luôn cho cùng kết quả. Ca sót là mã đọc bằng chữ. Cách hợp lý là **code trước, mô hình cho phần code không xử lý được**: chỉ gọi khi regex trả `None` mà tin nhắn có vẻ nói về đơn hàng.

## Bài toán 3: phân loại số lượng lớn, API hay tự host?

@@code demo_volume.py

@@out demo_volume.py

Máy thuê tốn tiền cố định dù rảnh. Với giá máy **giả định** ở trên, dưới vài triệu request một tháng thì API rẻ hơn. Điểm hòa vốn chưa tính công vận hành, và chỉ có nghĩa nếu mô hình tự host đạt cùng ngưỡng eval, chạy nổi lượng đó trên một máy.

## Cùng làm (We Do): hòa vốn

API tốn $0.00005 một request. Máy thuê $600 một tháng. Điền:

```text
hòa vốn = ____ / ____ = ____ request/tháng
ở 5 triệu request: API $____, rẻ hơn là ____
```

Gợi ý: chi phí cố định chia chi phí mỗi request.

Đáp án: `600 / 0.00005 = 12 000 000`; API `$250`, API rẻ hơn.

## Tự làm (You Do)

1. `missed(questions, sections, k)`: liệt kê câu mà bước tìm bỏ sót và mục nó xếp đầu. Đọc chúng và đoán vì sao.
2. `cache_saving(...)`: tiền tiết kiệm mỗi tháng nhờ cache tài liệu.
3. `choose(...)`: từ kết quả eval và tính chất bài toán, trả `"code"`, `"prompt"`, `"rag"`, `"workflow"`, `"agent"` hoặc `"fine-tune"`.

Lời giải (`solutions.py`, được test trong `test_tradeoffs.py`):

@@code solutions.py

`choose` là bản rút gọn để nhớ thứ tự câu hỏi. Dự án thật có thể cần cả RAG lẫn workflow.

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Thử bước tìm bằng câu chép từ tài liệu.** Được 100%, khách thật thì 80%. Lấy câu hỏi từ người dùng.
2. **Chỉ đếm token vào.** Token ra đắt gấp năm; câu trả lời dài đổi hẳn hóa đơn.
3. **Tính máy tự host như lúc nào cũng bận.** Bận 10% thì mỗi request đắt gấp mười.
4. **Chọn agent vì nghe mạnh.** Việc có các bước biết trước thì viết workflow: rẻ hơn, dễ test hơn.
5. **Fine-tune để dạy chính sách.** Chính sách đổi là phải huấn luyện lại.

# Tóm tắt

- Dừng ở bậc đơn giản nhất đạt eval.
- Việc code làm được thì dùng code.
- Tài liệu ngắn: nhét cả. Dài: cache, rồi mới tới RAG.
- Đo bước tìm riêng, bằng câu hỏi thật.
- Tự host chỉ rẻ khi đủ tải và đạt cùng chất lượng.

Bài tiếp theo: `051-capstone-teaching`, giải thích lại cho người mới.
=====QUIZ
# Quiz: trade-off kiến trúc

Trả lời mà không mở lại bài.

1. Kể thứ tự các bậc từ đơn giản tới phức tạp.
2. Chatbot trả lời từ 2 trang tài liệu. Bạn bắt đầu bằng gì?
3. Vì sao cache không giúp một phần đầu 200 token trên Claude Haiku 5.5?
4. Recall top 3 là 90%. Mô hình trả lời đúng tối đa bao nhiêu phần trăm nếu chỉ dựa vào 3 mục đó?
5. Lấy số điện thoại từ biểu mẫu có định dạng cố định: dùng gì?
6. Máy $1000 mỗi tháng, API $0.001 mỗi request. Hòa vốn ở đâu?
7. Khi nào chọn agent thay vì workflow?
8. Một đồng nghiệp muốn fine-tune để mô hình nhớ bảng giá thay đổi hằng tuần. Bạn nói gì?

<details><summary>Đáp án gợi ý</summary>

1. Code, một lần gọi mô hình, RAG, workflow, agent, fine-tune hoặc tự host.
2. Nhét cả tài liệu vào prompt và chạy eval.
3. Dưới độ dài tối thiểu được cache (512 token).
4. Khoảng 90%: câu nào thiếu mục đúng thì không có căn cứ để trả lời.
5. Code (regex, kiểm tra định dạng).
6. 1 triệu request mỗi tháng.
7. Khi không biết trước số bước và thứ tự.
8. Đưa bảng giá vào qua RAG hoặc công cụ. Sai thường gặp: nghĩ fine-tune là cách nạp kiến thức.

</details>
