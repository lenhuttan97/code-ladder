import torch
import torch.nn.functional as F

from cache import forward
from model import TinyGPT

torch.manual_seed(0)
model = TinyGPT(vocab_size=100, block_size=64).eval()
prompt = torch.randint(100, (1, 10))

with torch.no_grad():
    whole, _ = forward(model, prompt)
    _, cache = forward(model, prompt[:, :9])

    print("1. positions restart at 0 for the new token")
    x = model.token(prompt[:, 9:]) + model.position(torch.tensor([0]))
    right = model.token(prompt[:, 9:]) + model.position(torch.tensor([9]))
    print("  same input vector:", torch.allclose(x, right))

    print("2. is_causal=True when the query is shorter than the keys")
    q, k, v = torch.randn(1, 1, 8), torch.randn(1, 5, 8), torch.randn(1, 5, 8)
    out = F.scaled_dot_product_attention(q, k, v, is_causal=True)
    print("  new token copies the FIRST value only:", torch.allclose(out, v[:, :1]))
    print("  same result without the mask       :", torch.allclose(F.scaled_dot_product_attention(q, k, v), v[:, :1]))

    print("3. reusing the cache of another prompt")
    other = torch.randint(100, (1, 9))
    _, wrong_cache = forward(model, other)
    wrong, _ = forward(model, prompt[:, 9:], wrong_cache)
    print("  logits still correct:", torch.allclose(wrong[:, -1], whole[:, -1]))
