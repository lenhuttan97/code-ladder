import unittest

import torch

from policy import measure, pretrain
from rl import advantages, log_prob_of
from solutions import best_strategy, majority_vote, well_formed
from task import PRACTICE, TEST, direct, stepwise


class ReasoningTest(unittest.TestCase):
    def test_test_questions_are_never_practised(self):
        self.assertFalse(set(TEST) & set(PRACTICE))

    def test_stepwise_ends_with_the_direct_answer(self):
        self.assertEqual(stepwise((3, 5, 9, 2))[-3:], direct((3, 5, 9, 2)))

    def test_advantages_have_mean_zero(self):
        out = advantages(torch.tensor([[1.0, 0.0, 1.0, 0.0]]))
        self.assertAlmostEqual(out.sum().item(), 0.0)

    def test_log_prob_ignores_padding(self):
        torch.set_num_threads(1)
        model = pretrain(steps=1)
        questions = [TEST[0], TEST[1]]
        together = log_prob_of(model, questions, [direct(TEST[0]), stepwise(TEST[1])])
        alone = log_prob_of(model, questions[:1], [direct(TEST[0])])
        torch.testing.assert_close(together[:1], alone)

    def test_vote(self):
        right, wrong = direct((1, 2)), direct((1, 3))
        self.assertEqual(majority_vote([right, wrong, right, [0]]), right[1])
        self.assertIsNone(majority_vote([[0]]))

    def test_well_formed(self):
        self.assertTrue(well_formed(stepwise((1, 2, 3, 4))))
        self.assertFalse(well_formed(direct((1, 2))[:-1]))

    def test_best_strategy_matches_the_runs(self):
        options = {"direct": (0.08, 3), "think": (1.0, 7), "nothing": (0.0, 1)}
        self.assertEqual(best_strategy(options, 0.02), "think")
        self.assertEqual(best_strategy(options, 0.2), "nothing")


if __name__ == "__main__":
    unittest.main()
