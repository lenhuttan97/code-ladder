import copy

import torch

from lora import LoRALinear, add_lora, adapter_state, merge, trainable
from train import answer, fine_tune, pretrain
from world import TUNE_TOPICS

torch.set_num_threads(1)
base = pretrain()
total = sum(p.numel() for p in base.parameters())
print("base      :", " ".join(answer(base, "giờ")))

model = add_lora(copy.deepcopy(base), rank=4)
print("with LoRA, before training:", " ".join(answer(model, "giờ")))
print(f"trainable: {trainable(model)} of {total} original parameters ({trainable(model) / total:.0%})")

frozen = {n: p.clone() for n, p in model.named_parameters() if not p.requires_grad}
fine_tune(model)
print("after training:", " ".join(answer(model, "giờ")))
print("frozen weights unchanged:", all(torch.equal(frozen[n], p) for n, p in model.named_parameters() if n in frozen))
print("adapter tensors to save:", len(adapter_state(model)))

ids = torch.tensor([[0, 5, 3]])
with torch.no_grad():
    before = model(ids)
    merge(model)
    print("merged model gives the same logits:", torch.allclose(before, model(ids), atol=1e-5))
print("LoRA layers left:", sum(isinstance(m, LoRALinear) for m in model.modules()))
