import torch

from quant import dequantize, pack4, quantize

weights = torch.tensor([[0.50, -0.21, 0.07, -0.02], [8.00, -0.21, 0.07, -0.02]])
for bits in (8, 4):
    for per_row in (True, False):
        integers, scale = quantize(weights, bits, per_row)
        back = dequantize(integers, scale)
        print(f"int{bits}, {'one scale per row' if per_row else 'one scale for all'}")
        print("  integers :", integers[0].tolist())
        print("  restored :", [round(x, 3) for x in back[0].tolist()])
integers, _ = quantize(weights, 4)
print("8 int4 numbers take", pack4(integers).numel(), "bytes")
