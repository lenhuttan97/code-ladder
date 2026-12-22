# module: solutions for the exercises
def slug(title):
    return "-".join(title.lower().split())


def longest(words):
    if not words:
        raise ValueError("no words")
    return max(words, key=len)
