from reverse_list import ListNode, from_list, to_list


def remove_value(head, value):
    dummy = ListNode(None, head)
    current = dummy
    while current.next is not None:
        if current.next.val == value:
            current.next = current.next.next
        else:
            current = current.next
    return dummy.next


if __name__ == "__main__":
    print(to_list(remove_value(from_list([6, 1, 6, 6, 2]), 6)))
