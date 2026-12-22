import heapq
from collections import Counter


def top_words(words, k):
    """Most frequent first; ties in alphabetical order."""
    counts = Counter(words)
    return heapq.nsmallest(k, counts, key=lambda word: (-counts[word], word))


if __name__ == "__main__":
    print(top_words("tea coffee tea milk coffee tea".split(), 2))
