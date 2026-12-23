import torch

from corpus import split, stream
from quant import quantized_copy, size_in_bytes
from trainer import evaluate, run, sample, score

torch.set_num_threads(1)
model, _ = run(steps=300)
held_out = stream(split()[1], 4000, seed=1)
full = size_in_bytes(model, 32)

print("weights              bytes  smaller   loss  correct sentences")
for bits, per_row in ((32, True), (8, True), (4, True), (4, False), (3, True), (2, True), (2, False)):
    small = model if bits == 32 else quantized_copy(model, bits, per_row)
    size = size_in_bytes(model, bits, per_row)
    name = "float32" if bits == 32 else f"int{bits}, {'per row' if per_row else 'one scale'}"
    correct, _ = score(sample(small, 500))
    print(f"{name:17} {size:8d} {full / size:7.1f}x {evaluate(small, held_out):6.2f} {correct:8.2f}")
