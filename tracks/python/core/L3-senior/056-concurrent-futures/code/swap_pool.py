from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from fetcher import run_all


def reciprocal(n):
    return round(1 / n, 2)


if __name__ == "__main__":
    for pool_class in (ThreadPoolExecutor, ProcessPoolExecutor):
        with pool_class(max_workers=2) as pool:
            report = run_all(pool, reciprocal, [4, 0, 2])
        print(pool_class.__name__, sorted(report.results.items()), report.errors)
