import torch

from policy import measure, pretrain
from rl import reinforce
from task import PRACTICE, SHORT, TEST

torch.set_num_threads(1)


def report(name, model):
    for label, questions in (("2 digits", SHORT), ("4 digits", TEST)):
        accuracy, thinking, length = measure(model, questions)
        print(f"  {name:14} {label}: accuracy {accuracy:.1f}  thinks {thinking:.1f}  tokens {length:.1f}")


base = pretrain()
print("base model")
report("free", base)
print(f"  forced '='     4 digits: accuracy {measure(base, TEST, '=')[0]:.1f}")
print(f"  forced '>'     4 digits: accuracy {measure(base, TEST, '>')[0]:.1f}")

for cost in (0.02, 0.2):
    print(f"after reinforcement learning, length cost {cost}")
    report("free", reinforce(base, [SHORT, PRACTICE], steps=200, length_cost=cost))
