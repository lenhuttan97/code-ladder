# module: solutions for the exercises
from collections.abc import Iterable, Mapping


def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def parse_port(text: str | None, default: int = 8000) -> int:
    if text is None or not text.isdigit():
        return default
    return int(text)


def merge(parts: Iterable[Mapping[str, int]]) -> dict[str, int]:
    result: dict[str, int] = {}
    for part in parts:
        for key, value in part.items():
            result[key] = result.get(key, 0) + value
    return result


print(count_words("một hai một"), parse_port(None), parse_port("9000"), merge([{"a": 1}, {"a": 2, "b": 3}]))
