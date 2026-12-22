class MinHeap:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def push(self, value):
        self.items.append(value)
        self._sift_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            raise IndexError("heap trống")
        smallest = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self._sift_down(0)
        return smallest

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.items[parent] <= self.items[i]:
                return
            self._swap(i, parent)
            i = parent

    def _sift_down(self, i):
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < len(self.items) and self.items[child] < self.items[smallest]:
                    smallest = child
            if smallest == i:
                return
            self._swap(i, smallest)
            i = smallest

    def _swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]


if __name__ == "__main__":
    heap = MinHeap()
    for value in [9, 5, 3, 6, 2]:
        heap.push(value)
        print("thêm", value, heap.items)
    print("lấy", heap.pop(), heap.items)
    print("lấy hết:", [heap.pop() for _ in range(len(heap))])
