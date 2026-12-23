import math

import torch
import torch.nn.functional as F

logits = torch.tensor([2.0, 1.0, 0.0])  # scores for 3 possible next tokens
target = 0

probabilities = logits.exp() / logits.exp().sum()
print("probabilities:", [round(p, 3) for p in probabilities.tolist()])
print("loss by hand :", round(-math.log(probabilities[target].item()), 4))
print("cross_entropy:", round(F.cross_entropy(logits[None], torch.tensor([target])).item(), 4))
for wrong_or_right, index in (("target has the highest score", 0), ("target has the lowest score", 2)):
    print(f"{wrong_or_right}: {F.cross_entropy(logits[None], torch.tensor([index])).item():.2f}")
