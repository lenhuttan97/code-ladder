import random

from reverse_list import from_list, reverse, to_list
from we_do_merge import merge
from you_do_1_cycle import has_cycle
from you_do_2_remove import remove_value
from you_do_3_palindrome import is_palindrome

rng = random.Random(23)
for _ in range(2000):
    a = [rng.randrange(4) for _ in range(rng.randrange(7))]
    b = [rng.randrange(4) for _ in range(rng.randrange(7))]
    assert to_list(reverse(from_list(a))) == a[::-1]
    assert to_list(merge(from_list(sorted(a)), from_list(sorted(b)))) == sorted(a + b)
    assert to_list(remove_value(from_list(a), 2)) == [x for x in a if x != 2]
    assert is_palindrome(from_list(a)) == (a == a[::-1])
    head = from_list(a)
    assert not has_cycle(head)
    if a:
        nodes = [head]
        while nodes[-1].next:
            nodes.append(nodes[-1].next)
        nodes[-1].next = rng.choice(nodes)
        assert has_cycle(head)
print("OK")
