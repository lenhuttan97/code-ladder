import sys
from pathlib import Path

from answers import safe_path

sys.tracebacklimit = 0

safe_path(Path("."), "../../.ssh/id_rsa")
