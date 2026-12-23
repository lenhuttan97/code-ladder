import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from notes import Notes

sys.tracebacklimit = 0

with TemporaryDirectory() as folder:
    Notes(Path(folder)).write("../../etc/passwd", "x")
