---
title: "Fine-tuning bằng LoRA"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L2-mid/027-mini-project-rag-doc
  - tracks/llm/core/L2-mid/032-automated-evals
status: verified
scene3d: null
sources:
  - https://arxiv.org/abs/2106.09685  # LoRA: đóng băng trọng số gốc, hai ma trận hạng thấp A và B, B khởi tạo bằng 0, gộp lại khi triển khai
  - https://huggingface.co/docs/peft/index  # thư viện PEFT
  - https://huggingface.co/docs/peft/quicktour  # LoraConfig, get_peft_model, save_pretrained chỉ lưu adapter (xem ngày 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Quyết định khi nào nên fine-tune, khi nào dùng prompt hoặc RAG.
2. Viết một lớp LoRA và đóng băng phần còn lại của mô hình.
3. Huấn luyện, gộp và lưu adapter.
4. Đo được mô hình đã quên gì sau khi fine-tune.

# Giải thích

Bài 027 đưa tài liệu vào prompt (RAG), bài 032 chấm mô hình bằng bộ eval. **Fine-tuning** là bước khác hẳn: huấn luyện tiếp để **đổi trọng số**.

## 1. Thử cái rẻ trước

| Vấn đề | Thử trước |
|---|---|
| Thiếu kiến thức riêng hoặc mới | RAG |
| Sai định dạng, sai giọng | prompt rõ hơn, thêm ví dụ, structured output |
| Đã làm hết mà eval vẫn không đạt, và có hàng trăm ví dụ tốt | fine-tune |

Fine-tuning dạy **cách** trả lời tốt hơn là dạy **sự kiện**. Sự kiện đổi thì sửa tài liệu dễ hơn huấn luyện lại.

## 2. LoRA

Fine-tune đầy đủ sửa mọi trọng số: tốn bộ nhớ, và mỗi phiên bản là một bản sao cả mô hình. **LoRA** (low-rank adaptation) giữ nguyên ma trận gốc `W` và học một phần bù nhỏ:

```text
y = W x + (α / r) · B (A x)
W : (ra × vào), đóng băng
A : (r × vào)     B : (ra × r)      r nhỏ, ví dụ 8
```

Chỉ `A` và `B` được huấn luyện. `B` bắt đầu bằng 0 nên lúc đầu mô hình y hệt bản gốc. `α / r` là hệ số tỷ lệ. Học xong có thể cộng `B A` vào `W`, mô hình chạy nhanh như cũ. Phần lưu lại, gọi là **adapter**, chỉ gồm `A` và `B`.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU). Mô hình của bài rất nhỏ nên không cần GPU. Với mô hình thật, roadmap tính là cần thuê GPU; script cho việc đó ở cuối phần này và **chưa được chạy**.

## Ví dụ mẫu (I Do): đổi định dạng câu trả lời

Mô hình gốc trả lời `hỏi giờ` bằng `dạ bảy .`. Ta muốn `đáp bảy !`. Dữ liệu fine-tune chỉ có 5 chủ đề; 3 chủ đề còn lại (`world.py`) để xem mô hình có giữ được nội dung không.

`lora.py`:

```python
# module: LoRA written by hand
import math

import torch
from torch import nn


class LoRALinear(nn.Module):
    """y = W x + (alpha / r) * B (A x), where W stays frozen."""

    def __init__(self, base, rank, alpha):
        super().__init__()
        self.base = base.requires_grad_(False)
        self.a = nn.Parameter(torch.empty(rank, base.in_features))
        self.b = nn.Parameter(torch.zeros(base.out_features, rank))  # zero: no change before training
        nn.init.kaiming_uniform_(self.a, a=math.sqrt(5))
        self.scale = alpha / rank

    def forward(self, x):
        return self.base(x) + self.scale * (x @ self.a.T @ self.b.T)

    def merged(self):
        """An ordinary Linear layer that computes the same thing."""
        linear = nn.Linear(self.base.in_features, self.base.out_features)
        with torch.no_grad():
            linear.weight.copy_(self.base.weight + self.scale * self.b @ self.a)
            linear.bias.copy_(self.base.bias)
        return linear


def add_lora(model, rank, alpha=None):
    """Freeze the model and wrap every Linear layer. Changes the model in place."""
    model.requires_grad_(False)
    for module in list(model.modules()):
        for name, child in list(module.named_children()):
            if isinstance(child, nn.Linear):
                setattr(module, name, LoRALinear(child, rank, alpha or rank))
    return model


def merge(model):
    for module in list(model.modules()):
        for name, child in list(module.named_children()):
            if isinstance(child, LoRALinear):
                setattr(module, name, child.merged())
    return model


def trainable(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


def adapter_state(model):
    """Only what has to be saved and shipped."""
    return {name: p for name, p in model.named_parameters() if p.requires_grad}
```

Mô hình là `TinyGPT` trong `model.py`. `add_lora` đóng băng cả mô hình rồi bọc từng lớp `Linear`; tham số duy nhất còn `requires_grad` là `a` và `b`.

`demo_lora.py`:

```python
import copy

import torch

from lora import LoRALinear, add_lora, adapter_state, merge, trainable
from train import answer, fine_tune, pretrain
from world import TUNE_TOPICS

torch.set_num_threads(1)
base = pretrain()
total = sum(p.numel() for p in base.parameters())
print("base      :", " ".join(answer(base, "giờ")))

model = add_lora(copy.deepcopy(base), rank=4)
print("with LoRA, before training:", " ".join(answer(model, "giờ")))
print(f"trainable: {trainable(model)} of {total} original parameters ({trainable(model) / total:.0%})")

frozen = {n: p.clone() for n, p in model.named_parameters() if not p.requires_grad}
fine_tune(model)
print("after training:", " ".join(answer(model, "giờ")))
print("frozen weights unchanged:", all(torch.equal(frozen[n], p) for n, p in model.named_parameters() if n in frozen))
print("adapter tensors to save:", len(adapter_state(model)))

ids = torch.tensor([[0, 5, 3]])
with torch.no_grad():
    before = model(ids)
    merge(model)
    print("merged model gives the same logits:", torch.allclose(before, model(ids), atol=1e-5))
print("LoRA layers left:", sum(isinstance(m, LoRALinear) for m in model.modules()))
```

```
base      : dạ bảy .
with LoRA, before training: dạ bảy .
trainable: 8532 of 103125 original parameters (8%)
after training: đáp bảy !
frozen weights unchanged: True
adapter tensors to save: 18
merged model gives the same logits: True
LoRA layers left: 0
```

Trước khi huấn luyện mô hình trả lời như cũ, sau đó theo định dạng mới. Trọng số đóng băng không đổi một bit, và gộp xong thì không còn lớp LoRA nào mà kết quả vẫn thế.

## Đo cái đã mất

`train.py`:

```python
def scores(model, topics):
    """(share in the new format, share with the right content)."""
    answers = [answer(model, t) for t in topics]
    new_format = sum((a[0], a[2]) == NEW for a in answers) / len(topics)
    content = sum(a[1] == ANSWERS[t] for t, a in zip(topics, answers)) / len(topics)
    return new_format, content
```

`demo_compare.py`:

```python
import copy

import torch

from lora import add_lora, trainable
from train import fine_tune, pretrain, scores
from world import HELD_OUT, TUNE_TOPICS

torch.set_num_threads(1)
methods = (("base", None), ("full fine-tune", 0), ("LoRA rank 1", 1), ("LoRA rank 4", 4))
rows = {name: [] for name, _ in methods}
weights = {}
for seed in (0, 1, 2):
    base = pretrain(seed)
    for name, rank in methods:
        model = copy.deepcopy(base)
        if rank is not None:
            fine_tune(add_lora(model, rank) if rank else model)
        weights[name] = 0 if rank is None else trainable(model)
        rows[name].append((*scores(model, TUNE_TOPICS), *scores(model, HELD_OUT)))

print("averages of 3 seeds    tuned topics      held-out topics")
print("                trained  format content    format content")
for name, values in rows.items():
    f1, c1, f2, c2 = (sum(column) / len(column) for column in zip(*values))
    print(f"{name:15} {weights[name]:7d}  {f1:6.1f} {c1:7.1f}    {f2:6.1f} {c2:7.1f}")
```

```
averages of 3 seeds    tuned topics      held-out topics
                trained  format content    format content
base                  0     0.0     1.0       0.0     1.0
full fine-tune   103125     1.0     1.0       1.0     0.1
LoRA rank 1        2133     1.0     1.0       1.0     0.9
LoRA rank 4        8532     1.0     1.0       1.0     0.6
```

Cả ba cách đều học được định dạng, kể cả cho chủ đề chưa thấy. Khác nhau ở cột cuối:

- **Fine-tune đầy đủ** làm mất gần hết nội dung của 3 chủ đề không có trong dữ liệu: 0.1.
- **LoRA rank 1** giữ được 0.9, huấn luyện khoảng 2% số trọng số.
- **Rank 4** tự do hơn nên trôi nhiều hơn: 0.6.

Đây là mô hình đồ chơi và trung bình của 3 seed; đừng đọc thành "rank 1 luôn tốt nhất". Với việc khó hơn, rank quá nhỏ sẽ không học nổi. Bài học mang theo là **cách đo**: luôn giữ một bộ eval cho những thứ mô hình đã làm được trước khi fine-tune.

## Trên mô hình thật

`peft_full.py` làm cùng việc với thư viện PEFT trên `Qwen/Qwen3-0.6B`. Nó tải mô hình và cần GPU để chạy trong thời gian hợp lý; bài này chỉ kiểm rằng file đúng cú pháp.

```python
"""LoRA on a real model with PEFT. NOT RUN for this lesson: it downloads a model and wants a GPU.

pip install torch transformers==5.27.1 peft==0.22.0
python peft_full.py train.jsonl       # one {"prompt": ..., "answer": ...} per line
"""
import json
import sys

import torch
from peft import LoraConfig, TaskType, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL = "Qwen/Qwen3-0.6B"


def main(path):
    tokenizer = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype="auto", device_map="auto")
    config = LoraConfig(
        task_type=TaskType.CAUSAL_LM, r=8, lora_alpha=16, lora_dropout=0.05,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
    )
    model = get_peft_model(model, config)
    model.print_trainable_parameters()

    with open(path, encoding="utf-8") as lines:
        examples = [json.loads(line) for line in lines]
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=2e-4)
    model.train()
    for epoch in range(3):
        for example in examples:  # batch of 1 keeps the script short
            messages = [{"role": "user", "content": example["prompt"]}, {"role": "assistant", "content": example["answer"]}]
            ids = tokenizer.apply_chat_template(messages, return_tensors="pt", return_dict=True).to(model.device)
            loss = model(**ids, labels=ids["input_ids"]).loss
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        print(f"epoch {epoch}: last loss {loss.item():.3f}")
    model.save_pretrained("adapter")  # only the LoRA weights


if __name__ == "__main__":
    main(sys.argv[1])
```

Với dự án thật: tách dữ liệu train và eval trước, chấm mô hình gốc trước khi huấn luyện, và kiểm giấy phép của mô hình và dữ liệu.

## Cùng làm (We Do): đếm tham số

Một lớp `Linear` từ 4096 sang 4096, rank 8:

```text
W gốc   : 4096 × ____ = 16777216
A       : ____ × 4096 = 32768
B       : 4096 × 8    = ____
tỷ lệ   : (32768 + 32768) / 16777216 ≈ ____ %
```

Gợi ý: `A` nhận đầu vào, `B` cho đầu ra, cả hai chỉ dày `r`.

Đáp án: `4096`, `8`, `32768`, `0.39`.

## Tự làm (You Do)

1. `lora_parameters(in_features, out_features, rank)`.
2. `adapter_megabytes(layers, in_features, out_features, rank, bytes_per_number)`.
3. `next_step(...)`: với một việc đã có bộ eval, trả `"rag"`, `"prompt"`, `"fine-tune"` hoặc `"collect examples"`.

Lời giải (`solutions.py`, được test trong `test_lora.py`):

```python
# module: solutions for the exercises


def lora_parameters(in_features, out_features, rank):
    """Trainable numbers that LoRA adds to one Linear layer."""
    return rank * in_features + out_features * rank


def adapter_megabytes(layers, in_features, out_features, rank, bytes_per_number=2):
    return layers * lora_parameters(in_features, out_features, rank) * bytes_per_number / 1e6


def next_step(needs_private_or_fresh_facts, prompt_with_examples_passes_eval, has_hundreds_of_examples):
    """What to try next for a task that has an evaluation set."""
    if needs_private_or_fresh_facts:
        return "rag"
    if prompt_with_examples_passes_eval:
        return "prompt"
    return "fine-tune" if has_hundreds_of_examples else "collect examples"
```

# Lỗi hay gặp

`misconceptions.py`:

```python
import copy

import torch

from lora import LoRALinear, add_lora, adapter_state, trainable
from train import answer, fine_tune, pretrain

torch.set_num_threads(1)
base = pretrain()
ids = torch.tensor([[0, 5]])

print("1. B not initialised to zero")
model = add_lora(copy.deepcopy(base), rank=4)
with torch.no_grad():
    for layer in model.modules():
        if isinstance(layer, LoRALinear):
            torch.nn.init.normal_(layer.b)
    print("  same output as the base before training:", torch.allclose(model(ids), base(ids)))

print("2. dropping alpha / r when merging")
tuned = fine_tune(add_lora(copy.deepcopy(base), rank=4, alpha=16))
layer = tuned.head
with torch.no_grad():
    x = torch.randn(2, layer.base.in_features)
    wrong = torch.nn.functional.linear(x, layer.base.weight + layer.b @ layer.a, layer.base.bias)
    print("  merged without the scale is equal:", torch.allclose(layer(x), wrong))
    print("  merged() is equal                :", torch.allclose(layer(x), layer.merged()(x), atol=1e-4))

print("3. loading an adapter onto another base model")
adapter = {name: p.detach().clone() for name, p in adapter_state(tuned).items()}
other = add_lora(pretrain(seed=7), rank=4, alpha=16)
other.load_state_dict(adapter, strict=False)
print("  right base:", " ".join(answer(tuned, "giờ")))
print("  other base:", " ".join(answer(other, "giờ")) != " ".join(answer(tuned, "giờ")))

print("4. forgetting to freeze")
model = add_lora(copy.deepcopy(base), rank=4)
model.requires_grad_(True)
print("  trainable:", trainable(model), "instead of", trainable(add_lora(copy.deepcopy(base), rank=4)))
```

```
1. B not initialised to zero
  same output as the base before training: False
2. dropping alpha / r when merging
  merged without the scale is equal: False
  merged() is equal                : True
3. loading an adapter onto another base model
  right base: đáp bảy !
  other base: True
4. forgetting to freeze
  trainable: 111657 instead of 8532
```

1. **`B` không bằng 0.** Mô hình đã khác trước khi học một bước nào.
2. **Gộp mà quên `α / r`.** Kết quả sau gộp khác lúc huấn luyện. Luôn so đầu ra trước và sau khi gộp.
3. **Gắn adapter vào mô hình gốc khác.** Không báo lỗi vì shape khớp, nhưng câu trả lời khác. Ghi rõ tên và phiên bản mô hình gốc cùng adapter.
4. **Quên đóng băng.** Bạn đang fine-tune đầy đủ cộng thêm LoRA.

# Tóm tắt

- Thử prompt và RAG trước; fine-tune khi có eval chứng minh cần.
- LoRA: `W` đóng băng, học `A` và `B` hạng thấp, `B` bắt đầu bằng 0.
- Adapter nhỏ, gộp được vào `W`, chỉ đúng với mô hình gốc của nó.
- Đo cả việc mới lẫn việc cũ: fine-tune có thể làm mô hình quên.

Bài tiếp theo: `042-quantization-serving`, làm mô hình nhỏ lại để phục vụ.
