title: Chia tài liệu thành đoạn
+ https://huggingface.co/intfloat/multilingual-e5-small  # tiền tố và giới hạn 512 token

# Mục tiêu

Sau bài này, người học làm được:

1. Chia tài liệu theo số ký tự, theo đoạn văn và theo mục.
2. Đo bước tìm bằng recall@k và MRR trên bộ câu hỏi có đáp án.
3. So các cách chia công bằng, ở cùng một lượng ngữ cảnh.
4. Giải thích vì sao đoạn quá ngắn hoặc quá dài đều có giá.

# Giải thích

Bài 023 lưu mỗi câu thành một vector. Tài liệu thật dài nhiều trang, nên phải cắt thành **đoạn** (chunk): mỗi đoạn một vector, và chính đoạn đó được đưa vào prompt khi trả lời (bài 025). Một vector cho cả tài liệu thì trộn nhiều ý, và mô hình embedding còn cắt bỏ phần vượt giới hạn (với `e5` là 512 token).

Anthropic cho biết: nếu cả kho dưới khoảng 200.000 token thì có thể đưa hết vào prompt, không cần tìm. Bài này dành cho lúc kho lớn hơn, hoặc khi bạn muốn trả ít token hơn cho mỗi câu hỏi.

## Ba cách chia

| Cách | Cắt ở đâu | Rủi ro |
|---|---|---|
| Theo số ký tự | mỗi `size` ký tự | cắt giữa câu, giữa từ |
| Theo đoạn văn | ở dòng trống, gộp tới khi đầy | tiêu đề tách khỏi nội dung |
| Theo mục | ở tiêu đề `##`, gắn tên tài liệu và tên mục vào đầu | mục quá dài vẫn phải cắt tiếp |

**Gối đầu** (overlap): đoạn sau lặp lại phần cuối đoạn trước, để một câu nằm trên ranh giới vẫn còn nguyên ở một đoạn.

## Đo thế nào

Mỗi câu hỏi có một mẩu câu trả lời viết sẵn. Một đoạn **đúng** khi chứa trọn mẩu đó.

- **recall@k**: tỉ lệ câu hỏi có đoạn đúng trong `k` kết quả đầu.
- **MRR**: trung bình của `1 / vị trí đoạn đúng`; không có đoạn đúng thì tính 0.
- **đứt**: số câu hỏi mà câu trả lời bị cắt đôi, không đoạn nào chứa trọn. Không cách tìm nào cứu được.

# Ví dụ

## Ví dụ mẫu (I Do): ba tài liệu, 18 câu hỏi

`docs/` có ba tài liệu cửa hàng (đổi trả, giao hàng, bảo hành). `questions.py` có 18 câu hỏi, mỗi câu kèm tên file và mẩu trả lời. Tất cả do người viết bài soạn.

`chunking.py` định nghĩa các cách chia:

@@func chunking.py by_chars,by_paragraphs,by_sections

Nhìn đoạn thật trước khi đo:

@@code show_chunks.py

@@out show_chunks.py

Cắt theo ký tự chia đôi từ "Đổi hàng". Cắt theo mục giữ trọn ý và mang theo câu "đang nói về cái gì": mục chỉ ghi "Thời hạn là 15 ngày", tiêu đề mới cho biết đó là hạn **đổi**.

Vector của mọi đoạn và câu hỏi được `make_vectors.py` ghi vào `vectors.json` (mô hình `e5`, ngày 2026-12-23), nên đo không cần mạng.

@@func evaluate.py position,recall_at,mrr

@@code compare.py

@@out compare.py

Đọc bảng này dễ kết luận "800 ký tự tốt nhất": recall@1 là 0.89. Khoan. Đoạn 800 ký tự dài gấp đôi rưỡi đoạn theo mục, và cả kho chỉ có 6 đoạn: chọn trúng 1 trong 6 dễ hơn 1 trong 15, và mỗi đoạn trúng kéo theo nhiều chữ thừa vào prompt.

## So ở cùng một lượng ngữ cảnh

Cái ta trả tiền là số chữ đưa vào prompt. `found_within` lấy các đoạn xếp đầu cho tới khi vượt ngân sách ký tự:

@@func evaluate.py found_within

@@code budget.py

@@out budget.py

Với ngân sách 400 ký tự, đoạn 800 ký tự chỉ trả lời được 3 câu: đa số đoạn của nó không lọt nổi ngân sách. Cắt theo mục được 16 trên 18, cao nhất hoặc bằng cao nhất ở cả ba mức. Đó là kết luận cho **bộ tài liệu này**, vốn có tiêu đề rõ và mục ngắn. Tài liệu của bạn khác thì chạy lại phép đo.

Gối đầu cũng thấy tác dụng: ở cỡ 200, số câu bị đứt giảm từ 4 xuống 1, đổi lại thêm 4 đoạn phải lưu.

## Cùng làm (We Do): tự thêm một cách chia

Thêm "300 + gối 60" vào `STRATEGIES`:

```python
STRATEGIES["300 + gối 60"] = lambda text: by_chars(text, ____, ____)
```

Gợi ý: xem thứ tự tham số của `by_chars`.

Đáp án: `300, 60`. Muốn đo nó thì phải chạy lại `make_vectors.py`, vì đoạn mới chưa có vector.

## Tự làm (You Do)

1. `by_sentences(text, size)`: gộp trọn câu cho tới khi đầy.
2. `lost_fragments(chunks, fragments)`: liệt kê mẩu trả lời bị cách chia làm đứt.
3. `with_sentence_overlap(chunks)`: gối đầu đúng một câu, thay vì một số ký tự.

Lời giải (`exercises.py`, kiểm tra bằng `test_chunking.py`):

@@code exercises.py

# Lỗi hay gặp

**Gối đầu bằng đúng kích thước đoạn.**

@@code broken_overlap.py

@@out broken_overlap.py

Bước nhảy là `size - overlap` = 0, cửa sổ không tiến được. `overlap` phải nhỏ hơn `size`, thường nhỏ hơn nhiều.

**Bỏ tiêu đề khỏi đoạn** vì "nội dung mới quan trọng":

@@code misconception_heading.py

@@out misconception_heading.py

Câu hỏi nói về việc chờ sửa; mục chứa đáp án tên "Máy dùng tạm" thuộc tài liệu "Bảo hành". Bỏ tiêu đề thì đoạn mất ngữ cảnh đó và tụt từ vị trí 3 xuống 6. Trên cả bộ, recall@1 giảm từ 0.83 xuống 0.67.

Anthropic đi xa hơn một bước, gọi là **contextual retrieval**: nhờ mô hình viết một đoạn ngữ cảnh ngắn cho từng chunk rồi gắn vào đầu trước khi embedding. Họ báo cáo tỉ lệ tìm trượt top-20 giảm 35% (5.7% xuống 3.7%) trên dữ liệu của họ. Gắn tiêu đề là bản rẻ, không tốn lời gọi nào.

**So recall@k giữa các cỡ đoạn.** `k` đoạn lớn chứa nhiều chữ hơn `k` đoạn nhỏ, nên đoạn lớn được lợi. So ở cùng ngân sách ký tự hoặc token.

**Bộ câu hỏi quá ít.** 18 câu nghĩa là một câu bằng gần 0.06 điểm. Chênh lệch một, hai câu chưa nói lên gì.

# Tóm tắt

- Cắt theo cấu trúc tài liệu trước, theo ký tự sau.
- Gắn tiêu đề vào đoạn; gối đầu để câu trả lời không bị đứt.
- Đo bằng recall@k, MRR, và số câu trả lời được trong một ngân sách cố định.
- Cỡ đoạn tốt nhất phụ thuộc tài liệu và câu hỏi; hãy đo, đừng chép con số.

Bài tiếp theo: `025-rag-citations`, đưa đoạn tìm được vào prompt và trả lời kèm nguồn.
=====QUIZ
# Quiz: Chia tài liệu

Trả lời mà không mở lại bài.

1. Vì sao không tạo một vector cho cả tài liệu 30 trang?
2. Gối đầu giải quyết vấn đề gì, và tốn gì?
3. `by_chars(text, size=100, overlap=100)` thì sao? Sửa thế nào?
4. Đoạn đúng đứng ở vị trí 1, 4 và không tồn tại cho ba câu hỏi. Tính recall@3 và MRR.
5. Cách A dùng đoạn 1000 ký tự, cách B dùng đoạn 200 ký tự. A có recall@3 cao hơn. Vì sao chưa kết luận được A tốt hơn?
6. Một đoạn chỉ ghi "Thời hạn là 30 ngày". Nó thiếu gì, sửa rẻ nhất bằng cách nào?
7. Số "đứt" bằng 3 nghĩa là gì? Đổi mô hình embedding có giảm được không?
8. Bạn thấy bài viết nói "cỡ đoạn 512 là tốt nhất". Bạn làm gì trước khi dùng con số đó?

<details><summary>Đáp án gợi ý</summary>

1. Một vector trộn mọi ý, và phần vượt giới hạn token bị cắt. Đưa cả tài liệu vào prompt cũng tốn.
2. Câu nằm trên ranh giới vẫn trọn ở một đoạn. Tốn thêm đoạn phải lưu và chữ trùng trong prompt.
3. `ValueError`, bước nhảy bằng 0. `overlap` phải nhỏ hơn `size`.
4. recall@3 = 1/3. MRR = (1 + 0.25 + 0) / 3 ≈ 0.42.
5. 3 đoạn của A đưa vào nhiều chữ gấp nhiều lần. So ở cùng ngân sách.
6. Không biết hạn của việc gì. Gắn tên tài liệu và tên mục vào đầu đoạn.
7. Ba câu trả lời bị cắt đôi. Không: phải đổi cách chia.
8. Đo trên tài liệu và câu hỏi của mình.

</details>
