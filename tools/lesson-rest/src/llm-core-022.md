title: Embedding: biến câu thành vector và đo độ giống
+ https://sbert.net/docs/sentence_transformers/usage/semantic_textual_similarity.html  # similarity và cosine trong Sentence Transformers
+ https://docs.ollama.com/capabilities/embeddings  # API /api/embed
+ https://huggingface.co/nomic-ai/nomic-embed-text-v1.5  # tiền tố search_query và search_document
+ https://huggingface.co/intfloat/multilingual-e5-small  # tiền tố query và passage, hỗ trợ tiếng Việt

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích embedding là gì và vì sao hai câu khác chữ vẫn có thể gần nhau.
2. Viết hàm cosine và xếp hạng tài liệu theo độ giống bằng Python thuần.
3. So hai mô hình embedding trên một bộ câu tiếng Việt có đáp án.
4. Tránh ba lỗi: trộn vector của hai mô hình, đặt ngưỡng điểm theo cảm tính, bỏ tiền tố mà mô hình yêu cầu.

# Giải thích

Bài 021 ghép một chatbot gọi mô hình để **viết** câu trả lời. Muốn chatbot trả lời theo tài liệu của bạn, trước hết phải tìm ra đoạn nào liên quan tới câu hỏi. Tìm theo từ khóa trượt ngay khi người hỏi dùng chữ khác: "quên pass" không chung chữ nào với "Đổi mật khẩu".

## Embedding

**Embedding** là một dãy số (vector) mà một mô hình tạo ra từ một đoạn văn bản. Mô hình được huấn luyện để văn bản gần nghĩa cho ra vector gần nhau. Mỗi số riêng lẻ không có ý nghĩa đọc được; chỉ vị trí tương đối giữa các vector mới dùng được.

```text
"Tôi quên pass thì làm sao?"  --mô hình-->  [0.05, -0.04, 0.01, ... 384 số]
```

Mô hình embedding khác mô hình chat: nó không sinh chữ. Anthropic không có mô hình embedding riêng; tài liệu của họ giới thiệu một nhà cung cấp ngoài. Bài này dùng hai mô hình mở chạy trên máy:

| Tên trong bài | Mô hình | Số chiều | Ghi chú |
|---|---|---|---|
| `nomic` | `nomic-embed-text` v1.5, qua Ollama | 768 | thẻ mô hình ghi ngôn ngữ: tiếng Anh |
| `e5` | `intfloat/multilingual-e5-small`, qua Sentence Transformers | 384 | đa ngôn ngữ, có tiếng Việt |

## Cosine similarity

**Cosine similarity** đo góc giữa hai vector: cùng hướng thì bằng 1, vuông góc thì bằng 0. Công thức là tích vô hướng chia cho tích độ dài.

```text
cosine(a, b) = (a · b) / (|a| × |b|)
```

Chia cho độ dài để một vector dài không thắng chỉ vì nó dài.

## Vector đến từ đâu trong bài này

`make_vectors.py` đã gọi hai mô hình thật và ghi vector vào `vectors.json` ngày 2026-12-23. Các file còn lại chỉ đọc file đó, nên chạy không cần mạng và luôn ra cùng kết quả. Muốn ghi lại thì xem dòng lệnh ở đầu file:

@@func make_vectors.py ollama,nomic,record

# Ví dụ

## Ví dụ mẫu (I Do): tìm câu trả lời cho "quên pass"

Bộ dữ liệu có 16 câu trong `DOCS` và 16 câu hỏi trong `QUERIES`; câu hỏi thứ `i` được trả lời bởi câu thứ `i`. Câu hỏi cố ý dùng chữ khác tài liệu. Đây là `data.py` (rút gọn hai danh sách):

```python
DOCS = [
    "Đổi mật khẩu trong mục Cài đặt, phần Bảo mật.",
    "Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.",
    # ... 14 câu nữa
]
QUERIES = [
    "Tôi quên pass thì làm sao?",
    "Bao lâu thì tiền về lại tài khoản của tôi?",
    # ... 14 câu nữa
]
```

Bước 1: viết phép đo. `strict=True` làm `zip` báo lỗi khi hai vector khác độ dài.

@@func similarity.py dot,cosine,rank

Vì sao cần chia cho độ dài? `toy.py` so tích vô hướng với cosine trên vector hai chiều:

@@code toy.py

@@out toy.py

Theo tích vô hướng, `long_report` thắng chỉ vì số to. Cosine chọn `recipe`, vector cùng hướng.

Bước 2: đo trên vector thật.

@@code first_vectors.py

@@out first_vectors.py

Trong ba câu này, câu về mật khẩu đứng cao nhất, dù không chung từ nào với câu hỏi. Trên cả 16 câu thì nó chỉ đứng thứ hai, sau câu về xóa tài khoản. Để ý hai câu không liên quan vẫn được gần 0.8: điểm số chỉ để **xếp hạng**, chưa nói được "liên quan" hay không.

## So hai mô hình

Một ví dụ đúng chưa nói lên gì. Ta đếm trên cả 16 câu hỏi: tài liệu đúng đứng đầu (top-1) hoặc nằm trong ba kết quả đầu (top-3) bao nhiêu lần.

@@func similarity.py positions

@@code compare.py

@@out compare.py

Trên bộ này, `e5` tìm đúng 12 trên 16 câu ngay vị trí đầu, `nomic` chỉ 4. Một lý do có thể: thẻ mô hình của `nomic-embed-text` chỉ ghi tiếng Anh. Đây là 16 câu ngắn do người viết bài tự soạn, nên kết luận chỉ là "với tiếng Việt, phải đo trước khi chọn", không phải bảng xếp hạng mô hình.

`e5` cũng không hoàn hảo. `inspect_miss.py` in ra câu nó trượt xa nhất:

@@out inspect_miss.py

"Chứng từ mua hàng" và "hóa đơn" là một thứ, nhưng cả hai mô hình đều chọn một câu khác cùng chủ đề mua bán. Embedding bắt được chủ đề tốt hơn là bắt đúng ý hỏi. Bài 026 xử lý loại lỗi này bằng tìm kết hợp và xếp lại.

## Cùng làm (We Do): in điểm của ba kết quả đầu

```python
query = e5["queries"][4]
for i in rank(query, e5["docs"])[:____]:
    print(f"{____(query, e5['docs'][i]):.3f}  {DOCS[i]}")
```

Gợi ý: chỗ trống thứ nhất là số kết quả muốn giữ; chỗ thứ hai là hàm đo độ giống.

Đáp án: `3` và `cosine`. `rank` chỉ trả về chỉ số, nên điểm phải tính lại để in.

## Tự làm (You Do)

1. `top_k(query, docs, k)`: trả về `k` cặp (chỉ số, điểm), tốt nhất trước.
2. `hit_rate(positions, k)`: tỉ lệ câu hỏi có tài liệu đúng trong `k` kết quả đầu.
3. `mean_reciprocal_rank(positions)`: trung bình của `1 / vị trí`. Đúng ngay đầu được 1, đứng thứ hai được 0.5.
4. `closest_pair(docs)`: hai tài liệu giống nhau nhất trong kho.

Lời giải (`exercises.py`, kiểm tra bằng `test_similarity.py`):

@@code exercises.py

Với hàm ở bài 3, `nomic` đạt khoảng 0.42 và `e5` khoảng 0.84 trên bộ này.

# Lỗi hay gặp

**Trộn vector của hai mô hình.** Tài liệu được embedding bằng `nomic`, câu hỏi bằng `e5`:

@@code broken_mixed_models.py

@@out broken_mixed_models.py

Ở đây số chiều khác nhau nên lỗi lộ ra. Nếu hai mô hình cùng số chiều, code vẫn chạy và trả điểm vô nghĩa, vì mỗi mô hình có không gian riêng. Đổi mô hình thì phải embedding lại **toàn bộ** tài liệu, và nên lưu tên mô hình cạnh vector.

**Đặt ngưỡng theo cảm tính** ("trên 0.8 là liên quan"):

@@code misconception_threshold.py

@@out misconception_threshold.py

Khoảng điểm của cặp đúng và cặp sai chồng lên nhau. 175 trong 240 cặp sai vượt 0.8. Nếu cần ngưỡng, đo nó trên dữ liệu có nhãn của chính mô hình bạn dùng; con số của mô hình khác không dùng lại được.

**Bỏ tiền tố.** Thẻ mô hình của `e5` yêu cầu `query: ` và `passage: `; `nomic` yêu cầu `search_query: ` và `search_document: `. Quên thì không có lỗi nào hiện ra:

@@code misconception_prefix.py

@@out misconception_prefix.py

Ở bộ này top-1 không đổi, top-3 giảm một câu với `e5` và hai câu với `nomic`. Chênh lệch một, hai câu trên 16 là nhỏ, nên đừng đọc nó như một con số chung. Điều chắc chắn: thẻ mô hình nói phải dùng, và chỉ phép đo mới cho bạn biết khi quên mất.

# Tóm tắt

- Embedding đổi văn bản thành vector; gần nghĩa thì gần nhau.
- Cosine bỏ qua độ dài, chỉ so hướng. Điểm dùng để xếp hạng.
- Câu hỏi và tài liệu phải cùng một mô hình, đúng tiền tố.
- Chọn mô hình bằng phép đo trên câu tiếng Việt có đáp án: top-k, MRR.

Bài tiếp theo: `023-semantic-search`, lưu vector trong PostgreSQL bằng pgvector và so với tìm theo từ khóa.
=====QUIZ
# Quiz: Embedding

Trả lời mà không mở lại bài.

1. Embedding là gì? Vì sao một số riêng lẻ trong vector không đọc được?
2. Viết công thức cosine similarity. Chia cho độ dài để làm gì?
3. Hai vector `[1, 2]` và `[3, 6]` có cosine bằng bao nhiêu?
4. Bạn đổi sang mô hình embedding mới cùng số chiều, chỉ embedding lại câu hỏi. Chuyện gì xảy ra?
5. Đồng nghiệp đề xuất "điểm trên 0.8 thì coi là tìm thấy". Bạn kiểm tra đề xuất đó thế nào?
6. Vị trí của tài liệu đúng qua bốn câu hỏi là 1, 2, 4, 1. Tính top-1 và MRR.
7. Kết quả tìm kiếm kém hẳn sau khi chuyển sang model có tiền tố, mà code không báo lỗi. Bạn xem lại chỗ nào?
8. Một mô hình đứng đầu trên bộ câu tiếng Anh. Đã đủ để chọn cho ứng dụng tiếng Việt chưa? Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Vector số do mô hình tạo ra, gần nghĩa thì gần nhau. Ý nghĩa nằm ở vị trí tương đối, không ở từng chiều.
2. `a·b / (|a||b|)`. Để độ dài không ảnh hưởng, chỉ so hướng.
3. 1, vì cùng hướng. Sai hay gặp: trả lời 3.
4. Không có lỗi, điểm vô nghĩa. Phải embedding lại toàn bộ tài liệu.
5. Đo khoảng điểm của cặp đúng và cặp sai trên dữ liệu có nhãn. Nếu chồng nhau thì ngưỡng không tách được.
6. Top-1 = 2/4. MRR = (1 + 0.5 + 0.25 + 1) / 4 = 0.6875.
7. Tiền tố câu hỏi và tài liệu theo thẻ mô hình; kiểm tra cả hai phía.
8. Chưa. Đo trên câu tiếng Việt của chính mình.

</details>
