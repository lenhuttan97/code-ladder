import copy

import torch

from lora import add_lora, trainable
from train import fine_tune, pretrain, scores
from world import HELD_OUT, TUNE_TOPICS

torch.set_num_threads(1)
methods = (("base", None), ("full fine-tune", 0), ("LoRA rank 1", 1), ("LoRA rank 4", 4))
rows = {name: [] for name, _ in methods}
weights = {}
for seed in (0, 1, 2):
    base = pretrain(seed)
    for name, rank in methods:
        model = copy.deepcopy(base)
        if rank is not None:
            fine_tune(add_lora(model, rank) if rank else model)
        weights[name] = 0 if rank is None else trainable(model)
        rows[name].append((*scores(model, TUNE_TOPICS), *scores(model, HELD_OUT)))

print("averages of 3 seeds    tuned topics      held-out topics")
print("                trained  format content    format content")
for name, values in rows.items():
    f1, c1, f2, c2 = (sum(column) / len(column) for column in zip(*values))
    print(f"{name:15} {weights[name]:7d}  {f1:6.1f} {c1:7.1f}    {f2:6.1f} {c2:7.1f}")
