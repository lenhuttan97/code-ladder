import heapq


class ListNode:
    def __init__(self, value: int = 0, next: "ListNode | None" = None) -> None:
        self.value = value
        self.next = next


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    heap = [(node.value, index, node) for index, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, index, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.value, index, node.next))
    return dummy.next


class MedianFinder:
    def __init__(self) -> None:
        self._low: list[int] = []
        self._high: list[int] = []

    def add(self, value: int) -> None:
        heapq.heappush(self._low, -value)
        heapq.heappush(self._high, -heapq.heappop(self._low))
        if len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def median(self) -> float:
        if len(self._low) > len(self._high):
            return -self._low[0]
        return (self._high[0] - self._low[0]) / 2


def reverse_k_group(head: ListNode | None, k: int) -> ListNode | None:
    dummy = ListNode(next=head)
    before = dummy
    while True:
        last = before
        for _ in range(k):
            last = last.next
            if last is None:
                return dummy.next
        first, after = before.next, last.next
        previous, node = after, first
        while node is not after:
            node.next, previous, node = previous, node, node.next
        before.next = last
        before = first


def merge_k_by_pairs(lists: list[ListNode | None]) -> ListNode | None:
    while len(lists) > 1:
        lists = [merge_k_lists(lists[i:i + 2]) for i in range(0, len(lists), 2)]
    return lists[0] if lists else None


def smallest_range(lists: list[list[int]]) -> list[int]:
    heap = [(values[0], index, 0) for index, values in enumerate(lists)]
    heapq.heapify(heap)
    largest = max(values[0] for values in lists)
    best = [heap[0][0], largest]
    while True:
        smallest, index, position = heap[0]
        if largest - smallest < best[1] - best[0]:
            best = [smallest, largest]
        if position + 1 == len(lists[index]):
            return best
        following = lists[index][position + 1]
        largest = max(largest, following)
        heapq.heapreplace(heap, (following, index, position + 1))


def from_values(values: list[int]) -> ListNode | None:
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_values(head: ListNode | None) -> list[int]:
    values = []
    while head:
        values.append(head.value)
        head = head.next
    return values
