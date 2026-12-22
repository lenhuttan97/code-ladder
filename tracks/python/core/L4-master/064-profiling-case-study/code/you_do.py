from collections import Counter


def common_words_slow(texts, limit):
    words = []
    for text in texts:
        words = words + text.lower().split()
    counts = [(words.count(word), word) for word in set(words)]
    return sorted(counts, key=lambda pair: (-pair[0], pair[1]))[:limit]


def common_words(texts, limit):
    counts = Counter(word for text in texts for word in text.lower().split())
    return sorted(((count, word) for word, count in counts.items()), key=lambda pair: (-pair[0], pair[1]))[:limit]


if __name__ == "__main__":
    texts = ["tea milk tea", "Coffee tea", "milk"]
    print(common_words(texts, 2), common_words(texts, 2) == common_words_slow(texts, 2))
