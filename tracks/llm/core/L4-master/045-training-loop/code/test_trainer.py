import unittest

import torch

from data import TEXT, decode, encode, get_batch, splits
from solutions import clipped_step, estimate_loss, learning_rate
from trainer import evaluate, loss_on, new_run, train


class TrainerTest(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        self.data, _ = splits()

    def test_tokenizer_round_trip(self):
        self.assertEqual(decode(encode(TEXT)), TEXT)

    def test_target_is_shifted_by_one(self):
        x, y = get_batch(self.data, 8, 4, torch.Generator().manual_seed(0))
        self.assertTrue(torch.equal(x[:, 1:], y[:, :-1]))

    def test_training_lowers_the_loss(self):
        model, optimizer, generator = new_run()
        before = evaluate(model, self.data)
        train(model, optimizer, generator, self.data, 60)
        self.assertLess(evaluate(model, self.data), before - 1.0)

    def test_estimate_loss_keeps_mode_and_weights(self):
        model, _, _ = new_run()
        weights = model.head.weight.clone()
        for mode in (True, False):
            model.train(mode)
            first = estimate_loss(model, self.data)
            self.assertEqual(first, estimate_loss(model, self.data))
            self.assertEqual(model.training, mode)
        self.assertTrue(torch.equal(weights, model.head.weight))

    def test_learning_rate(self):
        self.assertEqual([learning_rate(s, 4, 8.0) for s in (0, 1, 3, 100)], [2.0, 4.0, 8.0, 8.0])

    def test_clipped_step(self):
        model, optimizer, generator = new_run()
        x, y = get_batch(self.data, 32, 8, generator)
        before = clipped_step(model, optimizer, loss_on(model, x, y), max_norm=0.1)
        after = torch.cat([p.grad.flatten() for p in model.parameters()]).norm().item()
        self.assertGreater(before, 0.1)
        self.assertLessEqual(after, 0.1 + 1e-4)


if __name__ == "__main__":
    unittest.main()
