title: "Tối ưu suy luận: KV cache và batching"
+ https://huggingface.co/docs/transformers/kv_cache  # KV cache dùng để khỏi tính lại; các loại cache
+ https://huggingface.co/blog/continuous_batching  # batching tĩnh, padding, continuous batching, prefill và decode
+ https://docs.vllm.ai/en/latest/  # vLLM: PagedAttention, continuous batching, prefix caching
+ https://arxiv.org/abs/2309.06180  # PagedAttention: bộ nhớ KV cache là nút cổ chai khi phục vụ nhiều người (đọc tóm tắt)

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích KV cache lưu gì và bỏ được phần việc nào.
2. Viết sinh văn bản có cache và chứng minh kết quả không đổi.
3. Ước lượng bộ nhớ cache và vì sao context dài tốn kém.
4. So sánh batching tĩnh với continuous batching.

# Giải thích

Bài 044 viết attention, bài 048 cho thấy mô hình suy luận sinh rất nhiều token. Bài này hỏi: mỗi token đó tốn bao nhiêu, và cắt được phần nào mà **không đổi kết quả**.

## 1. Tính lại cả câu cho mỗi token

Để đoán token mới, mô hình cần query của vị trí cuối, cùng key và value của **mọi** token trước. Key và value của một token cũ không bao giờ đổi, vì mask nhân quả không cho nó nhìn token đến sau. Tính lại chúng là phí.

**KV cache** giữ key và value của mỗi khối. Bước mới chỉ đưa **một** token qua mô hình, rồi nối key và value của nó vào cache.

## 2. Prefill và decode

- **Prefill**: đọc cả prompt một lượt, điền cache.
- **Decode**: sinh từng token, mỗi lượt một token.

## 3. Cái giá là bộ nhớ

Mỗi token trong context giữ `2 × d_model` số ở **mỗi lớp** (key và value). Cache lớn dần theo độ dài hội thoại, nhân với số người đang được phục vụ. Và dù có cache, token mới vẫn phải so query với mọi key, nên context càng dài mỗi bước càng đắt.

## 4. Phục vụ nhiều người

Máy phục vụ chạy nhiều yêu cầu cùng một lượt tính (**batch**). Với **batching tĩnh**, cả nhóm chờ yêu cầu dài nhất xong. **Continuous batching** cho yêu cầu mới vào chỗ trống ngay khi một yêu cầu kết thúc.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU). Bài đếm **số phép tính**, không đo thời gian, nên kết quả giống nhau trên mọi máy.

## Ví dụ mẫu (I Do): thêm cache vào mô hình của bài 044

`cache.py` dùng lại trọng số của `TinyGPT` (trong `model.py`), chỉ đổi cách chạy:

@@func cache.py attend,forward

Ba chỗ khác với bản không cache:

1. **Nối** key và value mới vào phần đã lưu. Query chỉ của token mới.
2. **Vị trí** đếm tiếp từ độ dài cache, không bắt đầu lại từ 0.
3. **Mask** không còn là hình vuông: hàng là token mới, cột là mọi token. Token ở vị trí `p` được nhìn các cột `0..p`.

@@code demo_cache.py

@@out demo_cache.py

Cùng 100 token sinh ra, y hệt nhau. Không cache, mô hình xử lý 20, rồi 21, ... rồi 119 token: tổng 6950. Có cache là 20 token prefill cộng 99 lượt một token: 119. Điểm attention giảm khoảng 77 lần.

So hai cách bằng `allclose` chứ không bằng `==`: tính từng phần có thể lệch nhau vài đơn vị ở chữ số cuối của số thực.

## Context dài vẫn đắt

@@code demo_length.py

@@out demo_length.py

Một token mới sau context 1600 tốn gần 16 lần điểm attention so với sau context 100. Và bộ nhớ tăng tuyến tính: với mô hình giả định 32 lớp, 4096 chiều, mỗi token giữ 0.5 MiB. Một hội thoại 128 nghìn token cần 62.5 GiB chỉ cho cache. Tính trên cả câu trả lời dài `n` token, tổng điểm attention tăng theo `n²`.

Vì vậy người ta tìm cách nén cache, chỉ cho nhìn một cửa sổ gần nhất, hoặc chia sẻ phần đầu giống nhau giữa các yêu cầu (**prefix caching**, cơ chế đứng sau prompt caching ở bài 039).

## Batching

@@code batching.py

@@code demo_batching.py

@@out demo_batching.py

Cùng 12 yêu cầu, 4 chỗ. Batching tĩnh mất 270 lượt tính vì mỗi nhóm có một yêu cầu dài giữ cả nhóm; hai phần ba số chỗ ngồi chờ. Continuous batching còn 105 lượt. Đây là mô phỏng đếm lượt, coi mỗi lượt tốn như nhau và bỏ qua prefill.

## vLLM

**vLLM** là máy phục vụ mã nguồn mở làm sẵn những việc trên: continuous batching, prefix caching, và **PagedAttention**, cấp bộ nhớ cache theo trang nhỏ giống bộ nhớ ảo của hệ điều hành để đỡ lãng phí. Bài này không chạy vLLM; phần đó ở bài 042.

## Cùng làm (We Do): mask khi có cache

Cache đang giữ 5 token, bạn đưa vào 2 token mới. Điền:

```python
past, new = 5, 2
total = ____
visible = torch.arange(total) <= torch.arange(____, total)[:, None]
```

Shape của `visible` là gì, và hàng đầu có mấy `True`?

Gợi ý: mỗi hàng ứng với một token **mới**.

Đáp án: `past + new`, `past`. Shape `(2, 7)`, hàng đầu 6 `True`: 5 token cũ và chính nó.

## Tự làm (You Do)

1. `cache_bytes(layers, d_model, tokens, bytes_per_number, batch)`.
2. `attention_scores(prompt, new, cached)`: công thức số điểm của một head ở một lớp. Đối chiếu với bộ đếm trong `cache.py`.
3. `longest_fit(memory_bytes, layers, d_model, batch)`: context dài nhất mà cache của cả batch còn vừa bộ nhớ. Thử với 16 GiB.

Lời giải (`solutions.py`, được test trong `test_cache.py`):

@@code solutions.py

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Vị trí quay về 0.** Token mới nhận embedding vị trí của token đầu câu. Không báo lỗi, chỉ ra chữ sai.
2. **Dùng `is_causal=True` với cache.** Khi query ngắn hơn key, hàm coi query là các vị trí **đầu**: token mới chỉ thấy đúng value đầu tiên. Truyền mask tự dựng, hoặc không mask khi chỉ có một token mới.
3. **Dùng lại cache của prompt khác.** Cache chỉ đúng cho đúng chuỗi token đã tạo ra nó. Sửa một token ở giữa thì phải tính lại từ chỗ đó.
4. **Nghĩ cache làm context dài thành rẻ.** Nó bỏ phần tính lại, không bỏ việc nhìn lại: mỗi bước vẫn tỷ lệ với độ dài, và bộ nhớ thì tăng thêm.

# Tóm tắt

- KV cache lưu key, value của token cũ; kết quả không đổi.
- Prefill đọc prompt, decode sinh từng token.
- Cache tốn `lớp × 2 × d_model` số cho mỗi token, nhân với batch.
- Context dài: mỗi bước đắt hơn và tốn bộ nhớ hơn.
- Continuous batching lấp chỗ trống ngay, không chờ cả nhóm.

Bài tiếp theo: `050-llm-architecture-tradeoffs`, chọn kiến trúc bằng số đo.
=====QUIZ
# Quiz: tối ưu suy luận

Trả lời mà không mở lại bài.

1. KV cache lưu cái gì, và vì sao lưu được?
2. Prefill và decode khác nhau thế nào?
3. Prompt 10 token, sinh 3 token. Có cache thì tổng cộng mấy token đi qua các khối?
4. 16 lớp, `d_model` 2048, số 2 byte. Cache của một token là bao nhiêu byte?
5. Thêm cache xong, chữ sinh ra khác bản cũ. Nêu hai chỗ bạn kiểm tra trước.
6. Vì sao `is_causal=True` sai ở bước decode?
7. Batch 4 chỗ, độ dài `[2, 2, 2, 50]`. Batching tĩnh lãng phí ở đâu?
8. Có cache rồi, sao context 100 nghìn token vẫn tốn kém?

<details><summary>Đáp án gợi ý</summary>

1. Key và value của token cũ ở mỗi lớp; chúng không đổi vì không nhìn token đến sau.
2. Prefill đọc cả prompt một lượt; decode sinh từng token.
3. `10 + 2 = 12` (token thứ ba được chọn từ lượt trước, chưa cần đưa vào). Sai thường gặp: 13.
4. `16 × 2 × 2048 × 2 = 131072` byte, tức 128 KiB.
5. Vị trí của token mới, và mask.
6. Nó coi query là các vị trí đầu của chuỗi, nên token mới chỉ thấy token đầu.
7. Ba yêu cầu xong sau 2 bước nhưng chỗ của chúng ngồi không 48 bước.
8. Mỗi token mới vẫn so với 100 nghìn key, và cache chiếm bộ nhớ lớn.

</details>
