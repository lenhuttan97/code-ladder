"""Exercise 3: remember every finished step, so that a restart continues the saga."""


class Crash(Exception):
    pass


def run_saga(steps, saved, crash_after=None):
    """steps: [(name, action)]. saved: a list that survives a crash (a table in real life)."""
    for name, action in steps:
        if name in saved:
            continue
        action()
        if name == crash_after:
            raise Crash(name)
        saved.append(name)
