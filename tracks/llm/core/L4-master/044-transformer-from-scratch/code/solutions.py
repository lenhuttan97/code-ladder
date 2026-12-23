# module: solutions for the exercises
import math

import torch


def window_attention(q, k, v, window):
    """Each token sees itself and at most `window - 1` tokens before it."""
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    tokens = scores.size(-1)
    position = torch.arange(tokens)
    distance = position[:, None] - position[None, :]
    hidden = (distance < 0) | (distance >= window)
    weights = scores.masked_fill(hidden, float("-inf")).softmax(dim=-1)
    return weights @ v, weights


def block_parameters(d_model):
    """Parameter count of one Block, without building it."""
    linear = lambda n_in, n_out: n_in * n_out + n_out
    attention = linear(d_model, 3 * d_model) + linear(d_model, d_model)
    feed_forward = linear(d_model, 4 * d_model) + linear(4 * d_model, d_model)
    norms = 2 * 2 * d_model
    return attention + feed_forward + norms


def head_weights(block, x):
    """Attention weights of every head in a Block, shaped (batch, heads, tokens, tokens)."""
    from model import attention

    batch, tokens, _ = x.shape
    layer = block.attention
    q, k, v = layer.qkv(block.norm1(x)).chunk(3, dim=-1)
    q, k, v = (t.view(batch, tokens, layer.heads, -1).transpose(1, 2) for t in (q, k, v))
    return attention(q, k, v)[1]
