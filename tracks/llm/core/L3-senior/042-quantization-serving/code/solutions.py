# module: solutions for the exercises
import torch


def weight_gigabytes(parameters, bits):
    return parameters * bits / 8 / 1e9


def max_conversations(gpu_gigabytes, parameters, bits, cache_gigabytes_each, reserve=0.1):
    """How many KV caches fit beside the weights, keeping a share of the memory free."""
    free = gpu_gigabytes * (1 - reserve) - weight_gigabytes(parameters, bits)
    return max(0, int(free / cache_gigabytes_each))


def quantize_asymmetric(values, bits=8):
    """Unsigned integers with a zero point, for data that is not centred on zero."""
    low, high = values.min(), values.max()
    scale = (high - low).clamp(min=1e-8) / (2**bits - 1)
    return ((values - low) / scale).round().to(torch.uint8), scale, low
