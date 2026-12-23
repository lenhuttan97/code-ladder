# module: causal self-attention, multi-head attention and one transformer block
import math

import torch
from torch import nn


def attention(q, k, v):
    """Causal self-attention on tensors shaped (..., tokens, d_k)."""
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    tokens = scores.size(-1)
    future = torch.ones(tokens, tokens, dtype=torch.bool).triu(diagonal=1)
    weights = scores.masked_fill(future, float("-inf")).softmax(dim=-1)
    return weights @ v, weights


class MultiHeadAttention(nn.Module):
    def __init__(self, d_model, heads):
        super().__init__()
        assert d_model % heads == 0, "d_model must be divisible by heads"
        self.heads = heads
        self.qkv = nn.Linear(d_model, 3 * d_model)
        self.out = nn.Linear(d_model, d_model)

    def forward(self, x):
        batch, tokens, d_model = x.shape
        q, k, v = self.qkv(x).chunk(3, dim=-1)
        # (batch, tokens, d_model) -> (batch, heads, tokens, d_model / heads)
        q, k, v = (t.view(batch, tokens, self.heads, -1).transpose(1, 2) for t in (q, k, v))
        mixed, _ = attention(q, k, v)
        return self.out(mixed.transpose(1, 2).reshape(batch, tokens, d_model))


class Block(nn.Module):
    def __init__(self, d_model, heads):
        super().__init__()
        self.norm1 = nn.LayerNorm(d_model)
        self.attention = MultiHeadAttention(d_model, heads)
        self.norm2 = nn.LayerNorm(d_model)
        self.feed_forward = nn.Sequential(nn.Linear(d_model, 4 * d_model), nn.GELU(), nn.Linear(4 * d_model, d_model))

    def forward(self, x):
        x = x + self.attention(self.norm1(x))
        return x + self.feed_forward(self.norm2(x))
