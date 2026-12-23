# module: reinforcement learning from a verifier, in the style of GRPO
import copy
import random

import torch

from policy import cut, generate, is_correct
from task import question

# shortcut: no clipping and no KL penalty; add both before using this on a model you care about


def log_prob_of(model, digits_list, answers):
    """log P of each sampled answer, summed over its tokens."""
    rows = [question(d) + answer for d, answer in zip(digits_list, answers)]
    width = max(map(len, rows))
    ids = torch.tensor([row + [0] * (width - len(row)) for row in rows])
    log_probs = model(ids[:, :-1]).log_softmax(dim=-1).gather(-1, ids[:, 1:, None]).squeeze(-1)
    start = [len(question(d)) - 1 for d in digits_list]
    return torch.stack([log_probs[i, s : s + len(a)].sum() for i, (s, a) in enumerate(zip(start, answers))])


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
