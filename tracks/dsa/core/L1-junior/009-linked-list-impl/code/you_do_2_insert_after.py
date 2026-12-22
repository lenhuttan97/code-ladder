from linked_list import LinkedList, Node


def insert_after(node, value):
    node.next = Node(value, node.next)


numbers = LinkedList()
numbers.add_last(1)
numbers.add_last(3)
insert_after(numbers.head, 2)
print(list(numbers))
