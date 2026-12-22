"""Compare with set on random operations and check the BST rule each time."""
import random

from bst import contains, inorder, insert
from we_do_delete import delete
from you_do_2_is_bst import is_bst

rng = random.Random(15)
root, expected = None, set()
for _ in range(4000):
    value = rng.randrange(60)
    if rng.random() < 0.5:
        root = insert(root, value)
        expected.add(value)
    else:
        root = delete(root, value)
        expected.discard(value)
    assert inorder(root) == sorted(expected)
    assert is_bst(root)
    assert contains(root, value) == (value in expected)
print("OK")
