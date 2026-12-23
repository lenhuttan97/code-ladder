import math
import unittest

import torch

from dpo import dpo_loss, train_dpo
from policy import pretrain, response_log_prob
from preferences import politeness
from solutions import pair_weight, preference_accuracy, quality_pairs
from world import ANSWERS, CANDIDATES, TOPICS, encode


class DpoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.reference = pretrain()

    def test_log_prob_is_a_sum_over_answer_tokens(self):
        ids = encode([("giờ", CANDIDATES[0])])
        step = self.reference(ids[:, :-1]).log_softmax(dim=-1)[0]
        by_hand = sum(step[i, ids[0, i + 1]] for i in (1, 2, 3))
        torch.testing.assert_close(response_log_prob(self.reference, ids)[0], by_hand)

    def test_loss_starts_at_ln_2(self):
        ids = encode([("giờ", CANDIDATES[0])]), encode([("giờ", CANDIDATES[8])])
        self.assertAlmostEqual(dpo_loss(self.reference, self.reference, *ids, beta=0.1).item(), math.log(2), places=6)

    def test_reference_is_not_changed(self):
        before = [p.clone() for p in self.reference.parameters()]
        train_dpo(self.reference, politeness(), steps=5)
        self.assertTrue(all(torch.equal(a, b) for a, b in zip(before, self.reference.parameters())))

    def test_preference_accuracy(self):
        data = politeness()
        self.assertEqual(preference_accuracy(self.reference, self.reference, data), 0.0)  # all ties
        self.assertEqual(preference_accuracy(train_dpo(self.reference, data), self.reference, data), 1.0)

    def test_pair_weight_is_the_gradient(self):
        chosen = torch.tensor(0.3, requires_grad=True)
        rejected = torch.tensor(1.1)
        (-torch.nn.functional.logsigmoid(chosen - rejected)).backward()
        torch.testing.assert_close(pair_weight(chosen.detach(), rejected), -chosen.grad)

    def test_quality_pairs(self):
        pairs = quality_pairs(TOPICS[:2], ANSWERS)
        self.assertEqual(len(pairs), 14)
        self.assertTrue(all(good[1] == ANSWERS[t] != bad[1] for t, good, bad in pairs))


if __name__ == "__main__":
    unittest.main()
