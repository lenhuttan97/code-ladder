# module: LoRA written by hand
import math

import torch
from torch import nn


class LoRALinear(nn.Module):
    """y = W x + (alpha / r) * B (A x), where W stays frozen."""

    def __init__(self, base, rank, alpha):
        super().__init__()
        self.base = base.requires_grad_(False)
        self.a = nn.Parameter(torch.empty(rank, base.in_features))
        self.b = nn.Parameter(torch.zeros(base.out_features, rank))  # zero: no change before training
        nn.init.kaiming_uniform_(self.a, a=math.sqrt(5))
        self.scale = alpha / rank

    def forward(self, x):
        return self.base(x) + self.scale * (x @ self.a.T @ self.b.T)

    def merged(self):
        """An ordinary Linear layer that computes the same thing."""
        linear = nn.Linear(self.base.in_features, self.base.out_features)
        with torch.no_grad():
            linear.weight.copy_(self.base.weight + self.scale * self.b @ self.a)
            linear.bias.copy_(self.base.bias)
        return linear


def add_lora(model, rank, alpha=None):
    """Freeze the model and wrap every Linear layer. Changes the model in place."""
    model.requires_grad_(False)
    for module in list(model.modules()):
        for name, child in list(module.named_children()):
            if isinstance(child, nn.Linear):
                setattr(module, name, LoRALinear(child, rank, alpha or rank))
    return model


def merge(model):
    for module in list(model.modules()):
        for name, child in list(module.named_children()):
            if isinstance(child, LoRALinear):
                setattr(module, name, child.merged())
    return model


def trainable(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


def adapter_state(model):
    """Only what has to be saved and shipped."""
    return {name: p for name, p in model.named_parameters() if p.requires_grad}
