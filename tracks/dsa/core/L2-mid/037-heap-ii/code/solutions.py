import heapq
from collections import Counter, defaultdict
from itertools import count, islice


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    heap: list[tuple[int, int, int]] = []
    for x, y in points:
        heapq.heappush(heap, (-(x * x + y * y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]


def find_kth_largest(nums: list[int], k: int) -> int:
    heap: list[int] = []
    for value in nums:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def least_interval(tasks: list[str], cooldown: int) -> int:
    ready = [-amount for amount in Counter(tasks).values()]
    heapq.heapify(ready)
    waiting: list[tuple[int, int]] = []
    time = 0
    while ready or waiting:
        if not ready:
            time = waiting[0][0]
        while waiting and waiting[0][0] <= time:
            heapq.heappush(ready, heapq.heappop(waiting)[1])
        remaining = heapq.heappop(ready) + 1
        if remaining < 0:
            heapq.heappush(waiting, (time + cooldown + 1, remaining))
        time += 1
    return time


class Twitter:
    FEED_SIZE = 10

    def __init__(self) -> None:
        self._clock = count()
        self._tweets: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)
        self._following: defaultdict[int, set[int]] = defaultdict(set)

    def post_tweet(self, user_id: int, tweet_id: int) -> None:
        self._tweets[user_id].append((-next(self._clock), tweet_id))

    def get_news_feed(self, user_id: int) -> list[int]:
        authors = self._following[user_id] | {user_id}
        timelines = [reversed(self._tweets[author]) for author in authors if author in self._tweets]
        newest_first = heapq.merge(*timelines)
        return [tweet_id for _, tweet_id in islice(newest_first, self.FEED_SIZE)]

    def follow(self, follower_id: int, followee_id: int) -> None:
        self._following[follower_id].add(followee_id)

    def unfollow(self, follower_id: int, followee_id: int) -> None:
        self._following[follower_id].discard(followee_id)


def merge_sorted(lists: list[list[int]]) -> list[int]:
    heap = [(items[0], i, 0) for i, items in enumerate(lists) if items]
    heapq.heapify(heap)
    result = []
    while heap:
        value, i, j = heapq.heappop(heap)
        result.append(value)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return result
