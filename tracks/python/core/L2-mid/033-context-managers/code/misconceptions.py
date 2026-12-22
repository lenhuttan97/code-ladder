from contextlib import contextmanager


@contextmanager
def no_finally():
    print("setup")
    yield
    print("cleanup")


try:
    with no_finally():
        raise ValueError("boom")
except ValueError:
    print("cleanup was skipped")


class Swallow:
    def __enter__(self):
        return self

    def __exit__(self, *error_info):
        return True


with Swallow():
    int("not a number")
print("the error disappeared")


class NoSelf:
    def __enter__(self):
        print("connected")

    def __exit__(self, *error_info):
        pass


with NoSelf() as connection:
    print("connection is", connection)
