"""Compare both lists with list on random operations."""
import random

from doubly_linked_list import DoublyLinkedList
from linked_list import LinkedList

rng = random.Random(9)
single, expected = LinkedList(), []
for _ in range(3000):
    value = rng.randrange(20)
    action = rng.randrange(3)
    if action == 0:
        single.add_first(value)
        expected.insert(0, value)
    elif action == 1:
        single.add_last(value)
        expected.append(value)
    else:
        assert single.remove(value) == (value in expected)
        if value in expected:
            expected.remove(value)
    assert list(single) == expected
    assert (single.tail is None) == (not expected)
    if expected:
        assert single.tail.value == expected[-1] and single.tail.next is None

double, nodes = DoublyLinkedList(), []
for step in range(3000):
    action = rng.randrange(3)
    if action == 0:
        nodes.insert(0, double.add_first(step))
    elif action == 1:
        nodes.append(double.add_last(step))
    elif nodes:
        node = nodes.pop(rng.randrange(len(nodes)))
        assert double.unlink(node) == node.value
    assert list(double) == [node.value for node in nodes]
print("OK")
