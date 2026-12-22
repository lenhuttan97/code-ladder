import functools
import time


def timed(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            wrapper.last_seconds = time.perf_counter() - start

    return wrapper


@timed
def slow_add(a, b):
    time.sleep(0.05)
    return a + b


print(slow_add(2, b=3))
print("took at least 0.05s:", slow_add.last_seconds >= 0.05)
