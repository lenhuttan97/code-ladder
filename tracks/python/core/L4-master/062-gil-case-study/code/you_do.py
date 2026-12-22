def choose(cpu_seconds, wait_seconds, jobs, releases_gil=False):
    """Exercise 1: a first guess, to be confirmed by measuring."""
    if cpu_seconds < 0.001 and wait_seconds < 0.001:
        return "plain loop"
    if wait_seconds > 10 * cpu_seconds:
        return "async" if jobs > 100 else "threads"
    return "threads" if releases_gil else "processes"


if __name__ == "__main__":
    print("5000 slow web pages:  ", choose(0.001, 0.5, 5000))
    print("20 slow web pages:    ", choose(0.001, 0.5, 20))
    print("parse 40 log files:   ", choose(2, 0.05, 40))
    print("compress 40 files:    ", choose(2, 0.05, 40, releases_gil=True))
    print("double 5000 numbers:  ", choose(0.0000001, 0, 5000))
