def no_return(function):
    def wrapper(*args):
        function(*args)

    return wrapper


@no_return
def add(a, b):
    return a + b


print("missing return:", add(2, 3))
print("missing wraps:", add.__name__)


def loud(function):
    print("decorating", function.__name__)
    return function


@loud
def never_called():
    pass


def retry(times):
    def decorator(function):
        def wrapper(*args):
            return function(*args)

        return wrapper

    return decorator


@retry
def fetch(url):
    return url


print("missing parentheses:", type(fetch("https://example.com")).__name__)
