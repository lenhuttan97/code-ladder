import os
import tempfile
from contextlib import contextmanager


@contextmanager
def working_directory(path):
    previous = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(previous)


home = os.getcwd()
with tempfile.TemporaryDirectory() as folder:
    with working_directory(folder):
        print("moved:", os.getcwd() != home)
    print("back:", os.getcwd() == home)
