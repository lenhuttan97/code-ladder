---
title: ""Tối ưu suy luận: KV cache và batching""
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L3-senior/042-quantization-serving
  - tracks/llm/core/L4-master/044-transformer-from-scratch
status: verified
scene3d: null
sources:
  - https://huggingface.co/docs/transformers/kv_cache  # KV cache dùng để khỏi tính lại; các loại cache
  - https://huggingface.co/blog/continuous_batching  # batching tĩnh, padding, continuous batching, prefill và decode
  - https://docs.vllm.ai/en/latest/  # vLLM: PagedAttention, continuous batching, prefix caching
  - https://arxiv.org/abs/2309.06180  # PagedAttention: bộ nhớ KV cache là nút cổ chai khi phục vụ nhiều người (đọc tóm tắt)
video:
  youtube: null
  tiktok: null
---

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

```python
def attend(layer, x, past, work):
    """Attention for the new tokens in x, looking back at the cached keys and values."""
    batch, new, d_model = x.shape
    q, k, v = layer.qkv(x).chunk(3, dim=-1)
    q, k, v = (t.view(batch, new, layer.heads, -1).transpose(1, 2) for t in (q, k, v))
    if past is not None:
        k = torch.cat([past[0], k], dim=2)
        v = torch.cat([past[1], v], dim=2)
    total = k.size(2)
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    work.scores += scores.numel()
    # row i is the token at position total - new + i; it may look at positions up to its own
    visible = torch.arange(total) <= torch.arange(total - new, total)[:, None]
    mixed = scores.masked_fill(~visible, float("-inf")).softmax(dim=-1) @ v
    return layer.out(mixed.transpose(1, 2).reshape(batch, new, d_model)), (k, v)


def forward(model, ids, cache=None, work=None):
    """Logits for the tokens in ids. cache holds (keys, values) of the earlier tokens, one pair per block."""
    work = work or Work()
    past_length = 0 if cache is None else cache[0][0].size(2)
    positions = torch.arange(past_length, past_length + ids.size(1))
    x = model.token(ids) + model.position(positions)
    work.tokens += ids.numel()
    new_cache = []
    for i, block in enumerate(model.blocks):
        attended, pair = attend(block.attention, block.norm1(x), None if cache is None else cache[i], work)
        x = x + attended
        x = x + block.feed_forward(block.norm2(x))
        new_cache.append(pair)
    return model.head(model.norm(x)), new_cache
```

Ba chỗ khác với bản không cache:

1. **Nối** key và value mới vào phần đã lưu. Query chỉ của token mới.
2. **Vị trí** đếm tiếp từ độ dài cache, không bắt đầu lại từ 0.
3. **Mask** không còn là hình vuông: hàng là token mới, cột là mọi token. Token ở vị trí `p` được nhìn các cột `0..p`.

`demo_cache.py`:

```python
import torch

from cache import forward, generate
from model import TinyGPT

torch.manual_seed(0)
model = TinyGPT(vocab_size=100, block_size=256, d_model=64, heads=4, layers=2).eval()
prompt = torch.randint(100, (1, 20))

slow, slow_work = generate(model, prompt, 100, use_cache=False)
fast, fast_work = generate(model, prompt, 100, use_cache=True)
print("same tokens:", torch.equal(slow, fast))
print(f"without cache: {slow_work.tokens:6d} tokens processed, {slow_work.scores:9d} attention scores")
print(f"with cache   : {fast_work.tokens:6d} tokens processed, {fast_work.scores:9d} attention scores")

with torch.no_grad():
    whole, _ = forward(model, prompt)
    first, cache = forward(model, prompt[:, :12])
    rest, _ = forward(model, prompt[:, 12:], cache)
print("logits match when the prompt is split:", torch.allclose(whole, torch.cat([first, rest], dim=1), atol=1e-5))
print("cache of one block, keys:", tuple(cache[0][0].shape))
```

```
same tokens: True
without cache:   6950 tokens processed,   4530800 attention scores
with cache   :    119 tokens processed,     58640 attention scores
logits match when the prompt is split: True
cache of one block, keys: (1, 4, 12, 16)
```

Cùng 100 token sinh ra, y hệt nhau. Không cache, mô hình xử lý 20, rồi 21, ... rồi 119 token: tổng 6950. Có cache là 20 token prefill cộng 99 lượt một token: 119. Điểm attention giảm khoảng 77 lần.

So hai cách bằng `allclose` chứ không bằng `==`: tính từng phần có thể lệch nhau vài đơn vị ở chữ số cuối của số thực.

## Context dài vẫn đắt

`demo_length.py`:

```python
import torch

from cache import Work, forward
from model import TinyGPT

torch.manual_seed(0)
model = TinyGPT(vocab_size=100, block_size=2048, d_model=64, heads=4, layers=2).eval()


print("context  scores for ONE new token")
for context in (100, 400, 1600):
    with torch.no_grad():
        _, cache = forward(model, torch.zeros(1, context, dtype=torch.long))
        work = Work()
        forward(model, torch.zeros(1, 1, dtype=torch.long), cache, work)
    print(f"{context:7d}  {work.scores}")

# a hypothetical model of about 7 billion parameters: 32 layers, 4096 numbers per token, 2 bytes each
print("context  KV cache of one conversation")
for tokens in (1_000, 8_000, 128_000):
    size = 32 * 2 * 4096 * 2 * tokens
    print(f"{tokens:7d}  {size / 1024**3:.2f} GiB")
```

```
context  scores for ONE new token
    100  808
    400  3208
   1600  12808
context  KV cache of one conversation
   1000  0.49 GiB
   8000  3.91 GiB
 128000  62.50 GiB
```

Một token mới sau context 1600 tốn gần 16 lần điểm attention so với sau context 100. Và bộ nhớ tăng tuyến tính: với mô hình giả định 32 lớp, 4096 chiều, mỗi token giữ 0.5 MiB. Một hội thoại 128 nghìn token cần 62.5 GiB chỉ cho cache. Tính trên cả câu trả lời dài `n` token, tổng điểm attention tăng theo `n²`.

Vì vậy người ta tìm cách nén cache, chỉ cho nhìn một cửa sổ gần nhất, hoặc chia sẻ phần đầu giống nhau giữa các yêu cầu (**prefix caching**, cơ chế đứng sau prompt caching ở bài 039).

## Batching

`batching.py`:

```python
# module: how many forward passes a server needs, with static and with continuous batching


def static_batching(lengths, slots):
    """Fill the slots, wait until the longest request finishes, then take the next group."""
    steps = sum(max(lengths[i : i + slots]) for i in range(0, len(lengths), slots))
    return steps, sum(lengths) / (steps * slots)


def continuous_batching(lengths, slots):
    """A finished request frees its slot at once and the next waiting request takes it."""
    waiting, running, steps = list(lengths), [], 0
    while waiting or running:
        while waiting and len(running) < slots:
            running.append(waiting.pop(0))
        running = [left - 1 for left in running if left > 1]
        steps += 1
    return steps, sum(lengths) / (steps * slots)
```

`demo_batching.py`:

```python
from batching import continuous_batching, static_batching

lengths = [5, 90, 10, 8, 100, 6, 12, 9, 7, 80, 11, 5]  # tokens to generate per request
for name, run in (("static", static_batching), ("continuous", continuous_batching)):
    steps, used = run(lengths, slots=4)
    print(f"{name:10}: {steps} forward passes, {used:.0%} of the slots do useful work")
```

```
static    : 270 forward passes, 32% of the slots do useful work
continuous: 105 forward passes, 82% of the slots do useful work
```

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

```python
# module: solutions for the exercises


def cache_bytes(layers, d_model, tokens, bytes_per_number=2, batch=1):
    """Keys and values of every layer: 2 x d_model numbers per token and layer."""
    return batch * layers * 2 * d_model * tokens * bytes_per_number


def attention_scores(prompt, new, cached):
    """Scores for one head of one layer while generating `new` tokens after `prompt` tokens."""
    if cached:
        return prompt * prompt + sum(prompt + i for i in range(1, new))
    return sum((prompt + i) ** 2 for i in range(new))


def longest_fit(memory_bytes, layers, d_model, batch, bytes_per_number=2):
    """The largest context, in tokens, whose cache fits for a whole batch."""
    return memory_bytes // cache_bytes(layers, d_model, 1, bytes_per_number, batch)
```

# Lỗi hay gặp

`misconceptions.py`:

```python
import torch
import torch.nn.functional as F

from cache import forward
from model import TinyGPT

torch.manual_seed(0)
model = TinyGPT(vocab_size=100, block_size=64).eval()
prompt = torch.randint(100, (1, 10))

with torch.no_grad():
    whole, _ = forward(model, prompt)
    _, cache = forward(model, prompt[:, :9])

    print("1. positions restart at 0 for the new token")
    x = model.token(prompt[:, 9:]) + model.position(torch.tensor([0]))
    right = model.token(prompt[:, 9:]) + model.position(torch.tensor([9]))
    print("  same input vector:", torch.allclose(x, right))

    print("2. is_causal=True when the query is shorter than the keys")
    q, k, v = torch.randn(1, 1, 8), torch.randn(1, 5, 8), torch.randn(1, 5, 8)
    out = F.scaled_dot_product_attention(q, k, v, is_causal=True)
    print("  new token copies the FIRST value only:", torch.allclose(out, v[:, :1]))
    print("  same result without the mask       :", torch.allclose(F.scaled_dot_product_attention(q, k, v), v[:, :1]))

    print("3. reusing the cache of another prompt")
    other = torch.randint(100, (1, 9))
    _, wrong_cache = forward(model, other)
    wrong, _ = forward(model, prompt[:, 9:], wrong_cache)
    print("  logits still correct:", torch.allclose(wrong[:, -1], whole[:, -1]))
```

```
1. positions restart at 0 for the new token
  same input vector: False
2. is_causal=True when the query is shorter than the keys
  new token copies the FIRST value only: True
  same result without the mask       : False
3. reusing the cache of another prompt
  logits still correct: False
```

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
