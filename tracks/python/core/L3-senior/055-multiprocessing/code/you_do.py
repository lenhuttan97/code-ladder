"""Solutions for the exercises."""
import multiprocessing
from collections import Counter


def count_words(lines):
    return Counter(word.lower() for line in lines for word in line.split())


def word_count(lines, processes=2, chunk=1000):
    """Exercise 1: count in the workers, merge the small results in the main process."""
    chunks = [lines[i:i + chunk] for i in range(0, len(lines), chunk)]
    total = Counter()
    with multiprocessing.Pool(processes) as pool:
        for part in pool.imap_unordered(count_words, chunks):
            total += part
    return total


def _add(counter, times):
    for _ in range(times):
        with counter.get_lock():
            counter.value += 1


def shared_counter(processes=2, times=500):
    """Exercise 2: Value lives in shared memory, and still needs its lock."""
    counter = multiprocessing.Value("i", 0)
    workers = [multiprocessing.Process(target=_add, args=(counter, times)) for _ in range(processes)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    return counter.value
