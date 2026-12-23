import torch

from trainer import run, sample, score

torch.set_num_threads(1)
for name, lr in (("too small", 1e-5), ("good", 3e-3), ("too large", 1.0)):
    model, history = run(steps=300, lr=lr)
    start, end = history[0][2], history[-1][2]
    correct, _ = score(sample(model, 200))
    print(f"lr {lr:<6} ({name}): loss halved: {end < start / 2}, correct sentences above 80%: {correct > 0.8}")
