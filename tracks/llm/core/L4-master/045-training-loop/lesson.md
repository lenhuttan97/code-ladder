---
title: "Vòng lặp huấn luyện"
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L4-master/044-transformer-from-scratch
status: verified
scene3d: null
sources:
  - https://docs.pytorch.org/tutorials/beginner/introyt/trainingyt.html  # thứ tự zero_grad, forward, loss, backward, step; train() và eval(); đánh giá trên tập kiểm tra
  - https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html  # checkpoint gồm model và optimizer; torch.load(weights_only=True)
  - https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html  # đầu vào là logits chưa chuẩn hóa
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tính cross-entropy bằng tay và đối chiếu với PyTorch.
2. Viết vòng lặp huấn luyện gồm forward, loss, backward và cập nhật trọng số.
3. Đánh giá mô hình trên phần dữ liệu nó không học.
4. Lưu checkpoint đủ để huấn luyện tiếp mà kết quả không đổi.

# Giải thích

Bài 044 dựng được khối transformer, nhưng trọng số của nó là số ngẫu nhiên. **Huấn luyện** là sửa dần các số đó để mô hình đoán token kế tiếp đúng hơn.

## 1. Loss: một con số nói mô hình sai bao nhiêu

Mô hình cho mỗi token có thể đứng tiếp theo một điểm, gọi là **logit**. `softmax` đổi logit thành xác suất. **Cross-entropy** là `-ln` của xác suất mà mô hình đặt cho token đúng. Đoán chắc và đúng thì loss gần 0. Đặt xác suất thấp cho token đúng thì loss lớn.

Mô hình chưa học gì coi mọi ký tự như nhau, nên loss của nó quanh `ln(số ký tự)`. Số này giúp bạn phát hiện lỗi ngay ở bước đầu.

## 2. Một bước cập nhật

```text
zero_grad   xóa gradient cũ
forward     tính dự đoán và loss
backward    tính gradient: loss đổi thế nào khi mỗi trọng số đổi một chút
step        optimizer dời trọng số ngược chiều gradient
```

**Optimizer** quyết định dời bao xa. SGD lấy `w = w - lr × grad`, với `lr` là **learning rate**. AdamW, thường dùng cho transformer, còn nhớ gradient của các bước trước để chỉnh bước đi cho từng trọng số.

## 3. Train và validation

Loss trên dữ liệu đã học chỉ cho biết mô hình nhớ được gì. Vì vậy ta giữ lại một phần dữ liệu, gọi là **validation**, không cho học, và đo loss trên đó. Khi đo, gọi `model.eval()` và tắt gradient bằng `torch.no_grad()`.

## 4. Checkpoint

**Checkpoint** là file ghi trạng thái để dừng rồi chạy tiếp. Trọng số chưa đủ: AdamW có trạng thái riêng, và bộ sinh số ngẫu nhiên đang chọn batch cũng vậy.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, vài chục giây).

## Ví dụ mẫu (I Do): từ một trọng số tới cả mô hình

Bắt đầu với loss của một lần đoán:

`demo_loss.py`:

```python
import math

import torch
import torch.nn.functional as F

logits = torch.tensor([2.0, 1.0, 0.0])  # scores for 3 possible next tokens
target = 0

probabilities = logits.exp() / logits.exp().sum()
print("probabilities:", [round(p, 3) for p in probabilities.tolist()])
print("loss by hand :", round(-math.log(probabilities[target].item()), 4))
print("cross_entropy:", round(F.cross_entropy(logits[None], torch.tensor([target])).item(), 4))
for wrong_or_right, index in (("target has the highest score", 0), ("target has the lowest score", 2)):
    print(f"{wrong_or_right}: {F.cross_entropy(logits[None], torch.tensor([index])).item():.2f}")
```

```
probabilities: [0.665, 0.245, 0.09]
loss by hand : 0.4076
cross_entropy: 0.4076
target has the highest score: 0.41
target has the lowest score: 2.41
```

Token đúng được 0.665 xác suất nên loss là `-ln(0.665) = 0.41`. Chú ý `F.cross_entropy` nhận **logit**, không nhận xác suất: nó tự làm `softmax` bên trong.

Tiếp theo, bốn bước cập nhật trên đúng một trọng số, để gradient tính tay được:

`demo_step.py`:

```python
import torch

# one weight, one example: prediction = w * x, loss = (prediction - y)^2
x, y, lr = 3.0, 12.0, 0.05
w = torch.tensor(1.0, requires_grad=True)
optimizer = torch.optim.SGD([w], lr=lr)

for step in range(1, 4):
    optimizer.zero_grad()
    loss = (w * x - y) ** 2
    loss.backward()
    by_hand = 2 * (w.item() * x - y) * x
    print(f"step {step}: w={w.item():.2f} loss={loss.item():.2f} grad={w.grad.item():.2f} by hand={by_hand:.2f}")
    optimizer.step()
print(f"after 3 steps: w={w.item():.2f} (the answer is {y / x:.0f})")
```

```
step 1: w=1.00 loss=81.00 grad=-54.00 by hand=-54.00
step 2: w=3.70 loss=0.81 grad=-5.40 by hand=-5.40
step 3: w=3.97 loss=0.01 grad=-0.54 by hand=-0.54
after 3 steps: w=4.00 (the answer is 4)
```

Ở bước 1, dự đoán là 3 trong khi đáp án 12, gradient `2 × (3 - 12) × 3 = -54`. Gradient âm nghĩa là tăng `w` thì loss giảm, và `w` đi từ 1 lên 3.7.

Bây giờ tới mô hình thật. Dữ liệu là một đoạn văn ngắn tôi viết cho bài này (`data.py`), mỗi **ký tự** là một token. Đích của một cửa sổ là chính nó dịch sang một ký tự:

```python
def get_batch(data, block_size, batch_size, generator):
    """Random windows of the text; the target is the same window shifted by one character."""
    starts = torch.randint(len(data) - block_size, (batch_size,), generator=generator)
    x = torch.stack([data[s : s + block_size] for s in starts])
    y = torch.stack([data[s + 1 : s + block_size + 1] for s in starts])
    return x, y
```

`trainer.py`:

```python
def loss_on(model, x, y):
    logits = model(x)  # (batch, tokens, vocabulary)
    return F.cross_entropy(logits.flatten(0, 1), y.flatten())


def train(model, optimizer, generator, data, steps):
    model.train()
    for _ in range(steps):
        x, y = get_batch(data, BLOCK, BATCH, generator)
        optimizer.zero_grad()
        loss = loss_on(model, x, y)
        loss.backward()
        optimizer.step()


@torch.no_grad()
def evaluate(model, data, batches=20):
    model.eval()
    generator = torch.Generator().manual_seed(123)  # the same batches every time
    losses = [loss_on(model, *get_batch(data, BLOCK, BATCH, generator)).item() for _ in range(batches)]
    return sum(losses) / len(losses)
```

`logits` có ba chiều (batch, token, từ vựng), còn `cross_entropy` muốn mỗi hàng một lần đoán, nên ta `flatten` hai chiều đầu. `evaluate` dùng bộ sinh số có seed cố định để mọi lần đo trên cùng các batch; nếu không, đường loss rung theo batch chứ không theo mô hình.

`demo_train.py` huấn luyện một mô hình nhỏ (`TinyGPT` trong `model.py`: hai khối của bài 044):

```python
import math

import torch

from data import CHARS, TEXT, splits
from trainer import evaluate, new_run, train

torch.set_num_threads(1)
train_data, val_data = splits()
model, optimizer, generator = new_run()
print(f"characters: {len(TEXT)}, vocabulary: {len(CHARS)}")
print(f"train: {len(train_data)}, validation: {len(val_data)}")

start = evaluate(model, train_data)
print(f"loss of an untrained model is near ln({len(CHARS)}) = {math.log(len(CHARS)):.2f}:", abs(start - math.log(len(CHARS))) < 0.4)

done = 0
history = []
for target in (100, 200, 400, 800):
    train(model, optimizer, generator, train_data, target - done)
    done = target
    history.append((done, evaluate(model, train_data), evaluate(model, val_data)))

for step, train_loss, val_loss in history:
    print(f"step {step:4d}: train {train_loss:.1f}  validation {val_loss:.1f}")
```

```
characters: 784, vocabulary: 68
train: 705, validation: 79
loss of an untrained model is near ln(68) = 4.22: True
step  100: train 1.1  validation 2.5
step  200: train 0.2  validation 3.5
step  400: train 0.1  validation 4.5
step  800: train 0.1  validation 4.5
```

Đọc hai cột cùng nhau. Loss train xuống 0.1: mô hình gần như thuộc lòng 705 ký tự. Loss validation lại **tăng** sau bước 100: càng thuộc lòng, nó càng đoán sai đoạn chưa thấy, và đoán sai một cách tự tin. Đó là **overfitting**. Với dữ liệu nhỏ thế này điều đó là tất yếu; ở đây checkpoint đáng giữ là checkpoint có validation thấp nhất, không phải checkpoint cuối.

## Checkpoint: dừng rồi chạy tiếp

```python
def save(path, model, optimizer, generator, step):
    torch.save(
        {"model": model.state_dict(), "optimizer": optimizer.state_dict(), "batches": generator.get_state(), "step": step},
        path,
    )


def load(path, model, optimizer, generator):
    checkpoint = torch.load(path, weights_only=True)
    model.load_state_dict(checkpoint["model"])
    optimizer.load_state_dict(checkpoint["optimizer"])
    generator.set_state(checkpoint["batches"])
    return checkpoint["step"]
```

`demo_checkpoint.py` so hai đường: chạy 100 bước liền, và chạy 50 bước, lưu, nạp vào một mô hình mới, chạy 50 bước nữa.

```python
import tempfile
from pathlib import Path

import torch

from data import splits
from trainer import load, new_run, save, train

torch.set_num_threads(1)
data, _ = splits()


def same(a, b):
    return all(torch.equal(x, y) for x, y in zip(a.state_dict().values(), b.state_dict().values()))


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "checkpoint.pt"
    model, optimizer, generator = new_run()
    train(model, optimizer, generator, data, 50)
    save(path, model, optimizer, generator, step=50)
    train(model, optimizer, generator, data, 50)  # 100 steps without stopping

    resumed, resumed_optimizer, resumed_generator = new_run(seed=99)
    print("loaded step:", load(path, resumed, resumed_optimizer, resumed_generator))
    train(resumed, resumed_optimizer, resumed_generator, data, 50)
    print("full checkpoint gives the same weights:", same(model, resumed))

    for part in ("optimizer", "batches"):
        other, other_optimizer, other_generator = new_run(seed=99)
        checkpoint = torch.load(path, weights_only=True)
        other.load_state_dict(checkpoint["model"])
        if part != "optimizer":
            other_optimizer.load_state_dict(checkpoint["optimizer"])
        if part != "batches":
            other_generator.set_state(checkpoint["batches"])
        train(other, other_optimizer, other_generator, data, 50)
        print(f"without the {part} state, same weights:", same(model, other))
```

```
loaded step: 50
full checkpoint gives the same weights: True
without the optimizer state, same weights: False
without the batches state, same weights: False
```

Đủ ba trạng thái thì hai đường cho trọng số giống nhau từng bit. Thiếu trạng thái optimizer hoặc bộ chọn batch thì khác. Sự trùng khớp này có điều kiện: cùng máy, cùng bản PyTorch, ở đây thêm một luồng CPU. PyTorch không hứa kết quả giống hệt giữa các bản hay các thiết bị khác nhau.

## Cùng làm (We Do): dừng sớm

Giữ lại trọng số có validation thấp nhất và dừng khi nó không cải thiện nữa. Điền chỗ trống:

```python
best, waited = float("inf"), 0
while waited < 3:
    train(model, optimizer, generator, train_data, 50)
    current = evaluate(model, ____)
    if current < best:
        best, waited = current, ____
        save("best.pt", model, optimizer, generator, step=0)
    else:
        waited += ____
```

Gợi ý: đo trên phần mô hình không học, và `waited` đếm số lần **liên tiếp** không cải thiện.

Đáp án: `val_data`, `0`, `1`. Đo trên `train_data` thì loss cứ giảm và vòng lặp không bao giờ dừng đúng lúc.

## Tự làm (You Do)

1. `estimate_loss(model, data)`: đo loss trên các batch cố định và trả mô hình về đúng chế độ (`train` hoặc `eval`) như trước khi gọi.
2. `learning_rate(step, warmup, peak)`: tăng tuyến tính tới `peak` rồi giữ nguyên (**warmup**).
3. `clipped_step(model, optimizer, loss, max_norm)`: cập nhật một bước với độ dài gradient bị giới hạn, dùng `torch.nn.utils.clip_grad_norm_`.

Lời giải (`solutions.py`, được test trong `test_trainer.py`):

```python
# module: solutions for the exercises
import torch

from data import get_batch
from trainer import BATCH, BLOCK, loss_on


@torch.no_grad()
def estimate_loss(model, data, batches=10, seed=123):
    """Mean loss on fixed batches. Puts the model back in the mode it was in."""
    was_training = model.training
    model.eval()
    generator = torch.Generator().manual_seed(seed)
    total = sum(loss_on(model, *get_batch(data, BLOCK, BATCH, generator)).item() for _ in range(batches))
    model.train(was_training)
    return total / batches


def learning_rate(step, warmup, peak):
    """Rise linearly to `peak` during the first `warmup` steps, then stay there."""
    return peak * min(1.0, (step + 1) / warmup)


def clipped_step(model, optimizer, loss, max_norm=1.0):
    """One update with the gradient norm limited to max_norm. Returns the norm before clipping."""
    optimizer.zero_grad()
    loss.backward()
    norm = torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm)
    optimizer.step()
    return norm.item()
```

# Lỗi hay gặp

`misconceptions.py`:

```python
import torch
import torch.nn.functional as F
from torch import nn

print("1. no zero_grad")
w = torch.tensor(1.0, requires_grad=True)
for step in range(1, 4):
    (w * 3).backward()
    print(f"  after backward {step}: grad = {w.grad.item():.0f}")

print("2. softmax before cross_entropy")
logits, target = torch.tensor([[20.0, 0.0, 0.0]]), torch.tensor([0])
print(f"  correct call: {F.cross_entropy(logits, target).item():.3f}")
print(f"  softmax twice: {F.cross_entropy(logits.softmax(dim=-1), target).item():.3f}")

print("3. evaluating in train mode")
torch.manual_seed(0)
layer = nn.Dropout(p=0.5)
x = torch.ones(8)
print("  train():", layer.train()(x).tolist())
print("  eval() :", layer.eval()(x).tolist())

print("4. adding up loss tensors")
w = torch.tensor(2.0, requires_grad=True)
total = 0.0
for _ in range(3):
    total = total + w * w
print("  total still tracks gradients:", total.requires_grad)
print("  with .item():", sum((w * w).item() for _ in range(3)))
```

```
1. no zero_grad
  after backward 1: grad = 3
  after backward 2: grad = 6
  after backward 3: grad = 9
2. softmax before cross_entropy
  correct call: 0.000
  softmax twice: 0.551
3. evaluating in train mode
  train(): [0.0, 0.0, 2.0, 0.0, 0.0, 0.0, 2.0, 2.0]
  eval() : [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
4. adding up loss tensors
  total still tracks gradients: True
  with .item(): 12.0
```

1. **Quên `zero_grad`.** `backward` **cộng** vào gradient cũ: 3, 6, 9. Mỗi bước đi theo tổng của mọi bước trước.
2. **`softmax` trước `cross_entropy`.** Mô hình đoán gần như chắc chắn đúng mà loss vẫn là 0.551, vì `softmax` bị áp hai lần. Đưa thẳng logit.
3. **Đánh giá ở chế độ `train`.** `Dropout` vẫn tắt ngẫu nhiên một số giá trị và nhân phần còn lại lên. Gọi `eval()` khi đo, rồi `train()` khi học tiếp. `no_grad` không thay cho `eval()`.
4. **Cộng dồn tensor loss.** `total` giữ cả đồ thị tính của mọi bước, bộ nhớ tăng dần. Dùng `loss.item()` để lấy số thường.

# Tóm tắt

- Loss của mô hình chưa học quanh `ln(kích thước từ vựng)`.
- Mỗi bước: `zero_grad`, forward, loss, `backward`, `step`.
- Đo trên dữ liệu không học, với `eval()` và `no_grad()`.
- Train giảm mà validation tăng là overfitting.
- Checkpoint đủ để chạy tiếp: trọng số, optimizer, trạng thái số ngẫu nhiên, số bước.

Bài tiếp theo: `046-train-small-model`, dữ liệu nhiều hơn và đọc đường loss.
