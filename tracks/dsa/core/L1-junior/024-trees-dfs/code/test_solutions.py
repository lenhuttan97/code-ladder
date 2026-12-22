"""Compare with slow versions on random trees."""
import random

from depth_and_diameter import diameter, max_depth, tree
from we_do_balanced import is_balanced
from you_do_1_invert import invert
from you_do_2_same import same
from you_do_3_subtree import has_subtree

rng = random.Random(24)


def random_spec(size):
    if size == 0:
        return None
    left = rng.randrange(size)
    return (rng.randrange(3), random_spec(left), random_spec(size - 1 - left))


def nodes(node):
    return [] if node is None else [node] + nodes(node.left) + nodes(node.right)


def mirror(spec):
    return None if spec is None else (spec[0], mirror(spec[2]), mirror(spec[1]))


def to_spec(node):
    return None if node is None else (node.val, to_spec(node.left), to_spec(node.right))


for _ in range(2000):
    spec, other = random_spec(rng.randrange(9)), random_spec(rng.randrange(4))
    root = tree(spec)
    every = nodes(root)
    assert diameter(root) == max((max_depth(n.left) + max_depth(n.right) for n in every), default=0)
    assert is_balanced(root) == all(abs(max_depth(n.left) - max_depth(n.right)) <= 1 for n in every)
    assert same(root, tree(other)) == (spec == other)
    if other is not None:
        assert has_subtree(root, tree(other)) == any(to_spec(n) == other for n in every)
    assert to_spec(invert(root)) == mirror(spec)
print("OK")
