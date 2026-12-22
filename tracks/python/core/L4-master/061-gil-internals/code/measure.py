import sys
import sysconfig
import threading
import time


def count_down(n):
    while n:
        n -= 1


def run(work, workers):
    threads = [threading.Thread(target=work) for _ in range(workers)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return time.perf_counter() - start


if __name__ == "__main__":
    build = "free-threaded" if sysconfig.get_config_var("Py_GIL_DISABLED") else "standard"
    gil = getattr(sys, "_is_gil_enabled", lambda: True)()
    print(f"Python {sys.version.split()[0]}, {build} build, GIL enabled: {gil}")
    for name, work in [("counting (CPU)", lambda: count_down(20_000_000)),
                       ("sleeping (waiting)", lambda: time.sleep(0.5))]:
        one, four = (min(run(work, workers) for _ in range(3)) for workers in (1, 4))
        print(f"{name}: 1 thread {one:.2f} s, 4 threads {four:.2f} s for 4x the work")
