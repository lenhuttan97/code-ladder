import random

from bst import height, insert


def build(values):
    root = None
    for value in values:
        root = insert(root, value)
    return root


numbers = list(range(1, 501))
print(height(build(numbers)))
random.Random(15).shuffle(numbers)
print(height(build(numbers)) < 30)
