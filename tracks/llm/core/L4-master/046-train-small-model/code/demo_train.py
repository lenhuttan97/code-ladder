import torch

from trainer import run, sample, score

torch.set_num_threads(1)
model, history = run(steps=300, every=25)

print("step  train  validation")
for step, train_loss, val_loss in history:
    print(f"{step:4d}  {train_loss:5.1f}  {val_loss:5.1f}  {'#' * round(val_loss * 10)}")

print("samples:")
for sentence in sample(model, 5, seed=1):
    print(" ", " ".join(sentence))

for temperature in (0.2, 1.0, 3.0):
    sentences = sample(model, 500, temperature)
    correct, unseen = score(sentences)
    print(
        f"temperature {temperature}: correct above 90%: {correct > 0.9}, "
        f"new sentences above 10%: {unseen > 0.1}, distinct above 300: {len(set(sentences)) > 300}"
    )
