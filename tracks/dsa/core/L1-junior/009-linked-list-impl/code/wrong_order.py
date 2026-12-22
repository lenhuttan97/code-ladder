from linked_list import Node

tail = Node("C")
head = Node("A", tail)

new = Node("B")
head.next = new
new.next = head.next
print(head.next is new, new.next is new)
