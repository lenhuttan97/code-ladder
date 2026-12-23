# module: pretraining, generation and measurements
import random

import torch
import torch.nn.functional as F

from model import TinyGPT
from task import END, LONG, SHORT, TO_ID, WORDS, direct, question, stepwise, tensor

BLOCK = 12


def pretrain(seed=0, steps=2000):
    """Like ordinary text, most examples give the answer straight away; a few show the steps."""
    torch.manual_seed(seed)
    chooser = random.Random(seed)
    model = TinyGPT(len(WORDS), BLOCK, d_model=64, heads=4, layers=2)
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-3)
    for _ in range(steps):
        rows = []
        for _ in range(16):
            a, c = chooser.choice(LONG), chooser.choice(SHORT)
            rows += [question(a) + stepwise(a), question(c) + stepwise(c)] + [question(c) + direct(c)] * 4
            rows += [question(d) + direct(d) for d in chooser.choices(LONG, k=4)]
        ids = tensor(rows)
        optimizer.zero_grad()
        F.cross_entropy(model(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten()).backward()
        optimizer.step()
    return model


@torch.no_grad()
def generate(model, digits_list, generator=None, first=None):
    """Answer each question. Greedy without a generator; `first` forces the first answer token."""
    ids = torch.tensor([question(d) for d in digits_list])
    prompt = ids.size(1)
    if first:
        ids = torch.cat([ids, torch.full((len(ids), 1), TO_ID[first])], dim=1)
    done = torch.zeros(len(ids), dtype=torch.bool)
    while ids.size(1) < BLOCK and not done.all():
        probabilities = model(ids)[:, -1].softmax(dim=-1)
        if generator is None:
            next_ids = probabilities.argmax(dim=-1)
        else:
            next_ids = torch.multinomial(probabilities, 1, generator=generator).squeeze(1)
        next_ids = next_ids.masked_fill(done, END)
        done |= next_ids == END
        ids = torch.cat([ids, next_ids[:, None]], dim=1)
    return [row[prompt:] for row in ids.tolist()]


def cut(answer):
    return answer[: answer.index(END) + 1] if END in answer else answer


def is_correct(digits, answer):
    answer = cut(answer)
    return answer[-3:-1] == direct(digits)[:2]


def measure(model, digits_list, first=None):
    """(accuracy, share that think, mean answer length) with greedy decoding."""
    answers = [cut(a) for a in generate(model, digits_list, first=first)]
    accuracy = sum(is_correct(d, a) for d, a in zip(digits_list, answers)) / len(answers)
    thinking = sum(a[0] == TO_ID[">"] for a in answers) / len(answers)
    return accuracy, thinking, sum(map(len, answers)) / len(answers)
