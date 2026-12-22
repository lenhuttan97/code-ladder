import multiprocessing
import os

from primes import count_primes, split


def work(limits):
    return os.getpid(), count_primes(limits)


if __name__ == "__main__":
    with multiprocessing.Pool(processes=4) as pool:
        answers = pool.map(work, split(20_000, 8))
    print("primes below 20000:", sum(count for _, count in answers))
    print("work ran in the main process:", os.getpid() in {pid for pid, _ in answers})
