# module: the language model being tuned, and exact measurements on it
import torch
import torch.nn.functional as F

from model import TinyGPT
from world import ANSWERS, CANDIDATES, STYLES, TOPICS, WORDS, encode


def response_log_prob(model, ids):
    """log P(answer | question): the sum over the 3 answer tokens."""
    log_probs = model(ids[:, :-1]).log_softmax(dim=-1)
    picked = log_probs.gather(-1, ids[:, 1:, None]).squeeze(-1)
    return picked[:, 1:].sum(dim=-1)  # skip the position that predicts the topic


def pretrain(seed=0):
    """Stand-in for supervised fine-tuning: correct answers, in both styles equally."""
    torch.manual_seed(seed)
    model = TinyGPT(len(WORDS), block_size=5, d_model=32, heads=4, layers=1)
    ids = encode([(topic, (style, ANSWERS[topic], ".")) for topic in TOPICS for style in STYLES])
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-2)
    for _ in range(150):
        optimizer.zero_grad()
        F.cross_entropy(model(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten()).backward()
        optimizer.step()
    return model


@torch.no_grad()
def table(model, topic):
    """Probability of each of the 16 candidate answers, renormalised over the candidates."""
    return response_log_prob(model, encode([(topic, answer) for answer in CANDIDATES])).softmax(dim=0)


def measure(model, reference, topics):
    """Mean P(polite), P(correct) and KL(model || reference) over the topics."""
    polite = correct = kl = 0.0
    for topic in topics:
        p, q = table(model, topic), table(reference, topic)
        polite += sum(p[i].item() for i, a in enumerate(CANDIDATES) if a[0] == "dạ")
        correct += sum(p[i].item() for i, a in enumerate(CANDIDATES) if a[1] == ANSWERS[topic])
        kl += (p * (p / q).log()).sum().item()
    return polite / len(topics), correct / len(topics), kl / len(topics)
