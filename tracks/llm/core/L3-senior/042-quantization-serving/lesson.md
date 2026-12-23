---
title: "Lượng hóa và phục vụ mô hình"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L1-junior/019-ollama-local
  - tracks/llm/core/L3-senior/041-finetuning-lora
status: verified
scene3d: null
sources:
  - https://huggingface.co/docs/transformers/quantization/overview  # lượng hóa lưu trọng số bằng ít bit hơn; kích thước mô hình 8B theo số bit; các phương pháp (xem ngày 2026-12-23)
  - https://docs.vllm.ai/en/latest/  # các kiểu lượng hóa vLLM hỗ trợ, server tương thích OpenAI
  - https://docs.vllm.ai/en/latest/getting_started/quickstart/  # lệnh vllm serve và curl trong serve.sh
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Lượng hóa một ma trận thành int8 và int4, rồi khôi phục.
2. Đo kích thước và chất lượng ở từng số bit.
3. Ước lượng bộ nhớ cần để phục vụ một mô hình.
4. Nói được vLLM giúp gì và khi nào cần tới nó.

# Giải thích

Bài 019 chạy mô hình cục bộ bằng Ollama, bài 041 chỉnh mô hình. Vấn đề tiếp theo là kích thước: theo tài liệu Transformers, mô hình 8 tỷ tham số cần khoảng 16 GB cho trọng số ở dạng 2 byte mỗi số, khoảng 8 GB ở 8 bit, và 4–5 GB ở 4 bit.

## 1. Lượng hóa là làm tròn có hệ số

**Lượng hóa** (quantization) lưu mỗi trọng số bằng một số nguyên nhỏ cộng một hệ số dùng chung:

```text
scale    = giá trị tuyệt đối lớn nhất / 127      (int8)
integer  = round(w / scale)
w khôi phục = integer × scale
```

Sai số của mỗi số không quá nửa bước `scale`. Số bit càng ít, bước càng thưa.

## 2. Một scale cho bao nhiêu số?

Một scale cho cả ma trận thì một trọng số rất lớn sẽ kéo bước thưa ra, và các số nhỏ bị làm tròn về 0. Vì vậy người ta cho mỗi **hàng** (hoặc mỗi nhóm nhỏ) một scale riêng, tốn thêm một ít byte.

## 3. Phục vụ nhiều người

GPU phải chứa trọng số **và** KV cache của mọi hội thoại đang chạy (bài 049). Giảm kích thước trọng số để lại chỗ cho nhiều hội thoại hơn.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, khoảng một phút).

## Ví dụ mẫu (I Do): từ tám con số tới cả mô hình

`quant.py`:

```python
def quantize(weights, bits, per_row=True):
    """Symmetric quantization: integers in [-limit, limit] and one scale per row (or one for all)."""
    limit = 2 ** (bits - 1) - 1
    biggest = weights.abs().amax(dim=1, keepdim=True) if per_row else weights.abs().max()
    scale = biggest.clamp(min=1e-8) / limit
    return (weights / scale).round().clamp(-limit, limit).to(torch.int8), scale


def dequantize(integers, scale):
    return integers * scale


def pack4(integers):
    """Two 4-bit integers in one byte."""
    flat = (integers.flatten().to(torch.int16) + 8).to(torch.uint8)
    if flat.numel() % 2:
        flat = torch.cat([flat, flat.new_tensor([8])])
    return flat[0::2] | (flat[1::2] << 4)
```

Số nguyên nằm đối xứng quanh 0 nên không cần lưu điểm gốc. PyTorch không có kiểu int4 để dùng trực tiếp ở đây, nên `pack4` nhét hai số vào một byte.

`demo_numbers.py`:

```python
import torch

from quant import dequantize, pack4, quantize

weights = torch.tensor([[0.50, -0.21, 0.07, -0.02], [8.00, -0.21, 0.07, -0.02]])
for bits in (8, 4):
    for per_row in (True, False):
        integers, scale = quantize(weights, bits, per_row)
        back = dequantize(integers, scale)
        print(f"int{bits}, {'one scale per row' if per_row else 'one scale for all'}")
        print("  integers :", integers[0].tolist())
        print("  restored :", [round(x, 3) for x in back[0].tolist()])
integers, _ = quantize(weights, 4)
print("8 int4 numbers take", pack4(integers).numel(), "bytes")
```

```
int8, one scale per row
  integers : [127, -53, 18, -5]
  restored : [0.5, -0.209, 0.071, -0.02]
int8, one scale for all
  integers : [8, -3, 1, 0]
  restored : [0.504, -0.189, 0.063, 0.0]
int4, one scale per row
  integers : [7, -3, 1, 0]
  restored : [0.5, -0.214, 0.071, 0.0]
int4, one scale for all
  integers : [0, 0, 0, 0]
  restored : [0.0, 0.0, 0.0, 0.0]
8 int4 numbers take 4 bytes
```

Hàng đầu là các số nhỏ. Với một scale riêng, int8 khôi phục gần đúng và int4 vẫn giữ được hình dạng. Dùng chung scale với hàng có số 8.00, int4 biến **cả hàng** thành 0.

Bây giờ lượng hóa một mô hình đã huấn luyện: `TinyGPT` của bài 046 trên ngôn ngữ đồ chơi (`model.py`, `corpus.py`, `trainer.py`), chấm được từng câu nó viết.

`quant.py`:

```python
def size_in_bytes(model, bits, per_row=True):
    """Matrices are stored with `bits` per number plus 4-byte scales; vectors stay float32."""
    total = 0
    for p in model.parameters():
        if p.dim() < 2 or bits == 32:
            total += p.numel() * 4
        else:
            scales = p.size(0) if per_row else 1
            total += (p.numel() * bits + 7) // 8 + scales * 4
    return total


@torch.no_grad()
def quantized_copy(model, bits, per_row=True):
    """The model with every matrix rounded. It still computes in float32."""
    model = copy.deepcopy(model)
    for p in model.parameters():
        if p.dim() == 2:
            p.copy_(dequantize(*quantize(p, bits, per_row)))
    return model
```

`demo_model.py`:

```python
import torch

from corpus import split, stream
from quant import quantized_copy, size_in_bytes
from trainer import evaluate, run, sample, score

torch.set_num_threads(1)
model, _ = run(steps=300)
held_out = stream(split()[1], 4000, seed=1)
full = size_in_bytes(model, 32)

print("weights              bytes  smaller   loss  correct sentences")
for bits, per_row in ((32, True), (8, True), (4, True), (4, False), (3, True), (2, True), (2, False)):
    small = model if bits == 32 else quantized_copy(model, bits, per_row)
    size = size_in_bytes(model, bits, per_row)
    name = "float32" if bits == 32 else f"int{bits}, {'per row' if per_row else 'one scale'}"
    correct, _ = score(sample(small, 500))
    print(f"{name:17} {size:8d} {full / size:7.1f}x {evaluate(small, held_out):6.2f} {correct:8.2f}")
```

```
weights              bytes  smaller   loss  correct sentences
float32             431560     1.0x   1.02     0.98
int8, per row       118508     3.6x   1.02     0.98
int4, per row        65484     6.6x   1.03     0.98
int4, one scale      60436     7.1x   1.03     0.97
int3, per row        52228     8.3x   1.04     0.98
int2, per row        38972    11.1x   1.56     0.24
int2, one scale      33924    12.7x   3.71     0.00
```

Đọc bảng:

- **int8**: loss và tỷ lệ câu đúng không đổi ở hai chữ số, kích thước giảm 3.6 lần. Không phải 4 lần, vì các vector (bias, LayerNorm) vẫn là float32 và mỗi scale tốn 4 byte.
- **int4 và int3**: loss nhích nhẹ, câu vẫn đúng.
- **int2**: chất lượng sụp. Mỗi số chỉ còn ba giá trị.
- Ở int2, một scale mỗi hàng cho 0.24, một scale chung cho 0.00.

Mô hình đồ chơi làm một việc rất dễ nên chịu được ít bit. Với mô hình thật, ngưỡng khác và phải đo bằng **bộ eval của bạn**.

Bài này chỉ làm tròn trọng số rồi tính bằng float32, nên đo được dung lượng lưu và chất lượng, **không** đo tốc độ. Thư viện thật (bitsandbytes, GPTQ, AWQ, GGUF, …) có kernel tính trực tiếp trên số đã lượng hóa và cách chọn scale tốt hơn.

## Phục vụ bằng vLLM

**vLLM** là máy phục vụ mã nguồn mở: continuous batching và quản lý KV cache (bài 049), mở API tương thích OpenAI, và đọc được nhiều kiểu checkpoint đã lượng hóa. `serve.sh` theo trang quickstart. Nó cần GPU và **chưa được chạy** cho bài này.

```bash
#!/usr/bin/env bash
# NOT RUN for this lesson: needs a GPU. Commands as in the vLLM quickstart.
pip install vllm
vllm serve Qwen/Qwen2.5-1.5B-Instruct # an OpenAI-compatible server on port 8000

# from another terminal:
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{"model": "Qwen/Qwen2.5-1.5B-Instruct", "messages": [{"role": "user", "content": "Xin chào"}]}'
```

Một người dùng trên máy cá nhân: Ollama là đủ. Nhiều người cùng lúc trên GPU riêng: xét vLLM. Chưa chắc cần tự vận hành: dùng API của nhà cung cấp.

## Cùng làm (We Do): tám số nguyên 8 bit

Lượng hóa `w = [0.9, -0.3]` bằng int8 với một scale:

```text
scale    = ____ / 127  ≈ 0.007087
integers = [round(0.9 / scale), round(-0.3 / scale)] = [____, ____]
khôi phục số thứ hai = ____ × scale ≈ -0.2976
```

Gợi ý: scale lấy theo giá trị tuyệt đối lớn nhất.

Đáp án: `0.9`, `127`, `-42`, `-42`.

## Tự làm (You Do)

1. `weight_gigabytes(parameters, bits)`.
2. `max_conversations(gpu_gigabytes, parameters, bits, cache_gigabytes_each, reserve)`: còn chỗ cho bao nhiêu KV cache.
3. `quantize_asymmetric(values, bits)`: số nguyên không dấu có điểm gốc, cho dữ liệu không đối xứng quanh 0.

Lời giải (`solutions.py`, được test trong `test_quant.py`):

```python
# module: solutions for the exercises
import torch


def weight_gigabytes(parameters, bits):
    return parameters * bits / 8 / 1e9


def max_conversations(gpu_gigabytes, parameters, bits, cache_gigabytes_each, reserve=0.1):
    """How many KV caches fit beside the weights, keeping a share of the memory free."""
    free = gpu_gigabytes * (1 - reserve) - weight_gigabytes(parameters, bits)
    return max(0, int(free / cache_gigabytes_each))


def quantize_asymmetric(values, bits=8):
    """Unsigned integers with a zero point, for data that is not centred on zero."""
    low, high = values.min(), values.max()
    scale = (high - low).clamp(min=1e-8) / (2**bits - 1)
    return ((values - low) / scale).round().to(torch.uint8), scale, low
```

# Lỗi hay gặp

`misconceptions.py`:

```python
import torch

from quant import pack4, quantize

print("1. casting without clamping")
print("  130 as int8:", torch.tensor(130.0).to(torch.int32).to(torch.int8).item())

print("2. int4 values kept in an int8 tensor")
integers, _ = quantize(torch.randn(100, 100), 4)
print("  int8 tensor:", integers.numel() * integers.element_size(), "bytes")
print("  packed     :", pack4(integers).numel(), "bytes")

print("3. one scale when one weight is much larger")
weights = torch.tensor([[0.05, -0.03, 0.02], [6.00, 0.01, -0.02]])
for per_row in (False, True):
    integers, _ = quantize(weights, 8, per_row)
    print(f"  per_row={per_row}: first row becomes {integers[0].tolist()}")
```

```
1. casting without clamping
  130 as int8: -126
2. int4 values kept in an int8 tensor
  int8 tensor: 10000 bytes
  packed     : 5000 bytes
3. one scale when one weight is much larger
  per_row=False: first row becomes [1, -1, 0]
  per_row=True: first row becomes [127, -76, 51]
```

1. **Ép kiểu mà không `clamp`.** 130 thành -126, không báo lỗi. `quantize` chặn trong khoảng trước khi ép.
2. **Để int4 trong tensor int8.** Không tiết kiệm được byte nào; phải đóng gói.
3. **Một scale cho ma trận có số lớn lạc loài.** Hàng số nhỏ mất gần hết độ phân giải.
4. **Tính bộ nhớ chỉ có trọng số.** Cache của nhiều hội thoại có thể lớn hơn phần trọng số bạn vừa tiết kiệm.
5. **Chọn mức lượng hóa theo dung lượng rồi thôi.** Đo lại chất lượng, nhất là với tiếng Việt và với việc cần suy luận nhiều bước.

# Tóm tắt

- Lượng hóa: số nguyên nhỏ nhân hệ số dùng chung.
- int8 gần như không mất; càng ít bit càng phải đo.
- Scale theo hàng hay nhóm nhỏ chống được số lạc loài.
- Bộ nhớ phục vụ gồm trọng số cộng KV cache.
- vLLM cho nhiều người dùng trên GPU riêng; Ollama cho một máy.

Bài tiếp theo: `043-mini-project-production`, ghép thành một trợ lý chạy thật.
