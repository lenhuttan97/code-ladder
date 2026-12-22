import random
import unittest
from collections import OrderedDict

from solutions import (
    LRUCache, RandomNode, add_two_numbers, build, copy_random_list, find_duplicate, remove_nth_from_end,
    reorder_list, to_list,
)


class SolutionsTest(unittest.TestCase):
    def test_remove_nth_from_end(self):
        for size in range(1, 6):
            for n in range(1, size + 1):
                values = list(range(size))
                del values[size - n]
                self.assertEqual(to_list(remove_nth_from_end(build(range(size)), n)), values)

    def test_reorder(self):
        reorder_list(None)
        for size in range(1, 8):
            head = build(range(size))
            reorder_list(head)
            values, expected = list(range(size)), []
            while values:
                expected.append(values.pop(0))
                values.reverse()
            self.assertEqual(to_list(head), expected)

    def test_copy_random_list(self):
        a, b, c = RandomNode(1), RandomNode(2), RandomNode(3)
        a.next, b.next = b, c
        a.random, b.random = c, b
        copy = copy_random_list(a)
        nodes = [copy, copy.next, copy.next.next]
        self.assertEqual([n.val for n in nodes], [1, 2, 3])
        self.assertIs(nodes[0].random, nodes[2])
        self.assertIs(nodes[1].random, nodes[1])
        self.assertIsNone(nodes[2].random)
        self.assertFalse({a, b, c} & set(nodes))
        self.assertIsNone(copy_random_list(None))

    def test_add_two_numbers(self):
        digits = lambda n: [int(d) for d in reversed(str(n))]
        for a, b in ((0, 0), (999, 1), (5, 5), (12, 9989)):
            self.assertEqual(to_list(add_two_numbers(build(digits(a)), build(digits(b)))), digits(a + b))

    def test_find_duplicate(self):
        rng = random.Random(7)
        for _ in range(200):
            n = rng.randint(1, 8)
            extra = rng.randint(1, n)
            nums = [*range(1, n + 1), extra]
            for i in range(n + 1):
                if nums[i] != extra and rng.random() < 0.3:
                    nums[i] = extra
            rng.shuffle(nums)
            self.assertEqual(find_duplicate(nums), extra)

    def test_lru_matches_ordered_dict(self):
        rng = random.Random(8)
        cache, model = LRUCache(3), OrderedDict()
        for step in range(2000):
            key = rng.randint(0, 5)
            if rng.random() < 0.5:
                expected = model.get(key, -1)
                if key in model:
                    model.move_to_end(key)
                self.assertEqual(cache.get(key), expected)
            else:
                cache.put(key, step)
                model[key] = step
                model.move_to_end(key)
                if len(model) > 3:
                    model.popitem(last=False)


if __name__ == "__main__":
    unittest.main()
