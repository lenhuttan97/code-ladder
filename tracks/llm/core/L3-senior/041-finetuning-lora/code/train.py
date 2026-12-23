# module: pretraining, fine-tuning and the measurements
import torch
import torch.nn.functional as F

from model import TinyGPT
from world import ANSWERS, NEW, OLD, TO_ID, TOPICS, TUNE_TOPICS, WORDS, encode


def fit(model, ids, steps, lr):
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=lr)
    for _ in range(steps):
        optimizer.zero_grad()
        F.cross_entropy(model(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten()).backward()
        optimizer.step()
    return model


def pretrain(seed=0):
    torch.manual_seed(seed)
    model = TinyGPT(len(WORDS), block_size=5, d_model=64, heads=4, layers=2)
    return fit(model, encode(TOPICS, OLD), steps=200, lr=3e-3)


def fine_tune(model, seed=1):
    torch.manual_seed(seed)
    return fit(model, encode(TUNE_TOPICS, NEW), steps=100, lr=1e-2)


@torch.no_grad()
def answer(model, topic):
    """Greedy: the three tokens after "hỏi <topic>"."""
    ids = torch.tensor([[TO_ID["hỏi"], TO_ID[topic]]])
    for _ in range(3):
        ids = torch.cat([ids, model(ids)[:, -1].argmax(dim=-1, keepdim=True)], dim=1)
    return [WORDS[i] for i in ids[0, 2:]]


def scores(model, topics):
    """(share in the new format, share with the right content)."""
    answers = [answer(model, t) for t in topics]
    new_format = sum((a[0], a[2]) == NEW for a in answers) / len(topics)
    content = sum(a[1] == ANSWERS[t] for t, a in zip(topics, answers)) / len(topics)
    return new_format, content
