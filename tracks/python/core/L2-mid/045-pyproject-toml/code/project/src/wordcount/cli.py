import argparse
import sys
from pathlib import Path

from wordcount import top_words


def main() -> int:
    parser = argparse.ArgumentParser(prog="wordcount")
    parser.add_argument("file", type=Path)
    parser.add_argument("-n", "--count", type=int, default=3)
    options = parser.parse_args()
    try:
        text = options.file.read_text(encoding="utf-8")
    except OSError as error:
        print(f"wordcount: {error.strerror}: {options.file}", file=sys.stderr)
        return 1
    for word, count in top_words(text, options.count):
        print(count, word)
    return 0
