import torch

from dpo import train_dpo
from policy import measure, pretrain
from preferences import flattery
from world import TRAIN_TOPICS

torch.set_num_threads(1)
reference = pretrain()
model = train_dpo(reference, flattery())
for label, m in (("before", reference), ("after ", model)):
    polite, correct, _ = measure(m, reference, TRAIN_TOPICS)
    print(f"{label}: P(polite) {polite:.1f}  P(correct) {correct:.1f}")
