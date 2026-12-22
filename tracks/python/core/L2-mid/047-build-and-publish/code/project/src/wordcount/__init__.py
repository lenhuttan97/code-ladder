from collections import Counter


def top_words(text: str, count: int = 3) -> list[tuple[str, int]]:
    return Counter(text.lower().split()).most_common(count)
