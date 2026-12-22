import random

from single_and_count import count_ones, single_number
from we_do_count_and_missing import counting_bits, missing_number
from you_do_1_reverse_bits import reverse_bits
from you_do_2_power_of_two import is_power_of_two

rng = random.Random(27)
powers = {2**k for k in range(33)}
for _ in range(2000):
    n = rng.randrange(2**32)
    assert count_ones(n) == bin(n).count("1")
    assert reverse_bits(n) == int(f"{n:032b}"[::-1], 2)
    values = rng.sample(range(-50, 50), rng.randint(1, 8))
    numbers = values + values[1:]
    rng.shuffle(numbers)
    assert single_number(numbers) == values[0]
    size = rng.randint(1, 10)
    full = list(range(size + 1))
    lost = full.pop(rng.randrange(size + 1))
    rng.shuffle(full)
    assert missing_number(full) == lost
assert counting_bits(300) == [bin(i).count("1") for i in range(301)]
assert all(is_power_of_two(n) == (n in powers) for n in range(-5, 2000))
print("OK")
