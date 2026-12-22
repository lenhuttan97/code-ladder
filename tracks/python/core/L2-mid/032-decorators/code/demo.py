import functools


def logged(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(f"-> {function.__name__} {args} {kwargs}")
        result = function(*args, **kwargs)
        print(f"<- {result!r}")
        return result

    return wrapper


@logged
def add_tax(price, rate=0.1):
    """Return price including tax."""
    return round(price * (1 + rate), 2)


add_tax(100)
add_tax(100, rate=0.08)
print(add_tax.__name__, "|", add_tax.__doc__)
