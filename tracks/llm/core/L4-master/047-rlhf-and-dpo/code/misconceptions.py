import copy

import torch

from dpo import dpo_loss, train_dpo
from policy import measure, pretrain
from preferences import politeness
from world import TRAIN_TOPICS, encode

torch.set_num_threads(1)
reference = pretrain()
data = politeness()
chosen = encode([(t, good) for t, good, _ in data])
rejected = encode([(t, bad) for t, _, bad in data])

print("1. the reference is the model being trained, not a frozen copy")
model = copy.deepcopy(reference)
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
for step in range(101):
    loss = dpo_loss(model, model, chosen, rejected, beta=0.1)
    if step % 50 == 0:
        print(f"  step {step:3d}: loss {loss.item():.3f}")
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

print("2. chosen and rejected swapped")
swapped = [(t, bad, good) for t, good, bad in data]
print(f"  P(polite) after training: {measure(train_dpo(reference, swapped), reference, TRAIN_TOPICS)[0]:.1f}")
