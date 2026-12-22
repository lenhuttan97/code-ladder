# module used by handlers.py and the tests
import logging
import logging.handlers
import sys


def configure(log_file, console_level=logging.WARNING):
    """Everything goes to the file; only important records reach the console."""
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(console_level)
    console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))

    file = logging.handlers.RotatingFileHandler(log_file, maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    file.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))

    root = logging.getLogger()
    root.setLevel(logging.DEBUG)
    for handler in (console, file):
        root.addHandler(handler)
    return console, file
