# module: a small B+tree. Rows live in leaf pages; inner pages only guide the search.
from bisect import bisect_right, insort


class Page:
    def __init__(self, keys, children=None):
        self.keys = keys
        self.children = children
        self.next_leaf = None

    @property
    def is_leaf(self):
        return self.children is None


class BTree:
    def __init__(self, capacity):
        self.capacity = capacity
        self.root = Page([])
        self.splits = 0

    def insert(self, key):
        promoted = self._insert(self.root, key)
        if promoted:
            separator, right = promoted
            self.root = Page([separator], [self.root, right])

    def _insert(self, page, key):
        if page.is_leaf:
            insort(page.keys, key)
        else:
            slot = bisect_right(page.keys, key)
            promoted = self._insert(page.children[slot], key)
            if promoted:
                separator, right = promoted
                page.keys.insert(slot, separator)
                page.children.insert(slot + 1, right)
        if len(page.keys) > self.capacity:
            return self._split(page)
        return None

    def _split(self, page):
        self.splits += 1
        middle = len(page.keys) // 2
        separator = page.keys[middle]
        if page.is_leaf:
            right = Page(page.keys[middle:])
            right.next_leaf, page.next_leaf = page.next_leaf, right
        else:
            right = Page(page.keys[middle + 1:], page.children[middle + 1:])
            page.children = page.children[:middle + 1]
        page.keys = page.keys[:middle]
        return separator, right

    def _find_leaf(self, key):
        page, pages_read = self.root, 1
        while not page.is_leaf:
            page = page.children[bisect_right(page.keys, key)]
            pages_read += 1
        return page, pages_read

    def contains(self, key):
        page, pages_read = self._find_leaf(key)
        return key in page.keys, pages_read

    def between(self, low, high):
        page, pages_read = self._find_leaf(low)
        found = []
        while True:
            found += [key for key in page.keys if low <= key <= high]
            if page.next_leaf is None or page.next_leaf.keys[0] > high:
                return found, pages_read
            page = page.next_leaf
            pages_read += 1

    def levels(self):
        level = [self.root]
        while True:
            yield [page.keys for page in level]
            if level[0].is_leaf:
                return
            level = [child for page in level for child in page.children]
