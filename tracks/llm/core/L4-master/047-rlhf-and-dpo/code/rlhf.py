# module: the two stages of RLHF: fit a reward model, then optimise the policy against it
import copy

import torch
import torch.nn.functional as F
from torch import nn

from policy import response_log_prob, table
from world import CANDIDATES, TRAIN_TOPICS, WORDS, encode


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
