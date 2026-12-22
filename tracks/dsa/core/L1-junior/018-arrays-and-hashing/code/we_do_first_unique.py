from collections import Counter


def first_unique(text):
    counts = Counter(text)
    for i, letter in enumerate(text):
        if counts[letter] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert first_unique("banana") == 0
    assert first_unique("aabbc") == 4
    assert first_unique("aa") == -1
    assert first_unique("") == -1
