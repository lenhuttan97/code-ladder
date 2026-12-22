from contextlib import contextmanager


@contextmanager
def override(settings, **changes):
    original = dict(settings)
    settings.update(changes)
    try:
        yield settings
    finally:
        settings.clear()
        settings.update(original)


settings = {"debug": False}
try:
    with override(settings, debug=True, level=3):
        print("inside:", settings)
        raise RuntimeError("test failed")
except RuntimeError:
    print("after: ", settings)
