"""Solutions for the exercises."""
from itertools import islice


def evens():
    number = 0
    while True:
        yield number
        number += 2


def first(count, items):
    return list(islice(items, count))


def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


class Playlist:
    """A class that can be looped over many times."""

    def __init__(self, songs):
        self._songs = list(songs)

    def __iter__(self):
        yield from self._songs
