import time

from workloads import (call_api, call_api_async, event_loop, hash_file, one_by_one, processes,
                       score_text, threads)


def seconds(runner, work):
    start = time.perf_counter()
    runner(work)
    return time.perf_counter() - start


if __name__ == "__main__":
    for work in (score_text, hash_file, call_api):
        times = {runner.__name__: seconds(runner, work) for runner in (one_by_one, threads, processes)}
        if work is call_api:
            times["event_loop"] = seconds(event_loop, call_api_async)
        print(f"{work.__name__:<11}", ", ".join(f"{name} {value:.2f} s" for name, value in times.items()))
