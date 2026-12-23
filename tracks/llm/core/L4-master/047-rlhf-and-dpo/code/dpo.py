# module: Direct Preference Optimization
import copy

import torch
import torch.nn.functional as F

from policy import response_log_prob
from world import encode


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
