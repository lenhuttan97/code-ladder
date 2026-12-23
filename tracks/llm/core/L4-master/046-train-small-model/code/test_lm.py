import math
import unittest

import torch

from corpus import WORDS, all_sentences, split
from solutions import diagnose, perplexity, top_k
from trainer import run, score


class LanguageModelTest(unittest.TestCase):
    def test_split_has_no_shared_sentence(self):
        train_sentences, val_sentences = split()
        self.assertEqual(len(set(all_sentences())), len(all_sentences()))
        self.assertFalse(set(train_sentences) & set(val_sentences))

    def test_score(self):
        train_sentences, val_sentences = split()
        wrong = ("sáng",) * 7
        self.assertEqual(score([train_sentences[0], val_sentences[0], wrong, wrong]), (0.5, 0.25))

    def test_perplexity(self):
        self.assertAlmostEqual(perplexity(math.log(len(WORDS))), len(WORDS))

    def test_top_k(self):
        out = top_k(torch.tensor([[1.0, 4.0, 2.0, 3.0]]), 2)
        self.assertEqual(out.tolist(), [[-math.inf, 4.0, -math.inf, 3.0]])

    def test_diagnose_on_real_runs(self):
        torch.set_num_threads(1)
        for expected, options in (
            ("ok", {"steps": 300}),
            ("underfit", {"steps": 100, "lr": 1e-5}),
            ("diverged", {"steps": 100, "lr": 1.0}),
            ("overfit", {"steps": 600, "keep": 40}),
        ):
            self.assertEqual(diagnose(run(**options)[1]), expected)


if __name__ == "__main__":
    unittest.main()
