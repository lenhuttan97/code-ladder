import random

from sorts import insertion_sort, merge_sort, selection_sort


class Counted:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.comparisons += 1
        return self.value < other.value

    def __le__(self, other):
        Counted.comparisons += 1
        return self.value <= other.value


def comparisons(sort, values):
    Counted.comparisons = 0
    sort([Counted(value) for value in values])
    return Counted.comparisons


n = 1000
shuffled = random.Random(1).sample(range(n), n)
for sort in (selection_sort, insertion_sort, merge_sort):
    mixed = comparisons(sort, shuffled)
    ordered = comparisons(sort, range(n))
    print(f"{sort.__name__}: hơn 100 nghìn lần: {mixed > 100_000}, đã sắp sẵn: {ordered}")
