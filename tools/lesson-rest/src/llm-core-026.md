title: Hybrid search và rerank
+ https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1  # reranker nhỏ, huấn luyện trên MS MARCO dịch máy, có tiếng Việt
+ https://huggingface.co/BAAI/bge-reranker-v2-m3  # reranker đa ngôn ngữ

# Mục tiêu

Sau bài này, người học làm được:

1. Viết BM25 và reciprocal rank fusion (RRF) bằng Python thuần.
2. Giải thích bi-encoder và cross-encoder khác nhau ở đâu.
3. Đo từng cách tìm trên cùng bộ câu hỏi và chọn theo số.
4. Tránh cộng thẳng hai loại điểm khác thang.

# Giải thích

Bài 023 thấy hai cách tìm mạnh ở chỗ khác nhau: từ khóa bắt đúng mã lỗi, vector hiểu cách nói khác. Bài này ghép chúng lại, rồi xếp lại kết quả. Câu hỏi quan trọng: ghép có **thật sự** tốt hơn không?

## BM25

**BM25** là cách chấm điểm từ khóa phổ biến. Một tài liệu được điểm cao khi chứa từ của câu hỏi; từ càng hiếm trong kho thì càng nặng ký; tài liệu dài bị trừ bớt; lặp lại một từ nhiều lần thì lợi ít dần.

## RRF

Điểm BM25 và cosine nằm trên hai thang khác nhau. **Reciprocal rank fusion** bỏ điểm, chỉ dùng **thứ hạng**: mỗi danh sách cho tài liệu `1 / (k + hạng)`, cộng lại. `k = 60` là hằng số thường dùng.

## Bi-encoder và cross-encoder

| | Bi-encoder (`e5`) | Cross-encoder (reranker) |
|---|---|---|
| Đầu vào | một văn bản | **cặp** câu hỏi và tài liệu |
| Đầu ra | vector | một điểm liên quan |
| Tính trước được | có, mỗi tài liệu một lần | không, phải chạy lại cho mỗi câu hỏi |

Cross-encoder đọc hai bên cùng lúc nên thường tinh hơn, nhưng tốn tính toán. Vì vậy quy trình hai bước: tìm nhanh lấy vài chục ứng viên, rồi **rerank** số ít đó.

# Ví dụ

## Ví dụ mẫu (I Do): 32 tài liệu, 26 câu hỏi

`data.py` gồm các câu của bài 022 và 023, thêm 12 câu "gài bẫy" cùng chủ đề. Mỗi câu hỏi có đúng một tài liệu trả lời. `scores.json` chứa vector `e5` và điểm của hai reranker cho mọi cặp, ghi bằng `make_scores.py` ngày 2026-12-23.

@@func search.py bm25_scores,rrf,rerank

Chỉ số đo dùng lại từ bài 024 (`measure.py`). Trước hết, một câu cụ thể:

@@code show_query.py

@@out show_query.py

BM25 đúng ngay nhờ trùng chữ "xe" và "ở"; tài liệu không có chữ "gửi" mà câu hỏi dùng. Vector đặt đáp án thứ năm. RRF kéo được lên thứ hai, chưa lên đầu.

Giờ đến cả bộ:

@@code compare.py

@@out compare.py

Kết quả này đáng đọc chậm:

- **Hybrid kém hơn vector một mình** (MRR 0.715 so với 0.792). BM25 ở đây yếu (mỗi âm tiết tiếng Việt là một từ, không bỏ từ dừng), và RRF cho nó một nửa tiếng nói.
- **Reranker nhỏ `mminilm` không cứu được**: vẫn dưới vector.
- **`bge` mới cải thiện rõ**: recall@1 từ 0.69 lên 0.85.

"Thêm bước thì tốt hơn" là giả thuyết. Đo rồi mới biết. Với tài liệu nhiều mã và tên riêng, BM25 có thể đóng góp nhiều hơn hẳn; bộ này chỉ có vài câu như vậy.

## Rerank bao nhiêu ứng viên?

@@code depth.py

@@out depth.py

Rerank chỉ đổi thứ tự những gì bước tìm đã đưa lên. Ở mức 10, vài câu có đáp án nằm ngoài danh sách nên không được cứu; rerank cả 32 thì recall@3 đạt 1.00. Kho thật có hàng nghìn tài liệu, không rerank hết được, nên chọn độ sâu theo recall và thời gian chờ.

Cái giá, đo một lần trên CPU của máy viết bài cho 10 cặp ngắn: `mminilm` (117 triệu tham số) khoảng 0.05 giây, `bge` (567 triệu tham số) khoảng 0.5 giây. Máy khác và đoạn dài hơn sẽ ra số khác.

## Cùng làm (We Do): vector rồi rerank

Bỏ BM25 khỏi quy trình:

```python
methods["vector + bge"] = lambda q: rerank(q, ____(q), ____)
```

Gợi ý: hàm nào cho ứng viên, và khóa nào trong `scores.json` là reranker tốt hơn?

Đáp án: `vector`, `"bge"`. Chạy thử và so với `rrf + bge`, đừng đoán.

## Tự làm (You Do)

1. `weighted_rrf(rankings, weights)`: cho vector nặng hơn BM25.
2. `improved_and_worsened(before, after)`: câu nào tốt lên, câu nào tệ đi sau một thay đổi. Trung bình tăng vẫn có thể giấu câu bị hỏng.
3. `min_max(scores)`: đưa điểm về 0 đến 1, chú ý trường hợp mọi điểm bằng nhau.

Lời giải (`exercises.py`, kiểm tra bằng `test_search.py`):

@@code exercises.py

# Lỗi hay gặp

**Cộng thẳng điểm BM25 với cosine.**

@@code misconception_add_scores.py

@@out misconception_add_scores.py

Cosine chỉ dao động vài phần trăm, BM25 dao động vài đơn vị. Cộng lại thì thứ tự y hệt BM25: phần vector gần như biến mất mà không có lỗi nào. Dùng RRF, hoặc chuẩn hóa rồi mới cộng.

**Gõ sai tên reranker** (hoặc đổi tên model mà quên ghi điểm mới):

@@code broken_depth.py

@@out broken_depth.py

**Tưởng reranker tìm được tài liệu.** Nó chỉ sắp lại ứng viên. Đáp án không nằm trong danh sách đưa vào thì không xuất hiện. Đo recall của bước tìm riêng.

**Chọn reranker theo tên "đa ngôn ngữ".** Cả hai model ở trên đều ghi hỗ trợ tiếng Việt, kết quả khác hẳn.

# Tóm tắt

- BM25 khớp chữ, vector khớp nghĩa; RRF gộp theo thứ hạng.
- Gộp không bảo đảm tốt hơn: trên bộ này hybrid thua vector.
- Cross-encoder đọc cặp câu hỏi và tài liệu; dùng để xếp lại số ít ứng viên.
- Đo recall@k, MRR và thời gian trên dữ liệu của bạn.

Bài tiếp theo: `027-mini-project-rag-doc`, ghép cả chuỗi thành một công cụ hỏi đáp.
=====QUIZ
# Quiz: Hybrid search và rerank

Trả lời mà không mở lại bài.

1. BM25 cho một từ hiếm nặng ký hơn hay nhẹ hơn từ phổ biến? Vì sao?
2. Tài liệu đứng hạng 1 ở danh sách A, không có trong B. Tài liệu khác đứng hạng 3 ở cả hai. Với `k = 60`, cái nào xếp trên?
3. Vì sao RRF không cộng điểm gốc?
4. Cross-encoder khác bi-encoder ở đầu vào thế nào? Vì sao không dùng nó để tìm trong một triệu tài liệu?
5. Đáp án đứng hạng 15, bạn rerank 10 ứng viên. Nó lên được đầu không?
6. Đồng nghiệp bảo "cứ bật hybrid là tốt hơn". Bạn làm gì?
7. Cộng BM25 với cosine rồi thấy kết quả giống hệt BM25. Vì sao?
8. MRR trung bình tăng sau khi thêm reranker. Còn nên xem gì?

<details><summary>Đáp án gợi ý</summary>

1. Nặng hơn: nó phân biệt tài liệu tốt hơn.
2. Tài liệu hạng 3 ở cả hai: 2/63 ≈ 0.0317 lớn hơn 1/61 ≈ 0.0164.
3. Hai thang điểm khác nhau; thứ hạng thì so được.
4. Nhận cả cặp. Phải chạy model một lần cho mỗi tài liệu với mỗi câu hỏi.
5. Không, nó không nằm trong danh sách được xếp lại.
6. Đo vector, BM25, hybrid trên bộ câu hỏi có đáp án.
7. Cosine dao động rất hẹp nên không đổi được thứ tự.
8. Những câu bị tệ đi, recall của bước tìm, và thời gian.

</details>
