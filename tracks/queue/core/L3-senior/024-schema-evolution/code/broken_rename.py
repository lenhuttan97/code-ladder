import sys

from versions import read_v1

try:
    read_v1({"id": 3, "amount": 20})
except KeyError as error:
    print("old consumer: KeyError:", error)
    sys.exit(1)
