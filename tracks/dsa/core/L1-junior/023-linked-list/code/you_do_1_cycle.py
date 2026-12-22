from reverse_list import from_list


def has_cycle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


if __name__ == "__main__":
    head = from_list([1, 2, 3])
    head.next.next.next = head.next
    print(has_cycle(head))
    print(has_cycle(from_list([1, 2])))
