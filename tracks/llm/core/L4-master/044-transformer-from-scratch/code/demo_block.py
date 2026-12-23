import torch

from model import Block

torch.manual_seed(0)
block = Block(d_model=32, heads=4).eval()
x = torch.randn(2, 5, 32)  # 2 sentences, 5 tokens, 32 numbers per token

with torch.no_grad():
    y = block(x)
    changed = x.clone()
    changed[:, 3] = torch.randn(32)  # replace the 4th token only
    y2 = block(changed)

print("input :", tuple(x.shape))
print("output:", tuple(y.shape))
print("parameters:", sum(p.numel() for p in block.parameters()))
for position in range(5):
    same = torch.allclose(y[:, position], y2[:, position])
    print(f"token {position + 1}: {'unchanged' if same else 'changed'}")
