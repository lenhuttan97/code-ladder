import torch

from cache import Work, forward
from model import TinyGPT

torch.manual_seed(0)
model = TinyGPT(vocab_size=100, block_size=2048, d_model=64, heads=4, layers=2).eval()


print("context  scores for ONE new token")
for context in (100, 400, 1600):
    with torch.no_grad():
        _, cache = forward(model, torch.zeros(1, context, dtype=torch.long))
        work = Work()
        forward(model, torch.zeros(1, 1, dtype=torch.long), cache, work)
    print(f"{context:7d}  {work.scores}")

# a hypothetical model of about 7 billion parameters: 32 layers, 4096 numbers per token, 2 bytes each
print("context  KV cache of one conversation")
for tokens in (1_000, 8_000, 128_000):
    size = 32 * 2 * 4096 * 2 * tokens
    print(f"{tokens:7d}  {size / 1024**3:.2f} GiB")
