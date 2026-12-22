import random
import unittest
from itertools import combinations, product

from solutions import (
    can_complete_circuit, can_jump, check_valid_string, is_straight_hand, max_subarray, merge_triplets, min_jumps,
    partition_labels,
)


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(16)

    def array(self, low, high, max_size=7):
        return [self.rng.randint(low, high) for _ in range(self.rng.randint(1, max_size))]

    def test_max_subarray(self):
        for _ in range(300):
            nums = self.array(-5, 5)
            brute = max(sum(nums[i:j]) for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
            self.assertEqual(max_subarray(nums), brute)

    def test_jumps(self):
        for _ in range(500):
            nums = self.array(0, 3)
            steps, frontier, seen = 0, {0}, {0}
            while frontier and len(nums) - 1 not in seen:
                frontier = {i + k for i in frontier for k in range(1, nums[i] + 1) if i + k < len(nums)} - seen
                seen |= frontier
                steps += 1
            reachable = len(nums) - 1 in seen
            self.assertEqual(can_jump(nums), reachable)
            if reachable:
                self.assertEqual(min_jumps(nums), steps)

    def test_circuit(self):
        for _ in range(500):
            n = self.rng.randint(1, 6)
            gas, cost = ([self.rng.randint(0, 5) for _ in range(n)] for _ in range(2))

            def works(start):
                tank = 0
                for k in range(n):
                    tank += gas[(start + k) % n] - cost[(start + k) % n]
                    if tank < 0:
                        return False
                return True

            answer = can_complete_circuit(gas, cost)
            if answer == -1:
                self.assertFalse(any(map(works, range(n))))
            else:
                self.assertTrue(works(answer))

    def test_straight_hand(self):
        def brute(hand, size):
            if not hand:
                return True
            rest = sorted(hand)
            for needed in range(rest[0], rest[0] + size):
                if needed not in rest:
                    return False
                rest.remove(needed)
            return brute(rest, size)

        for _ in range(500):
            hand, size = self.array(1, 5, 9), self.rng.randint(1, 3)
            self.assertEqual(is_straight_hand(hand, size), brute(hand, size))

    def test_merge_triplets(self):
        for _ in range(500):
            triplets = [[self.rng.randint(1, 3) for _ in range(3)] for _ in range(self.rng.randint(1, 4))]
            target = [self.rng.randint(1, 3) for _ in range(3)]
            brute = any(
                [max(column) for column in zip(*chosen)] == target
                for size in range(1, len(triplets) + 1) for chosen in combinations(triplets, size)
            )
            self.assertEqual(merge_triplets(triplets, target), brute)

    def test_partition_labels(self):
        for _ in range(300):
            s = "".join(self.rng.choice("abcd") for _ in range(self.rng.randint(1, 8)))
            cuts = [i for i in range(1, len(s)) if not set(s[:i]) & set(s[i:])]
            brute = [b - a for a, b in zip([0, *cuts], [*cuts, len(s)])]
            self.assertEqual(partition_labels(s), brute)

    def test_valid_string(self):
        def balanced(chars):
            depth = 0
            for char in chars:
                depth += {"(": 1, ")": -1, "": 0}[char]
                if depth < 0:
                    return False
            return depth == 0

        for size in range(1, 7):
            for s in product("()*", repeat=size):
                brute = any(balanced(choice) for choice in product(*[("(", ")", "") if c == "*" else (c,) for c in s]))
                self.assertEqual(check_valid_string("".join(s)), brute)


if __name__ == "__main__":
    unittest.main()
