import unittest

from costs import break_even_requests, monthly
from orders import find_code
from policy import QUESTIONS, SECTIONS
from retrieval import rank, recall_at
from solutions import cache_saving, choose, missed


class TradeoffTest(unittest.TestCase):
    def test_every_gold_section_exists(self):
        self.assertTrue(all(gold in SECTIONS for _, gold in QUESTIONS))

    def test_rank_and_recall(self):
        sections = {"a": "giao hàng hai ngày", "b": "bảo hành một năm"}
        self.assertEqual(rank("bảo hành bao lâu", sections), ["b", "a"])
        self.assertEqual(recall_at(len(SECTIONS), QUESTIONS, SECTIONS), 1.0)

    def test_costs(self):
        self.assertAlmostEqual(monthly(1_000_000, 1, 0), 0.10)
        requests = break_even_requests(200, 400, 20)
        self.assertAlmostEqual(monthly(requests, 400, 20), 200)

    def test_find_code(self):
        self.assertEqual(find_code("dh 1234"), "DH-1234")
        self.assertIsNone(find_code("DH-12345"))

    def test_solutions(self):
        self.assertEqual(len(missed(QUESTIONS, SECTIONS, 3)), round((1 - recall_at(3, QUESTIONS, SECTIONS)) * len(QUESTIONS)))
        self.assertAlmostEqual(cache_saving(1_000_000, 1000, 0, 0), 90.0)
        self.assertEqual(cache_saving(1_000_000, 511, 0, 0), 0.0)
        base = dict(code_passes=False, prompt_passes=True, needs_documents=False, needs_actions=False, steps_known=True)
        self.assertEqual(choose(**base), "prompt")
        self.assertEqual(choose(**{**base, "code_passes": True}), "code")
        self.assertEqual(choose(**{**base, "needs_actions": True, "steps_known": False}), "agent")
        self.assertEqual(choose(**{**base, "needs_documents": True}), "rag")
        self.assertEqual(choose(**{**base, "prompt_passes": False}), "fine-tune")


if __name__ == "__main__":
    unittest.main()
