import math

import torch

from corpus import WORDS, all_sentences
from model import TinyGPT
from trainer import BLOCK

print("1. reading a loss without a reference")
print(f"  blind guessing: {math.log(len(WORDS)):.1f}, best possible: {math.log(len(all_sentences())) / 7:.1f}")

print("2. judging samples by correctness only")
repeated = [all_sentences()[0]] * 500
print(f"  one sentence 500 times: correct {sum(s in set(all_sentences()) for s in repeated) / 500:.0%}, distinct {len(set(repeated))}")

print("3. feeding more tokens than the model has positions")
torch.manual_seed(0)
model = TinyGPT(len(WORDS), BLOCK)
ids = torch.zeros(1, BLOCK + 1, dtype=torch.long)
try:
    model(ids)
except IndexError as error:
    print("  IndexError:", error)
print("  keep the last tokens:", tuple(model(ids[:, -BLOCK:]).shape))
