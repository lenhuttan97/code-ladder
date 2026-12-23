# module: store weights in few bits and measure what it costs
import copy

import torch


def quantize(weights, bits, per_row=True):
    """Symmetric quantization: integers in [-limit, limit] and one scale per row (or one for all)."""
    limit = 2 ** (bits - 1) - 1
    biggest = weights.abs().amax(dim=1, keepdim=True) if per_row else weights.abs().max()
    scale = biggest.clamp(min=1e-8) / limit
    return (weights / scale).round().clamp(-limit, limit).to(torch.int8), scale


def dequantize(integers, scale):
    return integers * scale


def pack4(integers):
    """Two 4-bit integers in one byte."""
    flat = (integers.flatten().to(torch.int16) + 8).to(torch.uint8)
    if flat.numel() % 2:
        flat = torch.cat([flat, flat.new_tensor([8])])
    return flat[0::2] | (flat[1::2] << 4)


def unpack4(packed, shape):
    both = torch.stack([packed & 15, packed >> 4], dim=1).flatten().to(torch.int16) - 8
    return both[: shape.numel()].to(torch.int8).view(shape)


def size_in_bytes(model, bits, per_row=True):
    """Matrices are stored with `bits` per number plus 4-byte scales; vectors stay float32."""
    total = 0
    for p in model.parameters():
        if p.dim() < 2 or bits == 32:
            total += p.numel() * 4
        else:
            scales = p.size(0) if per_row else 1
            total += (p.numel() * bits + 7) // 8 + scales * 4
    return total


@torch.no_grad()
def quantized_copy(model, bits, per_row=True):
    """The model with every matrix rounded. It still computes in float32."""
    model = copy.deepcopy(model)
    for p in model.parameters():
        if p.dim() == 2:
            p.copy_(dequantize(*quantize(p, bits, per_row)))
    return model
