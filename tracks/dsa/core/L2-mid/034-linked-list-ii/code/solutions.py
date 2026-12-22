from __future__ import annotations

from collections.abc import Iterable


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


class RandomNode:
    def __init__(self, val: int) -> None:
        self.val = val
        self.next: RandomNode | None = None
        self.random: RandomNode | None = None


def build(values: Iterable[int]) -> ListNode | None:
    dummy = tail = ListNode()
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    dummy = ListNode(0, head)
    lead = follow = dummy
    for _ in range(n):
        lead = lead.next
    while lead.next:
        lead = lead.next
        follow = follow.next
    follow.next = follow.next.next
    return dummy.next


def reorder_list(head: ListNode | None) -> None:
    if not head:
        return
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    second, slow.next = slow.next, None

    reversed_half = None
    while second:
        second.next, reversed_half, second = reversed_half, second, second.next

    first, second = head, reversed_half
    while second:
        first.next, first = second, first.next
        second.next, second = first, second.next


def copy_random_list(head: RandomNode | None) -> RandomNode | None:
    copies: dict[RandomNode | None, RandomNode | None] = {None: None}
    node = head
    while node:
        copies[node] = RandomNode(node.val)
        node = node.next
    node = head
    while node:
        copies[node].next = copies[node.next]
        copies[node].random = copies[node.random]
        node = node.next
    return copies[head]


def add_two_numbers(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    dummy = tail = ListNode()
    carry = 0
    while a or b or carry:
        total = (a.val if a else 0) + (b.val if b else 0) + carry
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next


def find_duplicate(nums: list[int]) -> int:
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


class _Entry:
    def __init__(self, key: int = 0, value: int = 0) -> None:
        self.key = key
        self.value = value
        self.prev: _Entry = self
        self.next: _Entry = self


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._entries: dict[int, _Entry] = {}
        self._root = _Entry()

    def get(self, key: int) -> int:
        entry = self._entries.get(key)
        if entry is None:
            return -1
        self._unlink(entry)
        self._link_newest(entry)
        return entry.value

    def put(self, key: int, value: int) -> None:
        entry = self._entries.get(key)
        if entry:
            entry.value = value
            self._unlink(entry)
        else:
            entry = self._entries[key] = _Entry(key, value)
        self._link_newest(entry)
        if len(self._entries) > self._capacity:
            oldest = self._root.next
            self._unlink(oldest)
            del self._entries[oldest.key]

    def _unlink(self, entry: _Entry) -> None:
        entry.prev.next = entry.next
        entry.next.prev = entry.prev

    def _link_newest(self, entry: _Entry) -> None:
        newest = self._root.prev
        newest.next = self._root.prev = entry
        entry.prev, entry.next = newest, self._root
