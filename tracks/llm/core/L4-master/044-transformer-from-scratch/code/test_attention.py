import unittest

import torch
import torch.nn.functional as F

from model import Block, attention
from solutions import block_parameters, head_weights, window_attention


class AttentionTest(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(0)
        self.q, self.k, self.v = (torch.randn(2, 4, 6, 8) for _ in range(3))

    def test_matches_pytorch(self):
        ours, _ = attention(self.q, self.k, self.v)
        theirs = F.scaled_dot_product_attention(self.q, self.k, self.v, is_causal=True)
        torch.testing.assert_close(ours, theirs)

    def test_future_tokens_get_no_weight(self):
        _, weights = attention(self.q, self.k, self.v)
        self.assertEqual(weights.triu(diagonal=1).abs().sum().item(), 0.0)
        torch.testing.assert_close(weights.sum(dim=-1), torch.ones(2, 4, 6))

    def test_block_is_causal(self):
        block, x = Block(32, 4).eval(), torch.randn(1, 6, 32)
        changed = x.clone()
        changed[:, 3] = torch.randn(32)
        same = [torch.allclose(a, b) for a, b in zip(block(x)[0], block(changed)[0])]
        self.assertEqual(same, [True, True, True, False, False, False])

    def test_window(self):
        mixed, weights = window_attention(self.q, self.k, self.v, window=2)
        self.assertEqual(int((weights[0, 0, 5] > 0).sum()), 2)
        position = torch.arange(6)
        distance = position[:, None] - position[None, :]
        mask = (distance >= 0) & (distance < 2)
        torch.testing.assert_close(mixed, F.scaled_dot_product_attention(self.q, self.k, self.v, attn_mask=mask))

    def test_block_parameters(self):
        for d_model, heads in ((32, 4), (64, 8)):
            real = sum(p.numel() for p in Block(d_model, heads).parameters())
            self.assertEqual(block_parameters(d_model), real)

    def test_head_weights(self):
        weights = head_weights(Block(32, 4), torch.randn(2, 6, 32))
        self.assertEqual(tuple(weights.shape), (2, 4, 6, 6))
        self.assertEqual(weights.triu(diagonal=1).abs().sum().item(), 0.0)


if __name__ == "__main__":
    unittest.main()
