import torch

from dpo import train_dpo
from policy import measure, pretrain
from preferences import politeness, quality
from world import TRAIN_TOPICS

torch.set_num_threads(1)
reference = pretrain()
for name, data in (("politeness only", politeness()), ("plus quality pairs", politeness() + quality())):
    for steps in (60, 200):
        model = train_dpo(reference, data, beta=0.5, steps=steps)
        polite, correct, kl = measure(model, reference, TRAIN_TOPICS)
        print(f"{name:18} {steps:3d} steps: P(polite) {polite:.1f}  P(correct) {correct:.1f}  KL {kl:.1f}")
