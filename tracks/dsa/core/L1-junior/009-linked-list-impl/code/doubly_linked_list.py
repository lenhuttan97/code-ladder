class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.root = Node(None)
        self.root.prev = self.root
        self.root.next = self.root

    def _insert_between(self, value, before, after):
        node = Node(value)
        node.prev, node.next = before, after
        before.next = node
        after.prev = node
        return node

    def add_first(self, value):
        return self._insert_between(value, self.root, self.root.next)

    def add_last(self, value):
        return self._insert_between(value, self.root.prev, self.root)

    def unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        return node.value

    def __iter__(self):
        current = self.root.next
        while current is not self.root:
            yield current.value
            current = current.next


if __name__ == "__main__":
    tabs = DoublyLinkedList()
    tabs.add_last("email")
    news = tabs.add_last("tin tức")
    tabs.add_last("bản đồ")
    tabs.unlink(news)
    tabs.add_first("lịch")
    print(list(tabs))
