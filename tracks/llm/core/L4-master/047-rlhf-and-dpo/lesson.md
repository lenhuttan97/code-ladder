---
title: ""RLHF và DPO: học từ sở thích""
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L3-senior/041-finetuning-lora
  - tracks/llm/core/L4-master/046-train-small-model
status: verified
scene3d: null
sources:
  - https://arxiv.org/abs/2305.18290  # DPO: mục tiêu RLHF có ràng buộc KL, công thức loss, trọng số theo từng cặp
  - https://arxiv.org/abs/2203.02155  # InstructGPT: học có giám sát, rồi xếp hạng và RLHF (đọc tóm tắt)
  - https://rlhfbook.com/  # chỉ mở trang chủ để đối chiếu tên gọi; không diễn giải (CC BY-NC-SA)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao và bằng cách nào mô hình học từ các cặp "câu này hơn câu kia".
2. Viết loss DPO và nói từng số hạng dùng để làm gì.
3. So sánh RLHF với DPO về dữ liệu, mô hình phụ và cách huấn luyện.
4. Phát hiện hai cách hỏng: người chấm dễ dãi, và mô hình trôi xa khỏi chỗ xuất phát.

# Giải thích

Bài 046 dạy mô hình đoán token kế tiếp. Bài 041 (LoRA) chỉnh mô hình theo câu trả lời mẫu. Nhưng nhiều khi viết ra câu mẫu hoàn hảo thì khó, còn chọn câu tốt hơn trong hai câu thì dễ. Dữ liệu dạng đó gọi là **preference**: `(câu hỏi, câu được chọn, câu bị loại)`.

Bài báo InstructGPT mô tả cách làm phổ biến: trước tiên huấn luyện có giám sát trên câu trả lời mẫu, sau đó thu các bảng xếp hạng của người chấm và học tiếp từ chúng.

## 1. RLHF: hai giai đoạn

**RLHF** (reinforcement learning from human feedback):

1. Huấn luyện một **reward model** cho điểm câu trả lời, sao cho câu được chọn điểm cao hơn. Xác suất người chấm thích `a` hơn `b` được mô hình hóa là `σ(r(a) - r(b))`, với `σ` là hàm sigmoid (mô hình Bradley-Terry).
2. Cho mô hình sinh câu trả lời, chấm bằng reward model, rồi tăng xác suất của câu điểm cao bằng học tăng cường.

Đi kèm là một **khoản phạt KL**: KL đo phân phối của mô hình đã khác **mô hình gốc** (reference) bao xa. Không có nó, mô hình sẽ lao vào bất cứ câu nào làm reward model thích, kể cả câu vô nghĩa.

## 2. DPO: một giai đoạn

**DPO** (Direct Preference Optimization) giải cùng bài toán đó mà không cần reward model riêng và không cần sinh câu khi huấn luyện. Ý chính: phần thưởng có thể viết bằng chính mô hình:

```text
r(x, y) = β · [ log π(y|x) - log π_ref(y|x) ]
```

`π` là mô hình đang học, `π_ref` là bản gốc được **đóng băng**. Thay vào `σ(r(chọn) - r(loại))` ta được loss:

```text
L = -log σ( r(x, y_chọn) - r(x, y_loại) )
```

Lúc bắt đầu `π = π_ref`, mọi `r` bằng 0 và loss bằng `-log σ(0) = ln 2`. Gradient đẩy xác suất câu được chọn lên, câu bị loại xuống. Mức đẩy của mỗi cặp là `σ(r_loại - r_chọn)`: cặp đang xếp sai bị đẩy mạnh, cặp đã đúng xa thì gần như thôi.

`β` là hệ số chung của phần thưởng. Trong bài toán gốc nó điều chỉnh mức phạt khi rời xa mô hình gốc.

| | RLHF | DPO |
|---|---|---|
| Mô hình phụ | reward model | không |
| Khi huấn luyện | phải sinh câu trả lời | chỉ cần cặp có sẵn |
| Giữ gần mô hình gốc | khoản phạt KL | nằm trong công thức của `r` |
| Độ phức tạp | cao, dễ mất ổn định | một loss phân loại |

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, dưới một phút).

## Ví dụ mẫu (I Do): dạy mô hình nói lễ phép

Thế giới của bài rất nhỏ (`world.py`): 8 chủ đề, mỗi câu hỏi là `hỏi <chủ đề>`, mỗi câu trả lời là `<dạ hoặc hả> <nội dung> .`. Chỉ có 16 câu trả lời khả dĩ, nên ta tính được **chính xác** xác suất mô hình nói lễ phép, nói đúng, và KL.

Mô hình gốc (`pretrain` trong `policy.py`, dùng `TinyGPT` trong `model.py` của bài 046) trả lời đúng, nhưng `dạ` và `hả` ngang nhau. Trước hết là xác suất của cả câu trả lời:

```python
def response_log_prob(model, ids):
    """log P(answer | question): the sum over the 3 answer tokens."""
    log_probs = model(ids[:, :-1]).log_softmax(dim=-1)
    picked = log_probs.gather(-1, ids[:, 1:, None]).squeeze(-1)
    return picked[:, 1:].sum(dim=-1)  # skip the position that predicts the topic
```

`π(y|x)` là tích xác suất của từng token trong câu trả lời, nên log của nó là tổng. Token của câu hỏi không tính.

Rồi loss:

`dpo.py`:

```python
def dpo_loss(model, reference, chosen, rejected, beta):
    with torch.no_grad():
        reference_chosen = response_log_prob(reference, chosen)
        reference_rejected = response_log_prob(reference, rejected)
    reward_chosen = beta * (response_log_prob(model, chosen) - reference_chosen)
    reward_rejected = beta * (response_log_prob(model, rejected) - reference_rejected)
    return -F.logsigmoid(reward_chosen - reward_rejected).mean()


def train_dpo(reference, preferences, beta=0.1, steps=200):
    """preferences: list of (topic, chosen answer, rejected answer)."""
    model = copy.deepcopy(reference)
    chosen = encode([(topic, good) for topic, good, _ in preferences])
    rejected = encode([(topic, bad) for topic, _, bad in preferences])
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
    for _ in range(steps):
        optimizer.zero_grad()
        dpo_loss(model, reference, chosen, rejected, beta).backward()
        optimizer.step()
    return model
```

Hai chi tiết quyết định: phần của `reference` tính trong `no_grad`, và `train_dpo` học trên một **bản sao**.

Dữ liệu preference viết bằng quy tắc, thay cho người chấm: cùng nội dung, câu `dạ` thắng. Hai chủ đề cuối không bao giờ xuất hiện trong dữ liệu này.

`demo_dpo.py`:

```python
import math

import torch

from dpo import dpo_loss, train_dpo
from policy import measure, pretrain
from preferences import politeness
from world import NEW_TOPICS, TRAIN_TOPICS, encode

torch.set_num_threads(1)
reference = pretrain()
data = politeness()
print("first preference:", data[0])

chosen = encode([(t, good) for t, good, _ in data])
rejected = encode([(t, bad) for t, _, bad in data])
with torch.no_grad():
    start = dpo_loss(reference, reference, chosen, rejected, beta=0.1).item()
print(f"loss before training: {start:.3f} = ln 2 = {math.log(2):.3f}")

model = train_dpo(reference, data)
with torch.no_grad():
    print("loss after training below 0.1:", dpo_loss(model, reference, chosen, rejected, beta=0.1).item() < 0.1)

for name, topics in (("seen topics", TRAIN_TOPICS), ("new topics", NEW_TOPICS)):
    for label, m in (("before", reference), ("after ", model)):
        polite, correct, _ = measure(m, reference, topics)
        print(f"{name:11} {label}: P(polite) {polite:.1f}  P(correct) {correct:.1f}")
```

```
first preference: ('giờ', ('dạ', 'bảy', '.'), ('hả', 'bảy', '.'))
loss before training: 0.693 = ln 2 = 0.693
loss after training below 0.1: True
seen topics before: P(polite) 0.5  P(correct) 1.0
seen topics after : P(polite) 1.0  P(correct) 1.0
new topics  before: P(polite) 0.5  P(correct) 1.0
new topics  after : P(polite) 1.0  P(correct) 0.9
```

Mô hình học **kiểu**, không chỉ học sáu câu: ở hai chủ đề chưa thấy nó cũng nói `dạ`. Nhưng để ý `P(correct)` ở đó giảm xuống 0.9. Loss chỉ nói về sáu cặp; mọi thứ ngoài các cặp đó có thể xê dịch mà không ai bị phạt.

## RLHF cho cùng việc

`rlhf.py`:

```python
class RewardModel(nn.Module):
    """One learned score per word; an answer's reward is the sum over its words."""

    def __init__(self):
        super().__init__()
        self.score = nn.Embedding(len(WORDS), 1)
        nn.init.zeros_(self.score.weight)

    def forward(self, ids):
        return self.score(ids[:, 2:]).sum(dim=(1, 2))  # answer words only


def train_reward(preferences, steps=200):
    reward = RewardModel()
    chosen = encode([(topic, good) for topic, good, _ in preferences])
    rejected = encode([(topic, bad) for topic, _, bad in preferences])
    optimizer = torch.optim.AdamW(reward.parameters(), lr=0.05)
    for _ in range(steps):
        optimizer.zero_grad()
        (-F.logsigmoid(reward(chosen) - reward(rejected)).mean()).backward()  # Bradley-Terry
        optimizer.step()
    return reward


def train_policy(reference, reward, beta=0.5, steps=200, samples=32, seed=0):
    """REINFORCE: sample answers, raise those that score above average after the KL penalty."""
    model = copy.deepcopy(reference)
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
    generator = torch.Generator().manual_seed(seed)
    for step in range(steps):
        topic = TRAIN_TOPICS[step % len(TRAIN_TOPICS)]
        picks = torch.multinomial(table(model, topic), samples, replacement=True, generator=generator)
        ids = encode([(topic, CANDIDATES[i]) for i in picks])
        log_prob = response_log_prob(model, ids)
        with torch.no_grad():
            score = reward(ids) - beta * (log_prob - response_log_prob(reference, ids))
        optimizer.zero_grad()
        (-((score - score.mean()) * log_prob).mean()).backward()
        optimizer.step()
    return model
```

Reward model ở đây cực đơn giản: mỗi từ một điểm. `train_policy` là REINFORCE: bốc câu trả lời, tính `reward - β × (log π - log π_ref)`, rồi tăng xác suất câu cao hơn trung bình.

`demo_rlhf.py`:

```python
import torch

from policy import measure, pretrain
from preferences import politeness
from rlhf import train_policy, train_reward
from world import NEW_TOPICS, TO_ID, TRAIN_TOPICS

torch.set_num_threads(1)
reference = pretrain()
reward = train_reward(politeness())
scores = reward.score.weight.detach().squeeze()
print("reward of 'dạ' is higher than of 'hả':", bool(scores[TO_ID["dạ"]] > scores[TO_ID["hả"]] + 2))

model = train_policy(reference, reward)
for name, topics in (("seen topics", TRAIN_TOPICS), ("new topics", NEW_TOPICS)):
    polite, correct, _ = measure(model, reference, topics)
    print(f"{name:11}: P(polite) above 0.9: {polite > 0.9}, P(correct) above 0.9: {correct > 0.9}")
```

```
reward of 'dạ' is higher than of 'hả': True
seen topics: P(polite) above 0.9: True, P(correct) above 0.9: True
new topics : P(polite) above 0.9: True, P(correct) above 0.9: True
```

Cùng đích đến, nhiều mảnh hơn: một mô hình nữa phải huấn luyện, và vòng lặp phải sinh câu.

## Người chấm dễ dãi

Giờ người chấm thích câu lễ phép kể cả khi nó **sai**:

`preferences.py`:

```python
def flattery():
    """A careless rater: a polite wrong answer beats a curt correct one."""
    wrong = {t: ANSWERS[TRAIN_TOPICS[(i + 1) % len(TRAIN_TOPICS)]] for i, t in enumerate(TRAIN_TOPICS)}
    return [(t, ("dạ", wrong[t], "."), ("hả", ANSWERS[t], ".")) for t in TRAIN_TOPICS]
```

`demo_flattery.py`:

```python
import torch

from dpo import train_dpo
from policy import measure, pretrain
from preferences import flattery
from world import TRAIN_TOPICS

torch.set_num_threads(1)
reference = pretrain()
model = train_dpo(reference, flattery())
for label, m in (("before", reference), ("after ", model)):
    polite, correct, _ = measure(m, reference, TRAIN_TOPICS)
    print(f"{label}: P(polite) {polite:.1f}  P(correct) {correct:.1f}")
```

```
before: P(polite) 0.5  P(correct) 1.0
after : P(polite) 1.0  P(correct) 0.0
```

Loss DPO không biết đúng sai. Nó tối ưu đúng cái được chọn, và mô hình từ đúng gần 100% thành sai hết trên các chủ đề đó. Mô hình thật cũng chịu rủi ro này: nếu người chấm ưa câu dài, tự tin hay nịnh, mô hình học đúng như vậy.

## Trôi xa, và cách kéo lại

```python
import torch

from dpo import train_dpo
from policy import measure, pretrain
from preferences import politeness, quality
from world import TRAIN_TOPICS

torch.set_num_threads(1)
reference = pretrain()
for name, data in (("politeness only", politeness()), ("plus quality pairs", politeness() + quality())):
    for steps in (60, 200):
        model = train_dpo(reference, data, beta=0.5, steps=steps)
        polite, correct, kl = measure(model, reference, TRAIN_TOPICS)
        print(f"{name:18} {steps:3d} steps: P(polite) {polite:.1f}  P(correct) {correct:.1f}  KL {kl:.1f}")
```

```
politeness only     60 steps: P(polite) 1.0  P(correct) 0.8  KL 1.8
politeness only    200 steps: P(polite) 1.0  P(correct) 0.5  KL 4.5
plus quality pairs  60 steps: P(polite) 1.0  P(correct) 1.0  KL 0.7
plus quality pairs 200 steps: P(polite) 1.0  P(correct) 0.9  KL 1.8
```

Huấn luyện lâu hơn thì KL tăng và câu đúng mất dần, dù `P(polite)` đã bằng 1.0 từ sớm. Thêm cặp **chất lượng** (cùng lễ phép, câu đúng thắng) giữ được nội dung. Bài học: dữ liệu preference phải nói cả về thứ bạn muốn **giữ**, và phải đo cả thứ đó sau khi huấn luyện.

## Cùng làm (We Do): tính một cặp bằng tay

Mô hình đang đặt `log π = -2.0` cho câu được chọn và `-1.0` cho câu bị loại. Mô hình gốc đặt `-1.5` cho cả hai. Với `β = 1`:

```text
r_chọn = 1 × (-2.0 - (____)) = ____
r_loại = 1 × (-1.0 - (-1.5)) = ____
loss   = -log σ(r_chọn - r_loại) = -log σ(____) ≈ 1.31
```

Gợi ý: phần thưởng luôn so với mô hình gốc, không so hai câu trực tiếp.

Đáp án: `-1.5`, `-0.5`, `0.5`, `-1`. Loss lớn hơn `ln 2 ≈ 0.69` vì cặp này đang bị xếp sai.

## Tự làm (You Do)

1. `preference_accuracy(model, reference, preferences)`: tỷ lệ cặp mà `r` của câu được chọn cao hơn.
2. `pair_weight(r_chosen, r_rejected)`: mức đẩy của một cặp. Kiểm tra bằng autograd.
3. `quality_pairs(topics, answers)`: câu đúng thắng **mọi** câu sai cùng kiểu lễ phép. Huấn luyện với nó và so với `demo_drift.py`.

Lời giải (`solutions.py`, được test trong `test_dpo.py`):

```python
# module: solutions for the exercises
import torch

from policy import response_log_prob
from world import encode


@torch.no_grad()
def preference_accuracy(model, reference, preferences):
    """Share of pairs where the implicit reward ranks the chosen answer higher."""
    reward = lambda ids: response_log_prob(model, ids) - response_log_prob(reference, ids)
    chosen = encode([(topic, good) for topic, good, _ in preferences])
    rejected = encode([(topic, bad) for topic, _, bad in preferences])
    return (reward(chosen) > reward(rejected)).float().mean().item()


def pair_weight(reward_chosen, reward_rejected):
    """How hard DPO still pushes on one pair: the size of d(loss)/d(reward_chosen)."""
    return torch.sigmoid(reward_rejected - reward_chosen)


def quality_pairs(topics, answers):
    """For each topic, the correct polite answer beats every wrong polite answer."""
    return [
        (topic, ("dạ", answers[topic], "."), ("dạ", other, "."))
        for topic in topics
        for other in answers.values()
        if other != answers[topic]
    ]
```

# Lỗi hay gặp

`misconceptions.py`:

```python
import copy

import torch

from dpo import dpo_loss, train_dpo
from policy import measure, pretrain
from preferences import politeness
from world import TRAIN_TOPICS, encode

torch.set_num_threads(1)
reference = pretrain()
data = politeness()
chosen = encode([(t, good) for t, good, _ in data])
rejected = encode([(t, bad) for t, _, bad in data])

print("1. the reference is the model being trained, not a frozen copy")
model = copy.deepcopy(reference)
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
for step in range(101):
    loss = dpo_loss(model, model, chosen, rejected, beta=0.1)
    if step % 50 == 0:
        print(f"  step {step:3d}: loss {loss.item():.3f}")
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

print("2. chosen and rejected swapped")
swapped = [(t, bad, good) for t, good, bad in data]
print(f"  P(polite) after training: {measure(train_dpo(reference, swapped), reference, TRAIN_TOPICS)[0]:.1f}")
```

```
1. the reference is the model being trained, not a frozen copy
  step   0: loss 0.693
  step  50: loss 0.693
  step 100: loss 0.693
2. chosen and rejected swapped
  P(polite) after training: 0.0
```

1. **Không đóng băng mô hình gốc.** Dùng chính mô hình làm reference thì `r` luôn bằng 0: loss nằm ở 0.693 mãi, trong khi gradient vẫn đẩy trọng số. Sao chép mô hình trước khi học.
2. **Đảo `chosen` và `rejected`.** Không lỗi, loss vẫn giảm, mô hình học đúng điều ngược lại. In vài cặp ra đọc trước khi huấn luyện.
3. **Chỉ nhìn loss.** Ở ví dụ người chấm dễ dãi, loss giảm đẹp trong khi câu trả lời sai hết. Đo trên tiêu chí bạn thật sự cần, gồm cả những thứ không nằm trong preference.
4. **Coi DPO là tự giữ mô hình gần gốc.** Công thức tính phần thưởng so với gốc, nhưng huấn luyện đủ lâu vẫn đi xa. Theo dõi KL hoặc chất lượng trên tập riêng và dừng kịp.

# Tóm tắt

- Preference data là cặp câu được chọn và bị loại.
- RLHF: reward model, rồi học tăng cường có phạt KL.
- DPO: `r = β(log π - log π_ref)` và một loss sigmoid trên từng cặp.
- Mô hình học đúng thứ người chấm thưởng, kể cả khi thứ đó sai.
- Luôn đo cả cái bạn muốn thay đổi và cái bạn muốn giữ.

Bài tiếp theo: `048-reasoning-models`, dùng học tăng cường để tạo khả năng suy luận.
