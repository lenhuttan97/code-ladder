import torch
from torch import nn

torch.manual_seed(0)
scores = torch.tensor([[2.0, 1.0, 3.0], [1.0, 2.0, 1.0], [1.0, 1.0, 2.0]])
future = torch.ones(3, 3, dtype=torch.bool).triu(diagonal=1)

print("1. mask after softmax")
wrong = scores.softmax(dim=-1).masked_fill(future, 0.0)
right = scores.masked_fill(future, float("-inf")).softmax(dim=-1)
print("  wrong row sums:", [round(s, 2) for s in wrong.sum(dim=-1).tolist()])
print("  right row sums:", [round(s, 2) for s in right.sum(dim=-1).tolist()])

print("2. softmax over the wrong dimension")
wrong = scores.softmax(dim=0)
print("  row sums:", [round(s, 2) for s in wrong.sum(dim=-1).tolist()])

print("3. no division by sqrt(d_k)")
q, k = torch.randn(1000, 512), torch.randn(1000, 512)
raw = (q * k).sum(dim=-1)
print("  std of dot products:", round(raw.std().item()))
print("  std after scaling  :", round((raw / 512**0.5).std().item()))
eight = torch.randn(8) * 512**0.5
print("  largest weight, raw   :", round(eight.softmax(dim=0).max().item(), 2))
print("  largest weight, scaled:", round((eight / 512**0.5).softmax(dim=0).max().item(), 2))

print("4. view after transpose")
x = torch.zeros(1, 4, 5, 8)  # (batch, heads, tokens, d_head)
try:
    x.transpose(1, 2).view(1, 5, 32)
except RuntimeError as error:
    print("  RuntimeError:", str(error).split(" (")[0])
print("  reshape:", tuple(x.transpose(1, 2).reshape(1, 5, 32).shape))

print("5. checking causality by adding a constant")
norm = nn.LayerNorm(8)
token = torch.randn(8)
print("  LayerNorm hides the change:", torch.allclose(norm(token), norm(token + 1.0)))
