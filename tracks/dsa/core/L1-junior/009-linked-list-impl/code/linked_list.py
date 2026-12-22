class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_first(self, value):
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head

    def add_last(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def remove(self, value):
        previous = None
        current = self.head
        while current is not None and current.value != value:
            previous = current
            current = current.next
        if current is None:
            return False
        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next
        if current is self.tail:
            self.tail = previous
        return True

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next


if __name__ == "__main__":
    stops = LinkedList()
    stops.add_last("Vinh")
    stops.add_last("Huế")
    stops.add_first("Hà Nội")
    print(list(stops))
    print("Xóa Vinh:", stops.remove("Vinh"))
    print("Xóa Cần Thơ:", stops.remove("Cần Thơ"))
    print("Xóa Huế:", stops.remove("Huế"))
    stops.add_last("Đà Nẵng")
    print(list(stops))
