import sys

as_list = [n * n for n in range(1_000_000)]
as_generator = (n * n for n in range(1_000_000))

print("list is over 8 MB:", sys.getsizeof(as_list) > 8_000_000)
print("generator is under 1 KB:", sys.getsizeof(as_generator) < 1_000)
print("same sum:", sum(as_list) == sum(as_generator))
