# module: run a TinyGPT with a key-value cache, and count the work done
import math

import torch


class Work:
    def __init__(self):
        self.tokens = 0  # tokens pushed through the blocks
        self.scores = 0  # attention scores computed (all layers and heads)


def attend(layer, x, past, work):
    """Attention for the new tokens in x, looking back at the cached keys and values."""
    batch, new, d_model = x.shape
    q, k, v = layer.qkv(x).chunk(3, dim=-1)
    q, k, v = (t.view(batch, new, layer.heads, -1).transpose(1, 2) for t in (q, k, v))
    if past is not None:
        k = torch.cat([past[0], k], dim=2)
        v = torch.cat([past[1], v], dim=2)
    total = k.size(2)
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    work.scores += scores.numel()
    # row i is the token at position total - new + i; it may look at positions up to its own
    visible = torch.arange(total) <= torch.arange(total - new, total)[:, None]
    mixed = scores.masked_fill(~visible, float("-inf")).softmax(dim=-1) @ v
    return layer.out(mixed.transpose(1, 2).reshape(batch, new, d_model)), (k, v)


def forward(model, ids, cache=None, work=None):
    """Logits for the tokens in ids. cache holds (keys, values) of the earlier tokens, one pair per block."""
    work = work or Work()
    past_length = 0 if cache is None else cache[0][0].size(2)
    positions = torch.arange(past_length, past_length + ids.size(1))
    x = model.token(ids) + model.position(positions)
    work.tokens += ids.numel()
    new_cache = []
    for i, block in enumerate(model.blocks):
        attended, pair = attend(block.attention, block.norm1(x), None if cache is None else cache[i], work)
        x = x + attended
        x = x + block.feed_forward(block.norm2(x))
        new_cache.append(pair)
    return model.head(model.norm(x)), new_cache


@torch.no_grad()
def generate(model, prompt, new_tokens, use_cache=True):
    """Greedy generation. Returns (all ids, work done)."""
    work, cache = Work(), None
    ids, step_input = prompt, prompt
    for _ in range(new_tokens):
        logits, new_cache = forward(model, step_input, cache, work)
        next_id = logits[:, -1].argmax(dim=-1, keepdim=True)
        ids = torch.cat([ids, next_id], dim=1)
        if use_cache:
            cache, step_input = new_cache, next_id
        else:
            step_input = ids
    return ids, work
