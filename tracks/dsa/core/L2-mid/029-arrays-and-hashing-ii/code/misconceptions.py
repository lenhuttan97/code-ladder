import time

from solutions import longest_consecutive

words = ["a,b", "c"]
print("join/split:", ",".join(words).split(","))


def slow_longest(nums):
    values, best = set(nums), 0
    for value in values:
        end = value
        while end + 1 in values:
            end += 1
        best = max(best, end - value + 1)
    return best


nums = list(range(3000))
start = time.perf_counter()
slow_longest(nums)
slow = time.perf_counter() - start
start = time.perf_counter()
longest_consecutive(nums)
fast = time.perf_counter() - start
print("start check is much faster:", slow > 10 * fast)

groups = {}
try:
    groups[sorted("lan")] = ["lan"]
except TypeError as error:
    print("TypeError:", error)
