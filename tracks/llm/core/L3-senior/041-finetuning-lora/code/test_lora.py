import ast
import copy
import pathlib
import unittest

import torch

from lora import LoRALinear, add_lora, adapter_state, merge, trainable
from solutions import adapter_megabytes, lora_parameters, next_step
from train import fine_tune, pretrain, scores
from world import HELD_OUT, TUNE_TOPICS


class LoraTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.base = pretrain()

    def test_new_layer_changes_nothing(self):
        linear = torch.nn.Linear(6, 4)
        x = torch.randn(3, 6)
        torch.testing.assert_close(LoRALinear(copy.deepcopy(linear), 2, 2)(x), linear(x))

    def test_merge_keeps_the_output(self):
        model = fine_tune(add_lora(copy.deepcopy(self.base), 2, alpha=8))
        ids = torch.tensor([[0, 5, 1]])
        before = model(ids)
        torch.testing.assert_close(merge(model)(ids), before, atol=1e-4, rtol=1e-4)

    def test_parameter_count(self):
        model = add_lora(copy.deepcopy(self.base), 3)
        shapes = [m.base for m in model.modules() if isinstance(m, LoRALinear)]
        expected = sum(lora_parameters(s.in_features, s.out_features, 3) for s in shapes)
        self.assertEqual(trainable(model), expected)
        self.assertEqual(sum(p.numel() for p in adapter_state(model).values()), expected)

    def test_lora_learns_the_format(self):
        model = fine_tune(add_lora(copy.deepcopy(self.base), 1))
        self.assertEqual(scores(model, TUNE_TOPICS), (1.0, 1.0))
        self.assertEqual(scores(model, HELD_OUT)[0], 1.0)

    def test_solutions(self):
        self.assertEqual(adapter_megabytes(1, 1000, 1000, 8), 0.032)
        self.assertEqual(next_step(True, False, True), "rag")
        self.assertEqual(next_step(False, True, True), "prompt")
        self.assertEqual(next_step(False, False, True), "fine-tune")
        self.assertEqual(next_step(False, False, False), "collect examples")

    def test_peft_script_parses(self):
        ast.parse((pathlib.Path(__file__).parent / "peft_full.py").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
