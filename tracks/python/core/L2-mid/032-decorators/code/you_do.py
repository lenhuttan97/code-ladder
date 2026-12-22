"""Solutions for the exercises."""
import functools


def count_calls(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def require_positive(function):
    @functools.wraps(function)
    def wrapper(*args):
        for value in args:
            if value <= 0:
                raise ValueError(f"{function.__name__} needs positive numbers, got {value}")
        return function(*args)

    return wrapper


def default_on_error(error_type, default):
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            try:
                return function(*args, **kwargs)
            except error_type:
                return default

        return wrapper

    return decorator


@functools.cache
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)
