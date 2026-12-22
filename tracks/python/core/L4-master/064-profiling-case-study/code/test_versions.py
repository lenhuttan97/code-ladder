import random
import unittest

from log_data import make_lines
from measure import best_seconds
from slow_log import summarize
from steps import with_one_pass, with_split, with_user_set
from you_do import common_words, common_words_slow


class VersionsTest(unittest.TestCase):
    def test_every_version_gives_the_same_answer(self):
        for seed in range(5):
            lines = make_lines(400, seed)
            for function in (with_user_set, with_one_pass, with_split):
                self.assertEqual(function(lines), summarize(lines))

    def test_the_final_version_is_much_faster(self):
        lines = make_lines(10_000)
        self.assertGreater(best_seconds(summarize, lines), 5 * best_seconds(with_split, lines))

    def test_common_words(self):
        rng = random.Random(1)
        texts = [" ".join(rng.choices(["a", "b", "C", "dd"], k=5)) for _ in range(20)]
        self.assertEqual(common_words(texts, 3), common_words_slow(texts, 3))


unittest.main()
