import random

from two_sum_sorted import two_sum_sorted
from we_do_palindrome import is_palindrome
from you_do_2_squares import sorted_squares
from you_do_3_dedupe import dedupe

rng = random.Random(19)
for _ in range(3000):
    numbers = sorted(rng.randrange(-9, 10) for _ in range(rng.randrange(8)))
    target = rng.randrange(-18, 19)
    pairs = [[i + 1, j + 1] for i in range(len(numbers)) for j in range(i + 1, len(numbers)) if numbers[i] + numbers[j] == target]
    found = two_sum_sorted(numbers, target)
    assert found in pairs if pairs else found == []
    assert sorted_squares(numbers) == sorted(n * n for n in numbers)
    copy = numbers[:]
    assert copy[: dedupe(copy)] == sorted(set(numbers))
    text = "".join(rng.choice("aAb1 .") for _ in range(rng.randrange(8)))
    clean = [c.lower() for c in text if c.isalnum()]
    assert is_palindrome(text) == (clean == clean[::-1])
print("OK")
