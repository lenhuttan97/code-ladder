from linked_list import LinkedList


def middle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


for n in [5, 4]:
    numbers = LinkedList()
    for i in range(1, n + 1):
        numbers.add_last(i)
    print(middle(numbers.head).value)
