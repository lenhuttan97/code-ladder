"""Compare the queues with collections.deque on random operations."""
import random
from collections import deque

from array_deque import ArrayDeque
from you_do_2_two_stacks import TwoStackQueue

rng = random.Random(10)
for cls in (ArrayDeque, TwoStackQueue):
    queue, expected = cls(), deque()
    for step in range(5000):
        action = rng.randrange(4 if cls is ArrayDeque else 2)
        if action == 0:
            queue.enqueue(step)
            expected.append(step)
        elif action == 2:
            queue.push_front(step)
            expected.appendleft(step)
        elif not expected:
            try:
                queue.dequeue()
            except IndexError:
                continue
            raise AssertionError("empty dequeue must fail")
        elif action == 1:
            assert queue.dequeue() == expected.popleft()
        else:
            assert queue.pop_back() == expected.pop()
        assert len(queue) == len(expected)
print("OK")
