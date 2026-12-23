import torch

from rl import advantages
from task import TO_ID, direct, stepwise

print("1. a verifier that only looks for the right digit somewhere")
digits = (3, 5, 9, 2)
everything = [TO_ID[str(d)] for d in range(10)]
loose = lambda answer: direct(digits)[1] in answer
print("  '0 1 2 3 4 5 6 7 8 9' passes:", loose(everything))
print("  checking the final position:  ", everything[-3:-1] == direct(digits)[:2])

print("2. a group where every answer gets the same reward")
rewards = torch.tensor([[0.0, 0.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]])
for row in advantages(rewards).tolist():
    print("  advantages:", [round(a, 1) for a in row])

print("3. counting only the answer, not the steps")
print(f"  visible answer: {len(direct(digits))} tokens, generated: {len(stepwise(digits))} tokens")
