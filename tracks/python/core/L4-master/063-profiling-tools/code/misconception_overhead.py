import cProfile
import time


def tiny(n):
    return n + 1


def many_calls():
    for n in range(300_000):
        tiny(n)


def one_loop():
    total = 0
    for n in range(300_000):
        total += n + 1


def seconds(function):
    start = time.perf_counter()
    function()
    return time.perf_counter() - start


for function in (many_calls, one_loop):
    plain = min(seconds(function) for _ in range(3))
    with cProfile.Profile():
        profiled = seconds(function)
    print(f"{function.__name__}: {'much slower' if profiled > 2 * plain else 'about the same'} under cProfile")
