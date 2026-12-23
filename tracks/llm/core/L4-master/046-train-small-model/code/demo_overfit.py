import torch

from trainer import run, sample, score

torch.set_num_threads(1)
model, history = run(steps=600, keep=40)  # only 40 training sentences

print("step  train  validation")
for step, train_loss, val_loss in history:
    print(f"{step:4d}  {train_loss:5.1f}  {val_loss:5.1f}")
sentences = sample(model, 500)
correct, unseen = score(sentences)
print(f"correct above 90%: {correct > 0.9}")
print(f"new sentences below 5%: {unseen < 0.05}")
print(f"distinct sentences below 80: {len(set(sentences)) < 80}")
