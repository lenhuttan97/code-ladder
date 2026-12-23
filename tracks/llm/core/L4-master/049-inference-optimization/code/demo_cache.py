import torch

from cache import forward, generate
from model import TinyGPT

torch.manual_seed(0)
model = TinyGPT(vocab_size=100, block_size=256, d_model=64, heads=4, layers=2).eval()
prompt = torch.randint(100, (1, 20))

slow, slow_work = generate(model, prompt, 100, use_cache=False)
fast, fast_work = generate(model, prompt, 100, use_cache=True)
print("same tokens:", torch.equal(slow, fast))
print(f"without cache: {slow_work.tokens:6d} tokens processed, {slow_work.scores:9d} attention scores")
print(f"with cache   : {fast_work.tokens:6d} tokens processed, {fast_work.scores:9d} attention scores")

with torch.no_grad():
    whole, _ = forward(model, prompt)
    first, cache = forward(model, prompt[:, :12])
    rest, _ = forward(model, prompt[:, 12:], cache)
print("logits match when the prompt is split:", torch.allclose(whole, torch.cat([first, rest], dim=1), atol=1e-5))
print("cache of one block, keys:", tuple(cache[0][0].shape))
