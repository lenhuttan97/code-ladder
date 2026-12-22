import heapq


class KthLargest:
    def __init__(self, k, numbers):
        self._k = k
        self._top = []
        for number in numbers:
            self.add(number)

    def add(self, number):
        heapq.heappush(self._top, number)
        if len(self._top) > self._k:
            heapq.heappop(self._top)
        return self._top[0]


if __name__ == "__main__":
    third = KthLargest(3, [4, 5, 8, 2])
    print([third.add(number) for number in [3, 5, 10, 9, 4]])
