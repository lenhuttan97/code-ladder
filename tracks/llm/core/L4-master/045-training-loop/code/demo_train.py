import math

import torch

from data import CHARS, TEXT, splits
from trainer import evaluate, new_run, train

torch.set_num_threads(1)
train_data, val_data = splits()
model, optimizer, generator = new_run()
print(f"characters: {len(TEXT)}, vocabulary: {len(CHARS)}")
print(f"train: {len(train_data)}, validation: {len(val_data)}")

start = evaluate(model, train_data)
print(f"loss of an untrained model is near ln({len(CHARS)}) = {math.log(len(CHARS)):.2f}:", abs(start - math.log(len(CHARS))) < 0.4)

done = 0
history = []
for target in (100, 200, 400, 800):
    train(model, optimizer, generator, train_data, target - done)
    done = target
    history.append((done, evaluate(model, train_data), evaluate(model, val_data)))

for step, train_loss, val_loss in history:
    print(f"step {step:4d}: train {train_loss:.1f}  validation {val_loss:.1f}")
