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
