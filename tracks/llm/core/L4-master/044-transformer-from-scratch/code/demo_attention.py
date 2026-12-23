import torch

from model import attention

words = ["mèo", "đen", "ngủ"]
q = torch.tensor([[1.0, 0.0], [1.0, 1.0], [0.0, 2.0]])
k = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
v = torch.tensor([[10.0, 0.0], [0.0, 10.0], [5.0, 5.0]])

mixed, weights = attention(q, k, v)
print("scores q @ k^T:")
for word, row in zip(words, (q @ k.T).tolist()):
    print(f"  {word}: {row}")
print("weights after scaling, mask and softmax:")
for word, row in zip(words, weights.tolist()):
    print(f"  {word}:", "  ".join(f"{w:.2f}" for w in row))
print("output:")
for word, row in zip(words, mixed.tolist()):
    print(f"  {word}:", [round(x, 2) for x in row])
