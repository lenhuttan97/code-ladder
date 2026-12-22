import random
import re
import unittest

from solutions import Trie, WordDictionary, shortest_root


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(10)

    def word(self, letters="abc", low=1):
        return "".join(self.rng.choice(letters) for _ in range(self.rng.randint(low, 4)))

    def test_trie_matches_set(self):
        for _ in range(100):
            words, trie = {self.word() for _ in range(8)}, Trie()
            for word in words:
                trie.insert(word)
            for _ in range(20):
                query = self.word()
                matching = sorted(w for w in words if w.startswith(query))
                self.assertEqual(trie.search(query), query in words)
                self.assertEqual(trie.starts_with(query), bool(matching))
                self.assertEqual(trie.suggest(query), matching[:3])

    def test_word_dictionary_matches_regex(self):
        for _ in range(100):
            words, dictionary = {self.word() for _ in range(8)}, WordDictionary()
            for word in words:
                dictionary.add_word(word)
            for _ in range(20):
                pattern = self.word("abc..")
                self.assertEqual(dictionary.search(pattern), any(re.fullmatch(pattern, w) for w in words))

    def test_shortest_root(self):
        for _ in range(300):
            roots, word = [self.word() for _ in range(3)], self.word()
            brute = min((r for r in roots if word.startswith(r)), key=len, default=word)
            self.assertEqual(shortest_root(roots, word), brute)


if __name__ == "__main__":
    unittest.main()
