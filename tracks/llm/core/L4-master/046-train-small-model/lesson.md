---
title: "Huấn luyện mô hình ngôn ngữ nhỏ và đọc đường loss"
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L4-master/045-training-loop
status: verified
scene3d: null
sources:
  - https://github.com/rasbt/LLMs-from-scratch  # kho tham khảo của roadmap, chỉ xem mục lục; code và dữ liệu của bài này viết riêng
  - https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html  # optimizer dùng trong bài
  - https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html  # đầu vào là logits
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Huấn luyện một mô hình ngôn ngữ nhỏ trên CPU và cho nó viết câu.
2. Đọc đường loss: học được, học chưa đủ, thuộc lòng, hay phân kỳ.
3. Tính mức loss thấp nhất có thể để biết khi nào nên dừng.
4. Đánh giá mô hình bằng câu nó viết ra, không chỉ bằng loss.

# Giải thích

Bài 045 có vòng lặp huấn luyện. Bài này dùng nó cho tới cùng: huấn luyện, nhìn đường loss, rồi kiểm tra mô hình viết gì.

## 1. Một ngôn ngữ đủ nhỏ để chấm được

Văn bản thật không cho biết một câu mới là "đúng" hay "sai" nếu không có người đọc. Vì vậy bài này tự đặt ra một ngôn ngữ: mọi câu có dạng *thời gian, ai, làm gì, với gì, ở đâu*, và ai chỉ làm được việc của mình (bà nấu cơm, mèo bắt chuột). Máy liệt kê được mọi câu đúng, nên chấm được từng câu mô hình viết.

Ta giữ lại 20% số câu không cho học. Nếu mô hình viết ra được những câu đó, nó đã học **quy tắc**, không chỉ chép lại.

Mỗi **từ** ở đây là một token. Mô hình thật tách từ thành mảnh nhỏ hơn (bài 002), nhưng cách huấn luyện giống nhau.

## 2. Loss có đáy

Mỗi câu đúng được chọn ngẫu nhiên đều nhau, nên ngay cả mô hình hoàn hảo cũng không biết trước câu nào sẽ tới. Đoán cả câu tốn `ln(số câu)`, chia cho 7 token thì ra loss thấp nhất cho mỗi token. Loss không về 0 được, và biết đáy giúp bạn khỏi huấn luyện vô ích.

## 3. Temperature khi viết

Mô hình viết từng token bằng vòng lặp của bài 002: lấy logit của vị trí cuối, chia cho **temperature**, `softmax`, rồi bốc một token theo xác suất. Temperature thấp làm token mạnh nhất lấn át; cao làm xác suất phẳng ra.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (PyTorch 2.16 CPU, khoảng một phút).

## Ví dụ mẫu (I Do): từ dữ liệu tới câu mới

Mô hình là `TinyGPT` của bài 045 (`model.py`). `corpus.py` định nghĩa ngôn ngữ:

```python
def all_sentences():
    """Every correct sentence: time, subject, verb, object, "ở", place, "."."""
    doers = [(who, verb, thing) for who in PEOPLE for verb, things in PEOPLE_ACTIONS.items() for thing in things]
    doers += [(who, verb, thing) for who, actions in ANIMAL_ACTIONS.items() for verb, thing in actions]
    return [(time, *doer, "ở", place, ".") for time, doer, place in itertools.product(TIMES, doers, PLACES)]


def split(seed=0):
    sentences = all_sentences()
    random.Random(seed).shuffle(sentences)
    cut = int(len(sentences) * 0.8)
    return sentences[:cut], sentences[cut:]


def stream(sentences, length, seed=0):
    """A long token stream made of randomly chosen sentences."""
    chooser = random.Random(seed)
    ids = []
    while len(ids) < length:
        ids.extend(TO_ID[word] for word in chooser.choice(sentences))
    return torch.tensor(ids)
```

`split` xáo với seed cố định rồi cắt 80/20 trên **câu**, không trên token, để không câu nào nằm ở cả hai bên.

`demo_corpus.py`:

```python
import math

from corpus import WORDS, all_sentences, split

sentences = all_sentences()
train_sentences, val_sentences = split()
print(f"sentences: {len(sentences)} (train {len(train_sentences)}, held out {len(val_sentences)})")
print(f"vocabulary: {len(WORDS)} words")
for sentence in train_sentences[:3]:
    print(" ", " ".join(sentence))
print(f"loss of guessing blindly: {math.log(len(WORDS)):.2f}")
print(f"lowest possible loss on random correct sentences: {math.log(len(sentences)) / 7:.2f}")
```

```
sentences: 1088 (train 870, held out 218)
vocabulary: 50 words
  trưa cô tưới hoa ở nhà .
  trưa bố nấu canh ở nhà .
  tối cô quét lá ở hiên .
loss of guessing blindly: 3.91
lowest possible loss on random correct sentences: 1.00
```

Hai mốc để đọc đường loss: đoán mò là 3.91, hoàn hảo là 1.00.

Vòng huấn luyện giống bài 045. Phần mới là viết câu:

`trainer.py`:

```python
@torch.no_grad()
def sample(model, count, temperature=1.0, seed=0):
    """Write `count` sentences, each starting right after a "."."""
    model.eval()
    generator = torch.Generator().manual_seed(seed)
    ids = torch.full((count, 1), TO_ID["."])
    for _ in range(7):
        logits = model(ids)[:, -1]
        next_ids = torch.multinomial((logits / temperature).softmax(dim=-1), 1, generator=generator)
        ids = torch.cat([ids, next_ids], dim=1)
    return [tuple(WORDS[i] for i in row[1:]) for row in ids.tolist()]


def score(sentences):
    """Share of sentences that are correct, and share that are correct and never seen in training."""
    correct, unseen = set(all_sentences()), set(split()[1])
    return (
        sum(s in correct for s in sentences) / len(sentences),
        sum(s in unseen for s in sentences) / len(sentences),
    )
```

Mỗi câu bắt đầu sau dấu `.`, mô hình thêm đúng 7 token. `score` trả hai tỷ lệ: câu đúng, và câu đúng **chưa từng thấy**.

`demo_train.py`:

```python
import torch

from trainer import run, sample, score

torch.set_num_threads(1)
model, history = run(steps=300, every=25)

print("step  train  validation")
for step, train_loss, val_loss in history:
    print(f"{step:4d}  {train_loss:5.1f}  {val_loss:5.1f}  {'#' * round(val_loss * 10)}")

print("samples:")
for sentence in sample(model, 5, seed=1):
    print(" ", " ".join(sentence))

for temperature in (0.2, 1.0, 3.0):
    sentences = sample(model, 500, temperature)
    correct, unseen = score(sentences)
    print(
        f"temperature {temperature}: correct above 90%: {correct > 0.9}, "
        f"new sentences above 10%: {unseen > 0.1}, distinct above 300: {len(set(sentences)) > 300}"
    )
```

```
step  train  validation
   0    4.1    4.1  #########################################
  25    1.2    1.2  ############
  50    1.0    1.1  ###########
  75    1.0    1.0  ##########
 100    1.0    1.0  ##########
 125    1.0    1.0  ##########
 150    1.0    1.0  ##########
 175    1.0    1.0  ##########
 200    1.0    1.0  ##########
 225    1.0    1.0  ##########
 250    1.0    1.0  ##########
 275    1.0    1.0  ##########
 300    1.0    1.0  ##########
samples:
  sáng chú đọc sách ở vườn .
  tối em đọc sách ở vườn .
  sáng bố tưới hoa ở nhà .
  trưa cô quét sân ở bếp .
  trưa cô quét lá ở hiên .
temperature 0.2: correct above 90%: True, new sentences above 10%: True, distinct above 300: False
temperature 1.0: correct above 90%: True, new sentences above 10%: True, distinct above 300: True
temperature 3.0: correct above 90%: False, new sentences above 10%: False, distinct above 300: True
```

Đọc đường loss:

- Bước 0 là 4.1, quanh mốc đoán mò. Nếu khác xa, hãy nghi code.
- Phần lớn việc học nằm trong vài chục bước đầu.
- Từ khoảng bước 75, loss nằm ở 1.0, đúng đáy. Huấn luyện thêm không thêm được gì.
- Train và validation đi cùng nhau: mô hình không thuộc lòng riêng tập train.

Đọc câu viết ra:

- Temperature 0.2 viết đúng nhưng lặp: dưới 300 câu khác nhau trong 500 lần.
- Temperature 1.0 đúng trên 90% và viết được câu chưa từng thấy.
- Temperature 3.0 nhiều câu khác nhau, phần lớn sai.

## Khi đường loss xấu: thuộc lòng

Cho mô hình đúng 40 câu:

`demo_overfit.py`:

```python
import torch

from trainer import run, sample, score

torch.set_num_threads(1)
model, history = run(steps=600, keep=40)  # only 40 training sentences

print("step  train  validation")
for step, train_loss, val_loss in history:
    print(f"{step:4d}  {train_loss:5.1f}  {val_loss:5.1f}")
sentences = sample(model, 500)
correct, unseen = score(sentences)
print(f"correct above 90%: {correct > 0.9}")
print(f"new sentences below 5%: {unseen < 0.05}")
print(f"distinct sentences below 80: {len(set(sentences)) < 80}")
```

```
step  train  validation
   0    4.1    4.1
 100    0.7    1.9
 200    0.6    2.3
 300    0.6    2.5
 400    0.6    2.5
 500    0.6    2.6
 600    0.6    2.6
correct above 90%: True
new sentences below 5%: True
distinct sentences below 80: True
```

Train xuống 0.6, **thấp hơn đáy** 1.00 của cả ngôn ngữ. Đó là dấu hiệu rõ: mô hình chỉ còn phải chọn giữa 40 câu (`ln(40)/7` khoảng 0.5). Validation tăng dần. Câu viết ra vẫn đúng, vì nó chép câu đã học, nhưng hầu như không có câu mới. Chỉ nhìn tỷ lệ đúng thì bạn tưởng mô hình tốt.

## Khi learning rate sai

`demo_rates.py`:

```python
import torch

from trainer import run, sample, score

torch.set_num_threads(1)
for name, lr in (("too small", 1e-5), ("good", 3e-3), ("too large", 1.0)):
    model, history = run(steps=300, lr=lr)
    start, end = history[0][2], history[-1][2]
    correct, _ = score(sample(model, 200))
    print(f"lr {lr:<6} ({name}): loss halved: {end < start / 2}, correct sentences above 80%: {correct > 0.8}")
```

```
lr 1e-05  (too small): loss halved: False, correct sentences above 80%: False
lr 0.003  (good): loss halved: True, correct sentences above 80%: True
lr 1.0    (too large): loss halved: False, correct sentences above 80%: False
```

Quá nhỏ: loss giảm nhưng chậm tới mức 300 bước chưa được một nửa. Quá lớn: mỗi bước nhảy quá đà và loss tăng vọt.

## Cùng làm (We Do): chọn token mạnh nhất

Viết kiểu **greedy**: luôn lấy token có logit cao nhất. Điền chỗ trống:

```python
ids = torch.full((1, 1), TO_ID["."])
for _ in range(7):
    logits = model(ids)[:, ____]
    next_id = logits.____(dim=-1, keepdim=True)
    ids = torch.cat([ids, next_id], dim=____)
```

Gợi ý: chỉ vị trí cuối đoán token tiếp theo, và chuỗi dài thêm theo chiều token.

Đáp án: `-1`, `argmax`, `1`. Greedy bắt đầu từ cùng một chỗ thì lần nào cũng ra cùng một câu.

## Tự làm (You Do)

1. `perplexity(loss)`: đổi loss thành "số lựa chọn ngang nhau", bằng `exp(loss)`. Loss 1.0 ứng với mấy lựa chọn?
2. `top_k(logits, k)`: giữ `k` logit cao nhất, còn lại thành `-inf`, để lấy mẫu chỉ trong số đó.
3. `diagnose(history)`: từ danh sách `(step, train, validation)` trả `"ok"`, `"underfit"`, `"overfit"` hoặc `"diverged"`.

Lời giải (`solutions.py`, được test trong `test_lm.py` trên các lần chạy thật):

```python
# module: solutions for the exercises
import math


def perplexity(loss):
    """How many equally likely choices a loss of this size corresponds to."""
    return math.exp(loss)


def top_k(logits, k):
    """Keep the k highest logits of each row, set the others to -inf."""
    smallest_kept = logits.topk(k, dim=-1).values[..., -1, None]
    return logits.masked_fill(logits < smallest_kept, float("-inf"))


def diagnose(history):
    """Name the shape of a curve given as (step, train loss, validation loss) rows."""
    (_, start, _), (_, train_loss, val_loss) = history[0], history[-1]
    if not math.isfinite(train_loss) or train_loss > start:
        return "diverged"
    if train_loss > start / 2:
        return "underfit"
    if val_loss > 1.5 * train_loss:
        return "overfit"
    return "ok"
```

Ngưỡng trong `diagnose` chỉ hợp với bài này. Với dữ liệu khác, hãy đặt lại theo mốc đoán mò và đáy của nó.

# Lỗi hay gặp

`misconceptions.py`:

```python
import math

import torch

from corpus import WORDS, all_sentences
from model import TinyGPT
from trainer import BLOCK

print("1. reading a loss without a reference")
print(f"  blind guessing: {math.log(len(WORDS)):.1f}, best possible: {math.log(len(all_sentences())) / 7:.1f}")

print("2. judging samples by correctness only")
repeated = [all_sentences()[0]] * 500
print(f"  one sentence 500 times: correct {sum(s in set(all_sentences()) for s in repeated) / 500:.0%}, distinct {len(set(repeated))}")

print("3. feeding more tokens than the model has positions")
torch.manual_seed(0)
model = TinyGPT(len(WORDS), BLOCK)
ids = torch.zeros(1, BLOCK + 1, dtype=torch.long)
try:
    model(ids)
except IndexError as error:
    print("  IndexError:", error)
print("  keep the last tokens:", tuple(model(ids[:, -BLOCK:]).shape))
```

```
1. reading a loss without a reference
  blind guessing: 3.9, best possible: 1.0
2. judging samples by correctness only
  one sentence 500 times: correct 100%, distinct 1
3. feeding more tokens than the model has positions
  IndexError: index out of range in self
  keep the last tokens: (1, 21, 50)
```

1. **Chê loss 1.0 là cao.** Con số chỉ có nghĩa khi so với mốc. Ở đây 1.0 là tốt nhất có thể.
2. **Chấm mô hình chỉ bằng tỷ lệ đúng.** In một câu 500 lần cũng đúng 100%. Đo thêm độ đa dạng và câu chưa thấy.
3. **Đưa vào nhiều token hơn `BLOCK`.** Bảng vị trí chỉ có 21 hàng nên token thứ 22 không có vector vị trí: `IndexError`. Cắt giữ các token cuối.
4. **Chia dữ liệu sau khi đã trộn thành chuỗi token.** Cùng một câu sẽ nằm ở cả train và validation, và validation không còn đo được gì. Chia theo câu (hoặc theo tài liệu) trước.

# Tóm tắt

- Tính mốc đoán mò và đáy trước khi nhìn đường loss.
- Train và validation cùng xuống rồi nằm ngang: đã học xong.
- Train xuống dưới đáy, validation lên: thuộc lòng.
- Loss không giảm: learning rate quá nhỏ; loss tăng vọt: quá lớn.
- Kiểm câu viết ra theo cả đúng, mới và đa dạng.

Bài tiếp theo: `047-rlhf-and-dpo`, chỉnh một mô hình đã học theo câu trả lời được ưa thích hơn.
