import sys

from word_count.counter import count_words


def main() -> None:
    print(count_words(sys.stdin.read()))
