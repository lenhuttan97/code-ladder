import tracemalloc


def read_all(count):
    return sum([len(str(n)) for n in range(count)])


def read_one_by_one(count):
    return sum(len(str(n)) for n in range(count))


for function in (read_all, read_one_by_one):
    tracemalloc.start()
    result = function(200_000)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print(f"{function.__name__}: result {result}, peak {'over 1 MB' if peak > 1_000_000 else 'under 10 KB' if peak < 10_000 else peak}")

tracemalloc.start()
kept = [bytes(1000) for _ in range(2000)]
top = tracemalloc.take_snapshot().statistics("lineno")[0]
print("biggest line:", top.traceback[0].lineno, "with", top.count, "blocks")
