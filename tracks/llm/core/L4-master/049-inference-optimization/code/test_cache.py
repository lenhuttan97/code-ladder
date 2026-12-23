import unittest

import torch

from batching import continuous_batching, static_batching
from cache import forward, generate
from model import TinyGPT
from solutions import attention_scores, cache_bytes, longest_fit


class CacheTest(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(0)
        self.model = TinyGPT(vocab_size=50, block_size=64).eval()
        self.prompt = torch.randint(50, (2, 7))

    def test_matches_the_model_without_cache(self):
        with torch.no_grad():
            expected = self.model(self.prompt)
            logits, _ = forward(self.model, self.prompt)
            torch.testing.assert_close(logits, expected)
            step, cache = forward(self.model, self.prompt[:, :3])
            for i in range(3, 7):
                step, cache = forward(self.model, self.prompt[:, i : i + 1], cache)
                torch.testing.assert_close(step[:, -1], expected[:, i])

    def test_generation_is_the_same(self):
        self.assertTrue(torch.equal(*(generate(self.model, self.prompt, 20, use_cache=c)[0] for c in (False, True))))

    def test_score_formula_matches_the_counter(self):
        for use_cache in (False, True):
            _, work = generate(self.model, self.prompt[:1], 20, use_cache)
            self.assertEqual(work.scores, attention_scores(7, 20, use_cache) * 2 * 4)  # 2 layers, 4 heads

    def test_memory(self):
        self.assertEqual(cache_bytes(32, 4096, 1), 524288)
        self.assertEqual(longest_fit(16 * 1024**3, 32, 4096, batch=8), 4096)

    def test_batching(self):
        self.assertEqual(static_batching([3, 1], 2)[0], 3)
        self.assertEqual(continuous_batching([3, 1, 2], 2)[0], 3)


if __name__ == "__main__":
    unittest.main()
