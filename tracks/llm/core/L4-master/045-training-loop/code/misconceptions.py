import torch
import torch.nn.functional as F
from torch import nn

print("1. no zero_grad")
w = torch.tensor(1.0, requires_grad=True)
for step in range(1, 4):
    (w * 3).backward()
    print(f"  after backward {step}: grad = {w.grad.item():.0f}")

print("2. softmax before cross_entropy")
logits, target = torch.tensor([[20.0, 0.0, 0.0]]), torch.tensor([0])
print(f"  correct call: {F.cross_entropy(logits, target).item():.3f}")
print(f"  softmax twice: {F.cross_entropy(logits.softmax(dim=-1), target).item():.3f}")

print("3. evaluating in train mode")
torch.manual_seed(0)
layer = nn.Dropout(p=0.5)
x = torch.ones(8)
print("  train():", layer.train()(x).tolist())
print("  eval() :", layer.eval()(x).tolist())

print("4. adding up loss tensors")
w = torch.tensor(2.0, requires_grad=True)
total = 0.0
for _ in range(3):
    total = total + w * w
print("  total still tracks gradients:", total.requires_grad)
print("  with .item():", sum((w * w).item() for _ in range(3)))
