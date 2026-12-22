import time

from log_data import make_lines
from slow_log import summarize
from steps import with_one_pass, with_split, with_user_set


def best_seconds(function, lines, repeat=3):
    times = []
    for _ in range(repeat):
        start = time.perf_counter()
        function(lines)
        times.append(time.perf_counter() - start)
    return min(times)


if __name__ == "__main__":
    for count in (10_000, 20_000):
        lines = make_lines(count)
        base = best_seconds(summarize, lines)
        print(f"{count:,} lines")
        for function in (summarize, with_user_set, with_one_pass, with_split):
            seconds = best_seconds(function, lines)
            print(f"  {function.__name__:<14}{seconds * 1000:>7.0f} ms {base / seconds:>6.1f}x")
