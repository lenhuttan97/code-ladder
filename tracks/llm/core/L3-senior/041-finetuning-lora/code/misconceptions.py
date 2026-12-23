import copy

import torch

from lora import LoRALinear, add_lora, adapter_state, trainable
from train import answer, fine_tune, pretrain

torch.set_num_threads(1)
base = pretrain()
ids = torch.tensor([[0, 5]])

print("1. B not initialised to zero")
model = add_lora(copy.deepcopy(base), rank=4)
with torch.no_grad():
    for layer in model.modules():
        if isinstance(layer, LoRALinear):
            torch.nn.init.normal_(layer.b)
    print("  same output as the base before training:", torch.allclose(model(ids), base(ids)))

print("2. dropping alpha / r when merging")
tuned = fine_tune(add_lora(copy.deepcopy(base), rank=4, alpha=16))
layer = tuned.head
with torch.no_grad():
    x = torch.randn(2, layer.base.in_features)
    wrong = torch.nn.functional.linear(x, layer.base.weight + layer.b @ layer.a, layer.base.bias)
    print("  merged without the scale is equal:", torch.allclose(layer(x), wrong))
    print("  merged() is equal                :", torch.allclose(layer(x), layer.merged()(x), atol=1e-4))

print("3. loading an adapter onto another base model")
adapter = {name: p.detach().clone() for name, p in adapter_state(tuned).items()}
other = add_lora(pretrain(seed=7), rank=4, alpha=16)
other.load_state_dict(adapter, strict=False)
print("  right base:", " ".join(answer(tuned, "giờ")))
print("  other base:", " ".join(answer(other, "giờ")) != " ".join(answer(tuned, "giờ")))

print("4. forgetting to freeze")
model = add_lora(copy.deepcopy(base), rank=4)
model.requires_grad_(True)
print("  trainable:", trainable(model), "instead of", trainable(add_lora(copy.deepcopy(base), rank=4)))
