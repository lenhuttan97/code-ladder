---
title: "Mô hình suy luận"
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L4-master/047-rlhf-and-dpo
status: verified
scene3d: null
sources:
  - https://arxiv.org/abs/2501.12948  # DeepSeek-R1: học tăng cường với phần thưởng theo quy tắc, GRPO, số đo AIME 2024, độ dài câu trả lời tăng dần
  - https://huggingface.co/learn/llm-course/chapter12/1  # giới thiệu Open R1, định dạng <think>
  - https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive  # adaptive thinking, effort, độ trễ và thinking_tokens (xem ngày 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/extended-thinking  # budget_tokens đã bị đánh dấu deprecated (xem ngày 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao viết ra bước trung gian giúp mô hình trả lời đúng hơn.
2. Mô tả cách học tăng cường với bộ chấm tự động làm mô hình nghĩ dài hơn.
3. Tính được khi nào phạt độ dài làm mô hình bỏ việc nghĩ, hoặc bỏ luôn việc trả lời.
4. Nói được cái giá: token, độ trễ và tiền.

# Giải thích

Bài 047 cho mô hình học từ sở thích của người chấm. Với toán hay code thì không cần người: máy kiểm được đáp án. **Mô hình suy luận** (reasoning model) được huấn luyện bằng tín hiệu đó, và thường viết một đoạn suy nghĩ dài trước khi trả lời.

## 1. Vì sao viết ra lại giúp

Mô hình sinh mỗi token bằng một lượt tính có độ dài cố định. Bài toán cần nhiều bước thì một lượt không đủ. Nếu mô hình viết bước trung gian ra, mỗi token mới lại được đọc các token trước, nên bài lớn thành chuỗi bước nhỏ.

## 2. Học tăng cường với bộ chấm

```text
1. Với mỗi câu hỏi, bốc một nhóm câu trả lời từ mô hình hiện tại.
2. Chấm từng câu: đáp án cuối đúng hay sai (và đúng định dạng không).
3. So với trung bình của nhóm: hơn thì tăng xác suất, kém thì giảm.
```

Điểm so với nhóm gọi là **advantage**: `(r - mean) / std`. Thuật toán **GRPO** trong bài báo DeepSeek-R1 dùng đúng ý này, thêm giới hạn cho mỗi bước cập nhật (clipping) và khoản phạt KL. Không ai chấm các bước suy nghĩ; chỉ đáp án cuối được chấm.

## 3. Kết quả đã công bố

Theo bài báo DeepSeek-R1, mô hình R1-Zero được huấn luyện bằng học tăng cường thẳng từ mô hình nền, không qua huấn luyện có giám sát. Trên bộ toán AIME 2024, điểm một lần thử (pass@1) tăng từ 15.6% lên 77.9% trong quá trình học, và độ dài câu trả lời tăng đều, tới hàng trăm và hàng nghìn token. Lấy đa số của nhiều lần thử đạt 86.7%. Cũng theo bài báo, R1-Zero có nhược điểm: khó đọc và hay trộn ngôn ngữ, nên bản R1 thêm các giai đoạn huấn luyện khác.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, khoảng một đến hai phút).

## Ví dụ mẫu (I Do): cộng chữ số

Bài toán: cộng các chữ số rồi lấy hàng đơn vị. Mô hình có hai cách viết: trả lời ngay (`=`), hoặc viết tổng dồn từng bước (`>`):

`demo_task.py`:

```python
from task import WORDS, direct, question, stepwise

for digits in ((3, 5), (3, 5, 9, 2)):
    for answer in (direct(digits), stepwise(digits)):
        print(" ".join(WORDS[i] for i in question(digits)), "|", " ".join(WORDS[i] for i in answer))
```

```
3 5 ? | = 8 .
3 5 ? | > 8 = 8 .
3 5 9 2 ? | = 9 .
3 5 9 2 ? | > 8 7 9 = 9 .
```

Mô hình nền (`pretrain` trong `policy.py`, là `TinyGPT` trong `model.py`) học từ dữ liệu giống văn bản thường: phần lớn ví dụ trả lời ngay, một số ít viết các bước. Với 2 chữ số chỉ có 100 câu nên nó thuộc hết. Với 4 chữ số có 10000 câu, nó không học thuộc nổi.

Phần học tăng cường:

`rl.py`:

```python
def advantages(rewards):
    """Compare each answer with the others for the same question. rewards: (questions, group)."""
    mean = rewards.mean(dim=1, keepdim=True)
    std = rewards.std(dim=1, keepdim=True)
    return (rewards - mean) / (std + 1e-6)


def reinforce(base, pools, steps=300, group=8, length_cost=0.02, seed=0):
    """Reward = 1 if the final answer is right, minus length_cost for every token written."""
    model = copy.deepcopy(base)
    chooser = random.Random(seed)
    generator = torch.Generator().manual_seed(seed)
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-4)
    for step in range(steps):
        pool = pools[step % len(pools)]  # one question length per step
        repeated = [d for d in chooser.sample(pool, 16) for _ in range(group)]
        answers = [cut(a) for a in generate(model, repeated, generator)]
        rewards = torch.tensor(
            [is_correct(d, a) - length_cost * len(a) for d, a in zip(repeated, answers)], dtype=torch.float
        )
        optimizer.zero_grad()
        loss = -(advantages(rewards.view(-1, group)).flatten() * log_prob_of(model, repeated, answers)).mean()
        loss.backward()
        optimizer.step()
    return model
```

`log_prob_of` cộng log xác suất của các token mô hình **tự viết ra**. Phần thưởng: 1 nếu đáp án cuối đúng, trừ `length_cost` cho mỗi token.

`demo_rl.py` đo mô hình trên 500 câu 4 chữ số **không bao giờ** dùng để học tăng cường:

```python
import torch

from policy import measure, pretrain
from rl import reinforce
from task import PRACTICE, SHORT, TEST

torch.set_num_threads(1)


def report(name, model):
    for label, questions in (("2 digits", SHORT), ("4 digits", TEST)):
        accuracy, thinking, length = measure(model, questions)
        print(f"  {name:14} {label}: accuracy {accuracy:.1f}  thinks {thinking:.1f}  tokens {length:.1f}")


base = pretrain()
print("base model")
report("free", base)
print(f"  forced '='     4 digits: accuracy {measure(base, TEST, '=')[0]:.1f}")
print(f"  forced '>'     4 digits: accuracy {measure(base, TEST, '>')[0]:.1f}")

for cost in (0.02, 0.2):
    print(f"after reinforcement learning, length cost {cost}")
    report("free", reinforce(base, [SHORT, PRACTICE], steps=200, length_cost=cost))
```

```
base model
  free           2 digits: accuracy 1.0  thinks 0.0  tokens 3.0
  free           4 digits: accuracy 0.1  thinks 0.0  tokens 3.0
  forced '='     4 digits: accuracy 0.1
  forced '>'     4 digits: accuracy 1.0
after reinforcement learning, length cost 0.02
  free           2 digits: accuracy 1.0  thinks 0.0  tokens 3.0
  free           4 digits: accuracy 1.0  thinks 1.0  tokens 7.0
after reinforcement learning, length cost 0.2
  free           2 digits: accuracy 1.0  thinks 0.0  tokens 3.0
  free           4 digits: accuracy 0.0  thinks 0.0  tokens 1.0
```

Đọc từng phần:

- **Mô hình nền** trả lời ngay mọi câu, và chỉ đúng 0.1 với 4 chữ số, gần như đoán mò. Nhưng ép nó viết `>` thì đúng 1.0: khả năng có sẵn mà không được dùng.
- **Phạt 0.02**: sau học tăng cường, nó viết các bước cho bài 4 chữ số và đúng 1.0, nhưng vẫn trả lời ngay cho bài 2 chữ số. Không ai bảo nó câu nào khó: phần thưởng đủ để nó học ra.
- **Phạt 0.2**: nó học cách **không viết gì**. Tính thử: viết các bước được `1 - 0.2 × 7 = -0.4`, còn viết ngay dấu `.` được `-0.2`. Mô hình làm đúng điều phần thưởng nói, không phải điều ta muốn.

Lưu ý giới hạn của ví dụ: mô hình nền đã thấy định dạng viết bước, học tăng cường chỉ đổi **lúc nào** dùng nó. Ở mô hình thật, mô hình nền cũng mang sẵn rất nhiều ví dụ lập luận, nhưng quá trình học còn đổi cả **cách** lập luận.

## Cái giá

Ở bài 4 chữ số, câu trả lời dài từ 3 thành 7 token. Mỗi token là một lượt chạy mô hình, nên thời gian và chi phí tăng theo. Với mô hình thật, khoảng chênh lớn hơn nhiều.

Trên Claude API, **adaptive thinking** để mô hình tự quyết có nghĩ hay không, và `effort` chỉnh mức độ. Tài liệu ghi trong một phép thử, câu hỏi về thủ đô tốn 0–6 token nghĩ, còn bài tính giá hai phương án tốn 90–163. Số token nghĩ nằm trong `usage.output_tokens_details.thinking_tokens`, là một phần của token đầu ra. Cách đặt ngân sách cố định `budget_tokens` đã lỗi thời và bị các mô hình mới từ chối.

Quy tắc thực tế: chỉ bật hoặc tăng suy luận cho việc nhiều bước, và đo trên bộ eval của bạn xem chất lượng tăng có đáng độ trễ không.

## Cùng làm (We Do): tính advantage

Một nhóm 4 câu trả lời có phần thưởng `[1, 1, 0, 0]`. Điền:

```text
mean = ____
std  = 0.577
advantage của câu đúng = (1 - ____) / 0.577 = ____
advantage của câu sai  = ____
```

Gợi ý: trung bình của nhóm, rồi mỗi phần thưởng trừ đi nó.

Đáp án: `0.5`, `0.5`, `0.87`, `-0.87`. Câu đúng được tăng xác suất, câu sai bị giảm, tổng bằng 0.

## Tự làm (You Do)

1. `majority_vote(answers)`: đáp án cuối phổ biến nhất trong nhiều lần bốc, bỏ qua câu không kết thúc đúng. Đây là ý "lấy đa số" ở mục 3.
2. `well_formed(answer)`: câu có kết thúc bằng `= chữ số .` không (phần thưởng định dạng).
3. `best_strategy(strategies, length_cost)`: chọn cách trả lời có phần thưởng kỳ vọng cao nhất. Tìm mức phạt làm đáp án đổi.

Lời giải (`solutions.py`, được test trong `test_reasoning.py`):

```python
# module: solutions for the exercises
from collections import Counter

from task import END, TO_ID


def majority_vote(answers):
    """The most common final answer of several samples; answers that do not end properly are ignored."""
    finals = [a[a.index(END) - 1] for a in answers if END in a and a.index(END) > 0]
    return Counter(finals).most_common(1)[0][0] if finals else None


def well_formed(answer):
    """True when the answer ends with "= digit ."."""
    digits = {TO_ID[str(d)] for d in range(10)}
    return len(answer) >= 3 and answer[-3] == TO_ID["="] and answer[-2] in digits and answer[-1] == END


def best_strategy(strategies, length_cost):
    """strategies: {name: (accuracy, tokens)}. The name with the highest expected reward."""
    return max(strategies, key=lambda name: strategies[name][0] - length_cost * strategies[name][1])
```

# Lỗi hay gặp

`misconceptions.py`:

```python
import torch

from rl import advantages
from task import TO_ID, direct, stepwise

print("1. a verifier that only looks for the right digit somewhere")
digits = (3, 5, 9, 2)
everything = [TO_ID[str(d)] for d in range(10)]
loose = lambda answer: direct(digits)[1] in answer
print("  '0 1 2 3 4 5 6 7 8 9' passes:", loose(everything))
print("  checking the final position:  ", everything[-3:-1] == direct(digits)[:2])

print("2. a group where every answer gets the same reward")
rewards = torch.tensor([[0.0, 0.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]])
for row in advantages(rewards).tolist():
    print("  advantages:", [round(a, 1) for a in row])

print("3. counting only the answer, not the steps")
print(f"  visible answer: {len(direct(digits))} tokens, generated: {len(stepwise(digits))} tokens")
```

```
1. a verifier that only looks for the right digit somewhere
  '0 1 2 3 4 5 6 7 8 9' passes: True
  checking the final position:   False
2. a group where every answer gets the same reward
  advantages: [0.0, 0.0, 0.0, 0.0]
  advantages: [1.5, -0.5, -0.5, -0.5]
3. counting only the answer, not the steps
  visible answer: 3 tokens, generated: 7 tokens
```

1. **Bộ chấm lỏng.** Chỉ tìm chữ số đúng "ở đâu đó" thì viết cả mười chữ số là qua. Học tăng cường sẽ tìm ra kẽ hở này; hãy chấm đúng vị trí đáp án cuối.
2. **Nhóm cùng điểm không dạy được gì.** Cả nhóm sai hết thì advantage bằng 0. Câu hỏi quá khó (hoặc quá dễ) với mô hình hiện tại không đóng góp cho bước đó.
3. **Chỉ đếm phần trả lời nhìn thấy.** Token nghĩ cũng được sinh ra và tính tiền. Đo tổng token đầu ra.
4. **Tin đoạn suy nghĩ là lời giải thích trung thực.** Học tăng cường ở đây chỉ chấm đáp án cuối. Không gì trong phần thưởng đòi các bước phải đúng với cách mô hình thật sự ra đáp án.

# Tóm tắt

- Viết bước trung gian biến một bài lớn thành nhiều bước nhỏ.
- Học tăng cường chấm đáp án cuối, so trong nhóm, tăng câu tốt hơn.
- Phạt độ dài quá tay làm mô hình bỏ nghĩ, thậm chí bỏ trả lời.
- Mô hình làm theo phần thưởng, nên bộ chấm phải chặt.
- Nghĩ dài tốn token và thời gian; đo trước khi bật.

Bài tiếp theo: `049-inference-optimization`, làm cho việc sinh từng token rẻ hơn.
