import math

import torch

from dpo import dpo_loss, train_dpo
from policy import measure, pretrain
from preferences import politeness
from world import NEW_TOPICS, TRAIN_TOPICS, encode

torch.set_num_threads(1)
reference = pretrain()
data = politeness()
print("first preference:", data[0])

chosen = encode([(t, good) for t, good, _ in data])
rejected = encode([(t, bad) for t, _, bad in data])
with torch.no_grad():
    start = dpo_loss(reference, reference, chosen, rejected, beta=0.1).item()
print(f"loss before training: {start:.3f} = ln 2 = {math.log(2):.3f}")

model = train_dpo(reference, data)
with torch.no_grad():
    print("loss after training below 0.1:", dpo_loss(model, reference, chosen, rejected, beta=0.1).item() < 0.1)

for name, topics in (("seen topics", TRAIN_TOPICS), ("new topics", NEW_TOPICS)):
    for label, m in (("before", reference), ("after ", model)):
        polite, correct, _ = measure(m, reference, topics)
        print(f"{name:11} {label}: P(polite) {polite:.1f}  P(correct) {correct:.1f}")
