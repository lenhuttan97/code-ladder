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
