import random

from happy import is_happy
from we_do_plus_one import plus_one
from you_do_1_happy_two_pointers import is_happy as is_happy_two_pointers
from you_do_2_add import add
from you_do_3_palindrome_number import is_palindrome

rng = random.Random(28)


def digits(n):
    return [int(c) for c in str(n)]


assert all(is_happy(n) == is_happy_two_pointers(n) for n in range(1, 3000))
for _ in range(3000):
    a, b = rng.randrange(10 ** rng.randint(1, 6)), rng.randrange(10 ** rng.randint(1, 6))
    assert plus_one(digits(a)) == digits(a + 1)
    assert add(digits(a), digits(b)) == digits(a + b)
    assert is_palindrome(a) == (str(a) == str(a)[::-1])
print("OK")
