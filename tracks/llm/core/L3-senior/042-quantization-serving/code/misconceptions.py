import torch

from quant import pack4, quantize

print("1. casting without clamping")
print("  130 as int8:", torch.tensor(130.0).to(torch.int32).to(torch.int8).item())

print("2. int4 values kept in an int8 tensor")
integers, _ = quantize(torch.randn(100, 100), 4)
print("  int8 tensor:", integers.numel() * integers.element_size(), "bytes")
print("  packed     :", pack4(integers).numel(), "bytes")

print("3. one scale when one weight is much larger")
weights = torch.tensor([[0.05, -0.03, 0.02], [6.00, 0.01, -0.02]])
for per_row in (False, True):
    integers, _ = quantize(weights, 8, per_row)
    print(f"  per_row={per_row}: first row becomes {integers[0].tolist()}")
